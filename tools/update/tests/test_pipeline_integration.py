from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest import mock

import yaml

ROOT = Path(__file__).resolve().parents[3]
PREFLIGHT = ROOT / "tools" / "update" / "preflight.py"
APPLY = ROOT / "tools" / "update" / "apply.py"
WORKFLOW = ROOT / ".github" / "workflows" / "apply-update.yml"

SOURCE_SHA = "a" * 40
RUN_ID = "987654321"
PAYLOAD_PATH = "p0_4_probe/marker.txt"
SCRIPT_PATH = "p0_4_probe/payload.py"
SCRIPT_BODY = (
    "from pathlib import Path\n"
    "Path('ZONE2_SCRIPT_EXECUTED.txt').write_text('unexpected')\n"
)


def pipeline_env() -> dict[str, str]:
    """Environment for the simulated run. Every value preflight reads is set here.

    apply-update.yml exports AERUNO_PREFLIGHT_BASE_SHA before these tests run, so an
    inherited value must never reach the simulated preflight.
    """
    env = os.environ.copy()
    env.update({
        "GITHUB_SHA": SOURCE_SHA,
        "GITHUB_RUN_ID": RUN_ID,
        "GITHUB_REF_NAME": "main",
        "AERUNO_PREFLIGHT_BASE_SHA": SOURCE_SHA,
    })
    return env


