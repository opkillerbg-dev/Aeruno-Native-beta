import hashlib, json, os, shutil, stat, sys, tempfile, unittest, zipfile
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import preflight
import apply as apply_tool

class PreflightTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name) / "repo"
        self.root.mkdir()
        (self.root / "docs/log").mkdir(parents=True)
        (self.root / "docs/log/old.md").write_text("immutable", encoding="utf-8")
        (self.root / "keep.txt").write_text("old", encoding="utf-8")
        self.zip_path = Path(self.tmp.name) / "update.zip"

    def tearDown(self):
        self.tmp.cleanup()

    def make_zip(self, entries):
        with zipfile.ZipFile(self.zip_path, "w", compression=zipfile.ZIP_DEFLATED) as z:
            for name, data in entries:
                if isinstance(data, zipfile.ZipInfo):
                    z.writestr(data, b"target")
                else:
                    z.writestr(name, data)
        return self.zip_path

    def with_workflow_metadata(self, manifest):
        # GitHub Actions sets these variables automatically on the runner.
        manifest["source_commit"] = os.getenv("GITHUB_SHA", "local")
        manifest["build_run_id"] = os.getenv("GITHUB_RUN_ID", "local")
        return manifest

    def apply_on_main(self, zip_path, manifest_path, repo_root):
        # The function under test deliberately refuses non-main refs. Unit tests
        # should simulate the main ref for positive apply cases even when CI runs
        # on a feature branch. The dedicated refusal test below covers other refs.
        previous_ref = os.environ.get("GITHUB_REF_NAME")
        os.environ["GITHUB_REF_NAME"] = "main"
        try:
            return apply_tool.apply(zip_path, manifest_path, repo_root, "main")
        finally:
            if previous_ref is None:
                os.environ.pop("GITHUB_REF_NAME", None)
            else:
                os.environ["GITHUB_REF_NAME"] = previous_ref

    def reject(self, entries, text=None):
        self.make_zip(entries)
        with self.assertRaises(preflight.Reject) as cm:
            preflight.inspect_zip(self.zip_path, self.root)
        if text:
            self.assertIn(text, str(cm.exception))

    def test_valid_file_hash_manifest(self):
        self.make_zip([("hello.txt", b"hello")])
        m = preflight.inspect_zip(self.zip_path, self.root)
        self.assertEqual(m["file_count"], 1)
        self.assertEqual(m["files"][0]["sha256"], hashlib.sha256(b"hello").hexdigest())
        self.assertFalse(m["build_affecting"])

    def test_rejects_traversal_absolute_backslash_and_drive(self):
        for path in ["../escape.txt", "/absolute.txt", "folder\\escape.txt", "C:/drive.txt"]:
            with self.subTest(path=path): self.reject([(path, b"x")])

    def test_rejects_symlinks_and_special_files(self):
        zi = zipfile.ZipInfo("link")
        zi.create_system = 3
        zi.external_attr = (stat.S_IFLNK | 0o777) << 16
        self.reject([("link", zi)], "symlink")

    def test_rejects_2001_files(self):
        self.make_zip([(f"f{i:04}.txt", b"") for i in range(2001)])
        with self.assertRaisesRegex(preflight.Reject, "maximum is 2000"):
            preflight.inspect_zip(self.zip_path, self.root)

    def test_rejects_expansion_over_50_mb(self):
        self.make_zip([("large.bin", b"0" * (50 * 1024 * 1024 + 1))])
        with self.assertRaisesRegex(preflight.Reject, "50 MB"):
            preflight.inspect_zip(self.zip_path, self.root)

    def test_rejects_protected_and_secret_paths(self):
        paths = [".github/workflows/new.yml", "tools/update/evil.py",
                 "AERUNO_HANDOFF/legacy-reference/data.js", "keys/release.jks",
                 "config/keystore.properties", "app/.env.production"]
        for path in paths:
            with self.subTest(path=path): self.reject([(path, b"bad")])

    def test_rejects_casefold_collisions_in_zip(self):
        self.reject([("Docs/A.txt", b"a"), ("docs/a.txt", b"b")], "case-folding")

    def test_rejects_file_directory_collisions_in_zip(self):
        self.reject([("parent", b"file"), ("parent/child.txt", b"child")], "file")
        self.reject([("parent/", b""), ("parent", b"file")], "file/directory")

    def test_rejects_casefold_collision_with_repository(self):
        self.reject([("KEEP.txt", b"new")], "case-folding")

    def test_rejects_casefold_collision_with_repository_parent_directory(self):
        (self.root / "Docs").mkdir()
        self.reject([("docs/new.txt", b"x")], "case-folding")

    def test_docs_log_new_file_allowed_existing_file_immutable(self):
        self.make_zip([("docs/log/new.md", b"new")])
        m = preflight.inspect_zip(self.zip_path, self.root)
        self.assertEqual(m["files"][0]["path"], "docs/log/new.md")
        self.reject([("docs/log/old.md", b"overwrite")], "immutable")

    def test_delete_txt_allows_ordinary_file(self):
        self.make_zip([("DELETE.txt", b"keep.txt\n")])
        m = preflight.inspect_zip(self.zip_path, self.root)
        self.assertEqual(m["deletions"], ["keep.txt"])

    def test_delete_txt_rejects_evidence_logs_and_protected_paths(self):
        for target in ["docs/log/old.md", ".github/workflows/build.yml", "tools/update/apply.py",
                       "AERUNO_HANDOFF/legacy-reference/x", "keys/private.pem"]:
            with self.subTest(target=target):
                self.reject([("DELETE.txt", (target + "\n").encode())])

    def test_delete_txt_requires_existing_file(self):
        self.reject([("DELETE.txt", b"missing.txt\n")], "not an existing file")

    def test_rejects_path_in_both_write_and_delete_lists(self):
        self.reject([("keep.txt", b"new"), ("DELETE.txt", b"keep.txt\n")], "both written and deleted")

    def test_apply_rechecks_manifest_and_does_not_execute_zip_code(self):
        self.make_zip([("pwn.py", b"from pathlib import Path\nPath('EXECUTED').write_text('yes')\n"),
                       ("data.txt", b"new-data")])
        manifest = self.with_workflow_metadata(preflight.inspect_zip(self.zip_path, self.root))
        manifest["build_status"] = "not_required"
        mp = Path(self.tmp.name) / "manifest.json"
        mp.write_text(json.dumps(manifest), encoding="utf-8")
        changed = self.apply_on_main(self.zip_path, mp, self.root)
        self.assertIn("pwn.py", changed)
        self.assertEqual((self.root / "data.txt").read_text(), "new-data")
        self.assertFalse((self.root / "EXECUTED").exists())

    def test_apply_rejects_zip_changed_after_preflight(self):
        self.make_zip([("keep.txt", b"new")])
        manifest = self.with_workflow_metadata(preflight.inspect_zip(self.zip_path, self.root))
        mp = Path(self.tmp.name) / "manifest.json"
        mp.write_text(json.dumps(manifest), encoding="utf-8")
        self.make_zip([("keep.txt", b"tampered")])
        with self.assertRaisesRegex(preflight.Reject, "manifest mismatch"):
            self.apply_on_main(self.zip_path, mp, self.root)
        self.assertEqual((self.root / "keep.txt").read_text(), "old")

    def test_apply_refuses_non_main(self):
        self.make_zip([("new.txt", b"x")])
        manifest = self.with_workflow_metadata(preflight.inspect_zip(self.zip_path, self.root))
        mp = Path(self.tmp.name) / "manifest.json"
        mp.write_text(json.dumps(manifest), encoding="utf-8")
        old = os.environ.get("GITHUB_REF_NAME")
        os.environ["GITHUB_REF_NAME"] = "feature/test"
        try:
            with self.assertRaisesRegex(preflight.Reject, "only on main"):
                apply_tool.apply(self.zip_path, mp, self.root, "main")
        finally:
            if old is None: os.environ.pop("GITHUB_REF_NAME", None)
            else: os.environ["GITHUB_REF_NAME"] = old


    def test_t_ci_10_add_change_and_delete_matrix_rejects_every_protected_root(self):
        protected_paths = [
            ("AERUNO_HANDOFF/LEGACY-REFERENCE/probe.txt",
             "AERUNO_HANDOFF/legacy-reference/probe.txt"),
            ("TOOLS/UPDATE/probe.py", "tools/update/probe.py"),
            (".GITHUB/workflows/probe.yml", ".github/workflows/probe.yml"),
        ]
        for operation in ("add", "change", "delete"):
            for add_path, change_path in protected_paths:
                with self.subTest(operation=operation, path=change_path):
                    if operation == "change":
                        target = self.root / change_path
                        target.parent.mkdir(parents=True, exist_ok=True)
                        target.write_text("original protected content", encoding="utf-8")
                        entries = [(change_path, b"must not overwrite protected content")]
                    elif operation == "add":
                        entries = [(add_path, b"must be rejected")]
                    else:
                        entries = [("DELETE.txt", (add_path + "\n").encode("utf-8"))]
                    self.reject(entries, "protected path")


    def test_rejects_gradle_wrapper_scripts_and_ci_run_tools(self):
        for path in ("gradlew", "GRADLEW", "gradlew.bat",
                     "gradle/wrapper/gradle-wrapper.jar",
                     "gradle/wrapper/gradle-wrapper.properties",
                     "GRADLE/WRAPPER/gradle-wrapper.jar",
                     "tools/plan/generate_counts.py",
                     "tools/census/legacy_census.mjs"):
            with self.subTest(path=path):
                self.reject([(path, b"x")], "protected path")
                self.reject([("DELETE.txt", (path + "\n").encode("utf-8"))], "protected path")

    def test_apply_keeps_existing_file_mode(self):
        script = self.root / "run.sh"
        script.write_text("old", encoding="utf-8")
        script.chmod(0o755)
        self.make_zip([("run.sh", b"new"), ("added.txt", b"x")])
        manifest = self.with_workflow_metadata(preflight.inspect_zip(self.zip_path, self.root))
        mp = Path(self.tmp.name) / "manifest.json"
        mp.write_text(json.dumps(manifest), encoding="utf-8")
        self.apply_on_main(self.zip_path, mp, self.root)
        self.assertEqual(stat.S_IMODE(script.stat().st_mode), 0o755)
        self.assertEqual(stat.S_IMODE((self.root / "added.txt").stat().st_mode), 0o644)

    def test_spikewriter_only_change_needs_candidate_build(self):
        self.make_zip([("spikewriter/src/main/Probe.kt", b"x")])
        manifest = preflight.inspect_zip(self.zip_path, self.root)
        self.assertTrue(manifest["build_affecting"])
        self.assertEqual(manifest["build_status"], "pending")

    def test_rejects_update_zip_as_a_payload_or_directory(self):
        self.reject([("update.zip", b"replacement control archive")], "reserved workflow input")
        self.reject([("update.zip/child.txt", b"control path collision")], "reserved workflow input")

if __name__ == "__main__": unittest.main(verbosity=2)
