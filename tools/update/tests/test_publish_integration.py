from __future__ import annotations

import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
PREFLIGHT = ROOT / "tools" / "update" / "preflight.py"
PUBLISH = ROOT / "tools" / "update" / "publish.py"


class PublishQueueIntegrationTests(unittest.TestCase):
    """Exercise queued uploads and non-fast-forward recovery against a local bare remote."""

    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory()
        self.base = Path(self.temp.name)
        self.origin = self.base / "origin.git"
        self.seed = self.base / "seed"
        self.git(None, "init", "--bare", str(self.origin))
        self.git(None, "init", "-b", "main", str(self.seed))
        self.git(self.seed, "config", "user.name", "AERUNO test")
        self.git(self.seed, "config", "user.email", "aeruno-test@example.invalid")
        (self.seed / "README.md").write_text("base repository\n", encoding="utf-8")
        self.git(self.seed, "add", "README.md")
        self.git(self.seed, "commit", "-m", "initial base")
        self.initial_sha = self.git(self.seed, "rev-parse", "HEAD").stdout.strip()
        self.git(self.seed, "remote", "add", "origin", str(self.origin))
        self.git(self.seed, "push", "-u", "origin", "HEAD:refs/heads/main")
        self.git(None, "--git-dir", str(self.origin), "symbolic-ref", "HEAD", "refs/heads/main")

    def tearDown(self) -> None:
        self.temp.cleanup()

    @staticmethod
    def git(repo: Path | None, *args: str, check: bool = True) -> subprocess.CompletedProcess[str]:
        command = ["git"]
        if repo is not None:
            command += ["-C", str(repo)]
        command += list(args)
        result = subprocess.run(
            command, capture_output=True, text=True, timeout=30, check=False
        )
        if check and result.returncode:
            raise AssertionError(
                f"git {' '.join(command)} failed: {result.stderr or result.stdout}"
            )
        return result

    def make_zip(self, filename: str, entries: dict[str, str]) -> Path:
        path = self.base / filename
        with zipfile.ZipFile(path, "w", compression=zipfile.ZIP_DEFLATED) as archive:
            for name, data in entries.items():
                archive.writestr(name, data)
        return path

    def clone_at(self, commit: str, name: str) -> Path:
        path = self.base / name
        self.git(None, "clone", str(self.origin), str(path))
        self.git(path, "checkout", "--detach", commit)
        return path

    def upload(self, archive: Path, name: str) -> str:
        checkout = self.base / f"uploader-{name}"
        self.git(None, "clone", str(self.origin), str(checkout))
        self.git(checkout, "config", "user.name", "AERUNO uploader")
        self.git(checkout, "config", "user.email", "uploader@example.invalid")
        shutil.copy2(archive, checkout / "update.zip")
        self.git(checkout, "add", "update.zip")
        self.git(checkout, "commit", "-m", f"upload {name}")
        self.git(checkout, "push", "origin", "HEAD:refs/heads/main")
        return self.git(checkout, "rev-parse", "HEAD").stdout.strip()

    def remote_head(self) -> str:
        return self.git(
            None, "--git-dir", str(self.origin), "rev-parse", "refs/heads/main"
        ).stdout.strip()

    def preflight(
        self,
        event_checkout: Path,
        tested_base_checkout: Path,
        tested_base_sha: str,
        run_id: str,
        artifact_dir: Path,
    ) -> tuple[Path, Path]:
        artifact_dir.mkdir(parents=True, exist_ok=True)
        archive = artifact_dir / "update.zip"
        shutil.copy2(event_checkout / "update.zip", archive)
        manifest = artifact_dir / "manifest.json"
        report = artifact_dir / "preflight-report.md"
        candidate = artifact_dir / "candidate"
        event_sha = self.git(event_checkout, "rev-parse", "HEAD").stdout.strip()
        env = os.environ.copy()
        env.update({
            "GITHUB_SHA": event_sha,
            "GITHUB_RUN_ID": run_id,
            "GITHUB_REF_NAME": "main",
            "AERUNO_PREFLIGHT_BASE_SHA": tested_base_sha,
        })
        result = subprocess.run(
            [
                sys.executable, str(PREFLIGHT),
                "--zip", str(event_checkout / "update.zip"),
                "--repo-root", str(tested_base_checkout),
                "--manifest", str(manifest),
                "--report", str(report),
                "--overlay-dir", str(candidate),
            ],
            cwd=ROOT, env=env, capture_output=True, text=True, timeout=30, check=False,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        written = json.loads(manifest.read_text(encoding="utf-8"))
        self.assertEqual(written["source_commit"], event_sha)
        self.assertEqual(written["preflight_base_commit"], tested_base_sha)
        self.assertEqual(written["build_run_id"], run_id)
        return archive, manifest

    def publish(
        self,
        event_checkout: Path,
        archive: Path,
        manifest: Path,
        name: str,
        extra_env: dict[str, str] | None = None,
    ) -> subprocess.CompletedProcess[str]:
        event_sha = self.git(event_checkout, "rev-parse", "HEAD").stdout.strip()
        run_id = json.loads(manifest.read_text(encoding="utf-8"))["build_run_id"]
        env = os.environ.copy()
        env.update({
            "GITHUB_SHA": event_sha,
            "GITHUB_RUN_ID": run_id,
            "GITHUB_REF_NAME": "main",
        })
        if extra_env:
            env.update(extra_env)
        worktree = self.base / f"publish-worktree-{name}"
        return subprocess.run(
            [
                sys.executable, str(PUBLISH),
                "--source-repo", str(event_checkout),
                "--zip", str(archive),
                "--manifest", str(manifest),
                "--worktree", str(worktree),
                "--max-push-attempts", "5",
            ],
            cwd=ROOT, env=env, capture_output=True, text=True, timeout=90, check=False,
        )

    def snapshot_main(self, name: str) -> Path:
        return self.clone_at(self.remote_head(), name)

    def test_queued_uploads_apply_in_order_and_keep_the_newer_zip(self) -> None:
        zip_one = self.make_zip("one.zip", {"queued/one.txt": "first payload\n"})
        event_one = self.upload(zip_one, "one")
        event_one_checkout = self.clone_at(event_one, "event-one")
        base_one = self.clone_at(event_one, "base-one")
        artifact_one, manifest_one = self.preflight(
            event_one_checkout, base_one, event_one, "run-one", self.base / "artifact-one"
        )

        # A second owner upload advances main while run one is in its candidate
        # stage. Run one's eventual Zone 2 must apply its own artifact and keep
        # this newer update.zip for the queued second workflow.
        zip_two = self.make_zip("two.zip", {"queued/two.txt": "second payload\n"})
        event_two = self.upload(zip_two, "two")
        result_one = self.publish(
            event_one_checkout, artifact_one, manifest_one, "one"
        )
        self.assertEqual(result_one.returncode, 0, result_one.stdout + result_one.stderr)
        self.assertIn("Preserved update.zip", result_one.stdout)

        after_one = self.snapshot_main("after-one")
        self.assertEqual(
            (after_one / "queued/one.txt").read_text(encoding="utf-8"),
            "first payload\n",
        )
        self.assertFalse((after_one / "queued/two.txt").exists())
        self.assertEqual((after_one / "update.zip").read_bytes(), zip_two.read_bytes())

        # The queued second run starts from its immutable event commit, but
        # candidate testing and apply are both based on the main tree after
        # run one has committed.
        event_two_checkout = self.clone_at(event_two, "event-two")
        base_two_sha = self.remote_head()
        base_two = self.clone_at(base_two_sha, "base-two")
        artifact_two, manifest_two = self.preflight(
            event_two_checkout, base_two, base_two_sha, "run-two", self.base / "artifact-two"
        )
        result_two = self.publish(
            event_two_checkout, artifact_two, manifest_two, "two"
        )
        self.assertEqual(result_two.returncode, 0, result_two.stdout + result_two.stderr)
        self.assertIn("Removed update.zip", result_two.stdout)

        final_main = self.snapshot_main("final-queue")
        self.assertEqual(
            (final_main / "queued/one.txt").read_text(encoding="utf-8"),
            "first payload\n",
        )
        self.assertEqual(
            (final_main / "queued/two.txt").read_text(encoding="utf-8"),
            "second payload\n",
        )
        self.assertFalse((final_main / "update.zip").exists())

    def test_non_fast_forward_race_retries_and_preserves_the_latest_upload(self) -> None:
        zip_one = self.make_zip("race-one.zip", {"race/one.txt": "first race payload\n"})
        event_one = self.upload(zip_one, "race-one")
        event_one_checkout = self.clone_at(event_one, "race-event-one")
        base_one = self.clone_at(event_one, "race-base-one")
        artifact_one, manifest_one = self.preflight(
            event_one_checkout, base_one, event_one, "race-run-one", self.base / "race-artifact-one"
        )

        zip_two = self.make_zip("race-two.zip", {"race/two.txt": "second race payload\n"})
        event_two = self.upload(zip_two, "race-two")
        racer = self.clone_at(event_two, "race-uploader-three")
        zip_three = self.make_zip("race-three.zip", {"race/three.txt": "third race payload\n"})
        shutil.copy2(zip_three, racer / "update.zip")
        self.git(racer, "config", "user.name", "AERUNO racing uploader")
        self.git(racer, "config", "user.email", "racer@example.invalid")
        self.git(racer, "add", "update.zip")
        self.git(racer, "commit", "-m", "upload race-three")
        event_three = self.git(racer, "rev-parse", "HEAD").stdout.strip()

        # Intercept the first publish push: make upload three land on main
        # after the publisher has fetched and prepared its first commit.
        wrapper_dir = self.base / "git-wrapper"
        wrapper_dir.mkdir()
        marker = self.base / "inject-race-once"
        marker.write_text("inject\n", encoding="utf-8")
        real_git = shutil.which("git")
        self.assertIsNotNone(real_git)
        wrapper = wrapper_dir / "git"
        wrapper.write_text(
            "#!/usr/bin/env python3\n"
            "import os, subprocess, sys\n"
            "args = sys.argv[1:]\n"
            "real = os.environ['AERUNO_REAL_GIT']\n"
            "marker = os.environ['AERUNO_RACE_MARKER']\n"
            "if 'push' in args and os.path.exists(marker):\n"
            "    os.unlink(marker)\n"
            "    race = subprocess.run([real, '-C', os.environ['AERUNO_RACE_REPO'], "
            "'push', 'origin', os.environ['AERUNO_RACE_SHA'] + ':refs/heads/main'], "
            "capture_output=True, text=True)\n"
            "    if race.returncode:\n"
            "        sys.stderr.write(race.stderr or race.stdout)\n"
            "        raise SystemExit(race.returncode)\n"
            "os.execv(real, [real, *args])\n",
            encoding="utf-8",
        )
        wrapper.chmod(0o755)
        env = {
            "PATH": str(wrapper_dir) + os.pathsep + os.environ.get("PATH", ""),
            "AERUNO_REAL_GIT": str(real_git),
            "AERUNO_RACE_MARKER": str(marker),
            "AERUNO_RACE_REPO": str(racer),
            "AERUNO_RACE_SHA": event_three,
        }
        result_one = self.publish(
            event_one_checkout, artifact_one, manifest_one, "race-one", env
        )
        self.assertEqual(result_one.returncode, 0, result_one.stdout + result_one.stderr)
        self.assertIn("main advanced during push", result_one.stdout)
        self.assertFalse(marker.exists(), "the simulated concurrent upload must have landed")

        after_one = self.snapshot_main("after-race-one")
        self.assertEqual(
            (after_one / "race/one.txt").read_text(encoding="utf-8"),
            "first race payload\n",
        )
        self.assertFalse((after_one / "race/two.txt").exists())
        self.assertFalse((after_one / "race/three.txt").exists())
        self.assertEqual((after_one / "update.zip").read_bytes(), zip_three.read_bytes())

        # Both later queued event artifacts must still be processable even
        # though the visible update.zip on main now contains upload three.
        event_two_checkout = self.clone_at(event_two, "race-event-two")
        base_two_sha = self.remote_head()
        base_two = self.clone_at(base_two_sha, "race-base-two")
        artifact_two, manifest_two = self.preflight(
            event_two_checkout, base_two, base_two_sha, "race-run-two", self.base / "race-artifact-two"
        )
        result_two = self.publish(
            event_two_checkout, artifact_two, manifest_two, "race-two"
        )
        self.assertEqual(result_two.returncode, 0, result_two.stdout + result_two.stderr)
        after_two = self.snapshot_main("after-race-two")
        self.assertEqual(
            (after_two / "race/two.txt").read_text(encoding="utf-8"),
            "second race payload\n",
        )
        self.assertEqual((after_two / "update.zip").read_bytes(), zip_three.read_bytes())

        event_three_checkout = self.clone_at(event_three, "race-event-three")
        base_three_sha = self.remote_head()
        base_three = self.clone_at(base_three_sha, "race-base-three")
        artifact_three, manifest_three = self.preflight(
            event_three_checkout, base_three, base_three_sha, "race-run-three", self.base / "race-artifact-three"
        )
        result_three = self.publish(
            event_three_checkout, artifact_three, manifest_three, "race-three"
        )
        self.assertEqual(result_three.returncode, 0, result_three.stdout + result_three.stderr)
        final_main = self.snapshot_main("final-race-queue")
        self.assertEqual(
            (final_main / "race/three.txt").read_text(encoding="utf-8"),
            "third race payload\n",
        )
        self.assertFalse((final_main / "update.zip").exists())


    def test_manifest_tested_base_must_include_its_upload_event_commit(self) -> None:
        archive = self.make_zip("detached.zip", {"detached/payload.txt": "not applied\n"})
        event = self.upload(archive, "detached")
        event_checkout = self.clone_at(event, "detached-event")
        base = self.clone_at(event, "detached-base")
        artifact, manifest = self.preflight(
            event_checkout, base, event, "detached-run", self.base / "detached-artifact"
        )

        data = json.loads(manifest.read_text(encoding="utf-8"))
        data["preflight_base_commit"] = self.initial_sha
        manifest.write_text(json.dumps(data, indent=2, sort_keys=True) + "\n", encoding="utf-8")

        before = self.remote_head()
        result = self.publish(event_checkout, artifact, manifest, "detached")
        self.assertEqual(result.returncode, 2, result.stdout + result.stderr)
        self.assertIn("preflight base does not include the upload event commit", result.stderr)
        self.assertEqual(self.remote_head(), before)
        after = self.snapshot_main("detached-after")
        self.assertEqual((after / "update.zip").read_bytes(), archive.read_bytes())
        self.assertFalse((after / "detached/payload.txt").exists())

    def test_main_code_change_after_candidate_testing_fails_closed(self) -> None:
        zip_one = self.make_zip("unsafe-one.zip", {"unsafe/payload.txt": "must not apply\n"})
        event_one = self.upload(zip_one, "unsafe-one")
        event_one_checkout = self.clone_at(event_one, "unsafe-event-one")
        base_one = self.clone_at(event_one, "unsafe-base-one")
        artifact_one, manifest_one = self.preflight(
            event_one_checkout, base_one, event_one, "unsafe-run-one", self.base / "unsafe-artifact-one"
        )

        intervening = self.clone_at(event_one, "unrelated-main-change")
        self.git(intervening, "config", "user.name", "External editor")
        self.git(intervening, "config", "user.email", "editor@example.invalid")
        (intervening / "README.md").write_text("changed after candidate test\n", encoding="utf-8")
        self.git(intervening, "add", "README.md")
        self.git(intervening, "commit", "-m", "unrelated main code/content change")
        self.git(intervening, "push", "origin", "HEAD:refs/heads/main")

        before_main = self.remote_head()
        result = self.publish(
            event_one_checkout, artifact_one, manifest_one, "unsafe-one"
        )
        self.assertEqual(result.returncode, 2, result.stdout + result.stderr)
        self.assertIn("changed outside update.zip", result.stderr)
        self.assertEqual(self.remote_head(), before_main)

        after_main = self.snapshot_main("unsafe-after")
        self.assertEqual(
            (after_main / "README.md").read_text(encoding="utf-8"),
            "changed after candidate test\n",
        )
        self.assertEqual((after_main / "update.zip").read_bytes(), zip_one.read_bytes())
        self.assertFalse((after_main / "unsafe/payload.txt").exists())


if __name__ == "__main__":
    unittest.main(verbosity=2)