class PipelineHandoffIntegrationTests(unittest.TestCase):
    """Exercise the real preflight/apply CLIs across two isolated workspaces."""

    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory()
        self.base = Path(self.temp.name)
        self.zone1 = self.base / "zone1"
        self.zone2 = self.base / "zone2"
        self.zone1_repo = self.zone1 / "repo"
        self.zone2_repo = self.zone2 / "repo"
        self.zone1_repo.mkdir(parents=True)
        self.zone2_repo.mkdir(parents=True)
        for repo in (self.zone1_repo, self.zone2_repo):
            (repo / "README.md").write_text("unchanged baseline\n", encoding="utf-8")

        self.zone1_zip = self.zone1 / "update.zip"
        with zipfile.ZipFile(self.zone1_zip, "w", compression=zipfile.ZIP_DEFLATED) as zf:
            zf.writestr(PAYLOAD_PATH, "validated bytes from zone 1\n")
            zf.writestr(SCRIPT_PATH, SCRIPT_BODY)

        self.zone1_manifest = self.zone1 / "manifest.json"
        self.zone1_report = self.zone1 / "preflight-report.md"
        self.candidate = self.zone1 / "candidate"

        env = pipeline_env()
        result = subprocess.run(
            [
                sys.executable, str(PREFLIGHT),
                "--zip", str(self.zone1_zip),
                "--repo-root", str(self.zone1_repo),
                "--manifest", str(self.zone1_manifest),
                "--report", str(self.zone1_report),
                "--overlay-dir", str(self.candidate),
            ],
            cwd=ROOT,
            env=env,
            capture_output=True,
            text=True,
            timeout=30,
            check=False,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

        # Mirror the workflow's "Mark preflight build green" step. This also
        # ensures that the manifest remains valid JSON after the rewrite.
        mark_green = subprocess.run(
            [
                sys.executable, str(PREFLIGHT),
                "--manifest", str(self.zone1_manifest),
                "--mark-build-green",
            ],
            cwd=ROOT,
            env=env,
            capture_output=True,
            text=True,
            timeout=30,
            check=False,
        )
        self.assertEqual(mark_green.returncode, 0, mark_green.stdout + mark_green.stderr)
        written_manifest = json.loads(self.zone1_manifest.read_text(encoding="utf-8"))
        self.assertEqual(written_manifest["build_status"], "green")
        self.assertTrue(self.zone1_manifest.read_text(encoding="utf-8").endswith("\n"))
        report_text = self.zone1_report.read_text(encoding="utf-8")
        self.assertIn("\n\n**Result:** PASS\n\n", report_text)
        self.assertTrue(self.zone1_manifest.is_file())
        self.assertTrue(self.zone1_report.is_file())
        self.assertIn("PASS", self.zone1_report.read_text(encoding="utf-8"))
        self.assertEqual(
            (self.candidate / PAYLOAD_PATH).read_text(encoding="utf-8"),
            "validated bytes from zone 1\n",
        )

        # Model the Zone 1 upload / Zone 2 download boundary: Zone 2 gets only
        # the ZIP and manifest, not the candidate checkout or its working tree.
        self.zone2_artifacts = self.zone2 / "downloaded-artifact"
        self.zone2_artifacts.mkdir()
        self.zone2_zip = self.zone2_artifacts / "update.zip"
        self.zone2_manifest = self.zone2_artifacts / "manifest.json"
        shutil.copy2(self.zone1_zip, self.zone2_zip)
        shutil.copy2(self.zone1_manifest, self.zone2_manifest)

    def tearDown(self) -> None:
        self.temp.cleanup()

    def zone2_env(self, ref_name: str = "main") -> dict[str, str]:
        env = os.environ.copy()
        env.update({
            "GITHUB_REF_NAME": ref_name,
            "GITHUB_SHA": SOURCE_SHA,
            "GITHUB_RUN_ID": RUN_ID,
        })
        # GH_TOKEN is deliberately not supplied. This test exercises the
        # trusted bytes-only script, not the workflow's Git push step.
        env.pop("GH_TOKEN", None)
        return env

    def run_apply(self, *, ref_name: str = "main") -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [
                sys.executable, str(APPLY),
                "--zip", str(self.zone2_zip),
                "--manifest", str(self.zone2_manifest),
                "--repo-root", str(self.zone2_repo),
                "--expected-branch", "main",
                "--output", str(self.zone2 / "apply-summary.txt"),
            ],
            cwd=ROOT,
            env=self.zone2_env(ref_name),
            capture_output=True,
            text=True,
            timeout=30,
            check=False,
        )

    @staticmethod
    def snapshot(root: Path) -> dict[str, bytes]:
        return {
            path.relative_to(root).as_posix(): path.read_bytes()
            for path in sorted(root.rglob("*"))
            if path.is_file()
        }

    def test_inherited_preflight_base_sha_does_not_leak_into_simulated_run(self) -> None:
        with mock.patch.dict(os.environ, {"AERUNO_PREFLIGHT_BASE_SHA": "b" * 40}):
            self.assertEqual(pipeline_env()["AERUNO_PREFLIGHT_BASE_SHA"], SOURCE_SHA)

    def test_zone1_preflight_artifact_handoff_zone2_apply_is_bytes_only(self) -> None:
        manifest = json.loads(self.zone2_manifest.read_text(encoding="utf-8"))
        self.assertEqual(manifest["source_commit"], SOURCE_SHA)
        self.assertEqual(manifest["preflight_base_commit"], SOURCE_SHA)
        self.assertEqual(manifest["build_run_id"], RUN_ID)
        self.assertEqual(manifest["build_status"], "green")
        self.assertEqual(manifest["file_count"], 2)

        before = self.snapshot(self.zone2_repo)
        result = self.run_apply()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("APPLIED 2 validated paths", result.stdout)
        self.assertEqual(
            (self.zone2_repo / PAYLOAD_PATH).read_text(encoding="utf-8"),
            "validated bytes from zone 1\n",
        )
        self.assertEqual(
            (self.zone2_repo / SCRIPT_PATH).read_text(encoding="utf-8"),
            SCRIPT_BODY,
        )
        self.assertFalse((self.zone2_repo / "ZONE2_SCRIPT_EXECUTED.txt").exists())
        self.assertEqual(
            (self.zone2_repo / "README.md").read_bytes(),
            before["README.md"],
        )
        summary = (self.zone2 / "apply-summary.txt").read_text(encoding="utf-8")
        self.assertEqual(
            summary.splitlines(),
            [
                "Applied by bytes only; no ZIP content executed.",
                PAYLOAD_PATH,
                SCRIPT_PATH,
            ],
        )
        self.assertTrue(summary.endswith("\n"))
        self.assertEqual(
            set(self.snapshot(self.zone2_repo)),
            {"README.md", PAYLOAD_PATH, SCRIPT_PATH},
        )

    def test_zone2_rejects_manifest_tampering_without_repository_changes(self) -> None:
        manifest = json.loads(self.zone2_manifest.read_text(encoding="utf-8"))
        manifest["files"][0]["sha256"] = "0" * 64
        self.zone2_manifest.write_text(
            json.dumps(manifest, indent=2, sort_keys=True) + "\n",
            encoding="utf-8",
        )
        before = self.snapshot(self.zone2_repo)
        result = self.run_apply()
        self.assertEqual(result.returncode, 2, result.stdout + result.stderr)
        self.assertIn("manifest mismatch", result.stderr)
        self.assertEqual(self.snapshot(self.zone2_repo), before)

    def test_zone2_refuses_non_main_before_repository_changes(self) -> None:
        before = self.snapshot(self.zone2_repo)
        result = self.run_apply(ref_name="m0/p0.4-probe")
        self.assertEqual(result.returncode, 2, result.stdout + result.stderr)
        self.assertIn("apply allowed only on main", result.stderr)
        self.assertEqual(self.snapshot(self.zone2_repo), before)


    def test_gradle_version_catalog_is_build_affecting_and_requires_green(self) -> None:
        """A Gradle/dependency edit is labelled and cannot reach Zone 2 before a green candidate build."""
        rel_path = "gradle/libs.versions.toml"
        payload = '[versions]\nprobe = "1.0"\n'
        build_zip = self.zone1 / "build-affecting-update.zip"
        with zipfile.ZipFile(build_zip, "w", compression=zipfile.ZIP_DEFLATED) as zf:
            zf.writestr(rel_path, payload)

        manifest_path = self.zone1 / "build-affecting-manifest.json"
        report_path = self.zone1 / "build-affecting-report.md"
        candidate_path = self.zone1 / "build-affecting-candidate"
        env = os.environ.copy()
        env.update({
            "GITHUB_SHA": SOURCE_SHA,
            "GITHUB_RUN_ID": RUN_ID,
            "GITHUB_REF_NAME": "main",
        })
        result = subprocess.run(
            [
                sys.executable, str(PREFLIGHT),
                "--zip", str(build_zip),
                "--repo-root", str(self.zone1_repo),
                "--manifest", str(manifest_path),
                "--report", str(report_path),
                "--overlay-dir", str(candidate_path),
            ],
            cwd=ROOT,
            env=env,
            capture_output=True,
            text=True,
            timeout=30,
            check=False,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        self.assertTrue(manifest["build_affecting"])
        self.assertEqual(manifest["build_status"], "pending")
        self.assertIn("- BUILD-AFFECTING: TRUE", report_path.read_text(encoding="utf-8"))

        # The apply-side gate must refuse the update before touching Zone 2.
        self.zone2_zip = self.zone2_artifacts / "build-affecting-update.zip"
        self.zone2_manifest = self.zone2_artifacts / "build-affecting-manifest.json"
        shutil.copy2(build_zip, self.zone2_zip)
        shutil.copy2(manifest_path, self.zone2_manifest)
        before = self.snapshot(self.zone2_repo)
        rejected = self.run_apply()
        self.assertEqual(rejected.returncode, 2, rejected.stdout + rejected.stderr)
        self.assertIn("successful preflight build evidence", rejected.stderr)
        self.assertEqual(self.snapshot(self.zone2_repo), before)

        # Model the trusted workflow's mark-green step after candidate build success.
        mark_green = subprocess.run(
            [
                sys.executable, str(PREFLIGHT),
                "--manifest", str(manifest_path),
                "--mark-build-green",
            ],
            cwd=ROOT,
            env=env,
            capture_output=True,
            text=True,
            timeout=30,
            check=False,
        )
        self.assertEqual(mark_green.returncode, 0, mark_green.stdout + mark_green.stderr)
        green_manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        self.assertEqual(green_manifest["build_status"], "green")
        shutil.copy2(manifest_path, self.zone2_manifest)

        applied = self.run_apply()
        self.assertEqual(applied.returncode, 0, applied.stdout + applied.stderr)
        self.assertEqual(
            (self.zone2_repo / rel_path).read_text(encoding="utf-8"),
            payload,
        )

    def test_protected_path_is_rejected_again_by_apply_before_any_write(self) -> None:
        """Exercise the second protected-path check at the Zone 2 CLI boundary."""
        protected_path = "AERUNO_HANDOFF/legacy-reference/data.js"
        with zipfile.ZipFile(self.zone1_zip, "w", compression=zipfile.ZIP_DEFLATED) as zf:
            zf.writestr(protected_path, "must never be written")
        manifest_path = self.zone1 / "protected-manifest.json"
        report_path = self.zone1 / "protected-report.md"

        env = os.environ.copy()
        env.update({
            "GITHUB_SHA": SOURCE_SHA,
            "GITHUB_RUN_ID": RUN_ID,
            "GITHUB_REF_NAME": "main",
        })
        preflight = subprocess.run(
            [
                sys.executable, str(PREFLIGHT),
                "--zip", str(self.zone1_zip),
                "--repo-root", str(self.zone1_repo),
                "--manifest", str(manifest_path),
                "--report", str(report_path),
            ],
            cwd=ROOT,
            env=env,
            capture_output=True,
            text=True,
            timeout=30,
            check=False,
        )
        self.assertEqual(preflight.returncode, 2)
        self.assertIn("protected path", preflight.stderr)

        # Even if an untrusted producer supplies a hand-built manifest, Zone 2
        # re-runs the validator before the first repository mutation.
        self.zone2_zip = self.zone2_artifacts / "protected-update.zip"
        shutil.copy2(self.zone1_zip, self.zone2_zip)
        forged_manifest = {
            "source_commit": SOURCE_SHA,
            "build_run_id": RUN_ID,
            "build_status": "not_required",
        }
        self.zone2_manifest = self.zone2_artifacts / "forged-protected-manifest.json"
        self.zone2_manifest.write_text(
            json.dumps(forged_manifest, indent=2, sort_keys=True) + "\n",
            encoding="utf-8",
        )
        before = self.snapshot(self.zone2_repo)
        applied = self.run_apply()
        self.assertEqual(applied.returncode, 2, applied.stdout + applied.stderr)
        self.assertIn("protected path", applied.stderr)
        self.assertEqual(self.snapshot(self.zone2_repo), before)



    def test_build_affecting_deletion_requires_green_candidate_build(self) -> None:
        """A build-tree deletion is blocked until Zone 1 marks its candidate green."""
        rel_path = "app/build.gradle.kts"
        initial = "plugins { id(\"com.android.application\") }\n"
        (self.zone1_repo / rel_path).parent.mkdir(parents=True, exist_ok=True)
        (self.zone1_repo / rel_path).write_text(initial, encoding="utf-8")
        (self.zone2_repo / rel_path).parent.mkdir(parents=True, exist_ok=True)
        (self.zone2_repo / rel_path).write_text(initial, encoding="utf-8")

        zip_path = self.zone1 / "build-tree-deletion.zip"
        with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
            zf.writestr("DELETE.txt", rel_path + "\n")

        manifest_path = self.zone1 / "build-tree-deletion-manifest.json"
        report_path = self.zone1 / "build-tree-deletion-report.md"
        env = os.environ.copy()
        env.update({
            "GITHUB_SHA": SOURCE_SHA,
            "GITHUB_RUN_ID": RUN_ID,
            "GITHUB_REF_NAME": "main",
        })
        preflight = subprocess.run(
            [
                sys.executable, str(PREFLIGHT),
                "--zip", str(zip_path),
                "--repo-root", str(self.zone1_repo),
                "--manifest", str(manifest_path),
                "--report", str(report_path),
            ],
            cwd=ROOT, env=env, capture_output=True, text=True, timeout=30, check=False,
        )
        self.assertEqual(preflight.returncode, 0, preflight.stdout + preflight.stderr)
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        self.assertTrue(manifest["build_affecting"])
        self.assertTrue(manifest["deletion_needs_build"])
        self.assertEqual(manifest["build_status"], "pending")

        self.zone2_zip = self.zone2_artifacts / "build-tree-deletion.zip"
        self.zone2_manifest = self.zone2_artifacts / "build-tree-deletion-manifest.json"
        shutil.copy2(zip_path, self.zone2_zip)
        shutil.copy2(manifest_path, self.zone2_manifest)
        before = self.snapshot(self.zone2_repo)
        rejected = self.run_apply()
        self.assertEqual(rejected.returncode, 2, rejected.stdout + rejected.stderr)
        self.assertIn("green candidate build", rejected.stderr)
        self.assertEqual(self.snapshot(self.zone2_repo), before)

        mark_green = subprocess.run(
            [
                sys.executable, str(PREFLIGHT),
                "--manifest", str(manifest_path),
                "--mark-build-green",
            ],
            cwd=ROOT, env=env, capture_output=True, text=True, timeout=30, check=False,
        )
        self.assertEqual(mark_green.returncode, 0, mark_green.stdout + mark_green.stderr)
        shutil.copy2(manifest_path, self.zone2_manifest)

        applied = self.run_apply()
        self.assertEqual(applied.returncode, 0, applied.stdout + applied.stderr)
        self.assertFalse((self.zone2_repo / rel_path).exists())


    def test_zone2_rechecks_tci10_add_change_and_delete_for_every_protected_root(self) -> None:
        """Zone 2 must independently reject adds, overwrites and DELETE.txt targets."""
        protected_paths = [
            ("AERUNO_HANDOFF/LEGACY-REFERENCE/t_ci10_probe.txt",
             "AERUNO_HANDOFF/legacy-reference/t_ci10_probe.txt"),
            ("TOOLS/UPDATE/t_ci10_probe.py", "tools/update/t_ci10_probe.py"),
            (".GITHUB/workflows/t_ci10_probe.yml", ".github/workflows/t_ci10_probe.yml"),
        ]
        for operation in ("add", "change", "delete"):
            for add_path, change_path in protected_paths:
                with self.subTest(operation=operation, path=change_path):
                    zip_path = self.zone1 / "t-ci10-matrix.zip"
                    if operation == "change":
                        for root in (self.zone1_repo, self.zone2_repo):
                            target = root / change_path
                            target.parent.mkdir(parents=True, exist_ok=True)
                            target.write_text("original protected content", encoding="utf-8")
                    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
                        if operation == "add":
                            zf.writestr(add_path, "must never be applied")
                        elif operation == "change":
                            zf.writestr(change_path, "must never overwrite protected content")
                        else:
                            zf.writestr("DELETE.txt", add_path + "\n")

                    self.zone2_zip = self.zone2_artifacts / "t-ci10-matrix.zip"
                    self.zone2_manifest = self.zone2_artifacts / "t-ci10-matrix-manifest.json"
                    shutil.copy2(zip_path, self.zone2_zip)
                    self.zone2_manifest.write_text(
                        json.dumps({
                            "source_commit": SOURCE_SHA,
                            "build_run_id": RUN_ID,
                            "build_status": "not_required",
                        }, indent=2, sort_keys=True) + "\n",
                        encoding="utf-8",
                    )

                    before = self.snapshot(self.zone2_repo)
                    result = self.run_apply()
                    self.assertEqual(result.returncode, 2, result.stdout + result.stderr)
                    self.assertIn("protected path", result.stderr)
                    self.assertEqual(self.snapshot(self.zone2_repo), before)

    def test_delete_txt_applies_an_ordinary_file_after_validation(self) -> None:
        """DELETE.txt can remove an ordinary file after preflight and Zone 2 revalidation."""
        rel_path = "p0_4_probe/retire_me.txt"
        for root in (self.zone1_repo, self.zone2_repo):
            target = root / rel_path
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text("obsolete but unprotected", encoding="utf-8")

        zip_path = self.zone1 / "ordinary-deletion.zip"
        with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
            zf.writestr("DELETE.txt", rel_path + "\n")
        manifest_path = self.zone1 / "ordinary-deletion-manifest.json"
        report_path = self.zone1 / "ordinary-deletion-report.md"
        env = os.environ.copy()
        env.update({
            "GITHUB_SHA": SOURCE_SHA,
            "GITHUB_RUN_ID": RUN_ID,
            "GITHUB_REF_NAME": "main",
        })
        preflight = subprocess.run(
            [
                sys.executable, str(PREFLIGHT),
                "--zip", str(zip_path),
                "--repo-root", str(self.zone1_repo),
                "--manifest", str(manifest_path),
                "--report", str(report_path),
            ],
            cwd=ROOT, env=env, capture_output=True, text=True, timeout=30, check=False,
        )
        self.assertEqual(preflight.returncode, 0, preflight.stdout + preflight.stderr)
        self.assertEqual(json.loads(manifest_path.read_text(encoding="utf-8"))["build_status"], "not_required")
        self.zone2_zip = self.zone2_artifacts / "ordinary-deletion.zip"
        self.zone2_manifest = self.zone2_artifacts / "ordinary-deletion-manifest.json"
        shutil.copy2(zip_path, self.zone2_zip)
        shutil.copy2(manifest_path, self.zone2_manifest)

        before = self.snapshot(self.zone2_repo)
        applied = self.run_apply()
        self.assertEqual(applied.returncode, 0, applied.stdout + applied.stderr)
        self.assertFalse((self.zone2_repo / rel_path).exists())
        self.assertIn(rel_path, (self.zone2 / "apply-summary.txt").read_text(encoding="utf-8"))
        self.assertNotIn(rel_path, self.snapshot(self.zone2_repo))
        self.assertEqual(
            (self.zone2_repo / "README.md").read_bytes(),
            before["README.md"],
        )

class ApplyWorkflowContractTests(unittest.TestCase):
    """Check that the workflow connects the reviewed zones as intended."""

    def test_apply_workflow_is_main_gated_and_artifact_names_match(self) -> None:
        workflow = yaml.load(WORKFLOW.read_text(encoding="utf-8"), Loader=yaml.BaseLoader)

        self.assertEqual(workflow["permissions"], {})
        self.assertEqual(workflow["concurrency"]["group"], "apply-update-main")
        self.assertEqual(workflow["concurrency"]["cancel-in-progress"].lower(), "false")
        self.assertEqual(workflow["concurrency"]["queue"], "max")

        triggers = workflow["on"]
        self.assertIn("workflow_dispatch", triggers)
        self.assertEqual(triggers["push"]["branches"], ["main"])
        self.assertEqual(triggers["push"]["paths"], ["update.zip"])

        jobs = workflow["jobs"]
        preflight = jobs["preflight"]
        apply = jobs["apply"]
        self.assertEqual(preflight["if"], "github.ref == 'refs/heads/main'")
        self.assertEqual(preflight["permissions"], {"contents": "read"})
        self.assertEqual(apply["needs"], "preflight")
        self.assertIn("github.ref == 'refs/heads/main'", apply["if"])
        self.assertIn("needs.preflight.result == 'success'", apply["if"])
        self.assertEqual(
            apply["permissions"],
            {"contents": "write", "actions": "write"},
        )

        uploads = [
            step for step in preflight["steps"]
            if step.get("uses", "").startswith("actions/upload-artifact@")
        ]
        downloads = [
            step for step in apply["steps"]
            if step.get("uses", "").startswith("actions/download-artifact@")
        ]
        self.assertEqual(len(uploads), 1)
        self.assertEqual(len(downloads), 1)
        artifact_name = "update-preflight-${{ github.run_id }}"
        self.assertEqual(uploads[0]["with"]["name"], artifact_name)
        self.assertEqual(downloads[0]["with"]["name"], artifact_name)

        checkouts = [
            step for job in jobs.values() for step in job["steps"]
            if step.get("uses", "").startswith("actions/checkout@")
        ]
        self.assertEqual(len(checkouts), 2)
        for step in checkouts:
            self.assertEqual(step["with"]["persist-credentials"].lower(), "false")
            pin = step["uses"].split("@", 1)[1].split()[0]
            self.assertRegex(pin, r"^[0-9a-f]{40}$")

        preflight_commands = "\n".join(
            step.get("run", "") for step in preflight["steps"]
        )
        self.assertIn("python tools/update/preflight.py", preflight_commands)
        self.assertIn("--overlay-dir", preflight_commands)
        self.assertIn("python -m unittest discover -s tools/update/tests", preflight_commands)
        baseline_step = next(
            step for step in preflight["steps"]
            if step.get("name") == "Fetch latest main baseline for candidate testing"
        )
        self.assertIn("git fetch --no-tags", baseline_step["run"])
        self.assertIn("git worktree add --detach", baseline_step["run"])
        self.assertIn("AERUNO_PREFLIGHT_BASE_SHA", baseline_step["run"])
        event_zip_step = next(
            step for step in preflight["steps"]
            if step.get("name") == "Validate event ZIP and stage disposable candidate"
        )
        self.assertIn('$GITHUB_WORKSPACE/update.zip', event_zip_step["run"])
        self.assertIn('--repo-root "$RUNNER_TEMP/update-preflight/base"', event_zip_step["run"])

        impact_step = next(
            step for step in preflight["steps"]
            if step.get("name") == "Inspect update impact"
        )
        self.assertIn("build_affecting", impact_step["run"])
        build_step = next(
            step for step in preflight["steps"]
            if step.get("name") == "Build candidate APK when BUILD-AFFECTING"
        )
        self.assertEqual(
            build_step["if"],
            "steps.impact.outputs.needs_build == 'true'",
        )
        self.assertIn("assembleDebug", build_step["run"])

        apply_commands = "\n".join(
            step.get("run", "") for step in apply["steps"]
        )
        auth_step = next(
            step for step in apply["steps"]
            if step.get("name") == "Configure authenticated Git push"
        )
        publisher_step = next(
            step for step in apply["steps"]
            if step.get("name") == "Apply event ZIP to latest safe main with bounded retry"
        )
        self.assertLess(apply["steps"].index(auth_step), apply["steps"].index(publisher_step))
        self.assertIn("gh auth setup-git", auth_step["run"])
        self.assertIn("python tools/update/publish.py", publisher_step["run"])
        self.assertIn("--source-repo", publisher_step["run"])
        self.assertIn("--max-push-attempts 5", publisher_step["run"])
        self.assertNotIn("git rm -q update.zip", apply_commands)
        self.assertNotIn("git push origin HEAD:main", apply_commands)


if __name__ == "__main__":
    unittest.main(verbosity=2)
