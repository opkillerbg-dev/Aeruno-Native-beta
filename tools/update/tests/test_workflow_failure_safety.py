from __future__ import annotations

import os
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "tools" / "update"))
from record_preflight_failure import record_failure

PREFLIGHT = ROOT / "tools" / "update" / "preflight.py"
WORKFLOW = ROOT / ".github" / "workflows" / "apply-update.yml"


class PreflightFailureReportingTests(unittest.TestCase):
    """Prove candidate-check failure is visible and leaves the update input intact."""

    def test_invalid_zip_writes_failure_report_and_no_success_manifest(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            repo = root / "repo"
            repo.mkdir()
            (repo / "README.md").write_text("baseline\n", encoding="utf-8")
            bad_zip = root / "update.zip"
            bad_zip.write_bytes(b"not a zip archive")
            manifest = root / "manifest.json"
            report = root / "preflight-report.md"

            env = os.environ.copy()
            env.update({
                "GITHUB_SHA": "a" * 40,
                "GITHUB_RUN_ID": "987654321",
                "GITHUB_REF_NAME": "main",
                "AERUNO_PREFLIGHT_BASE_SHA": "a" * 40,
            })
            result = subprocess.run(
                [
                    sys.executable, str(PREFLIGHT),
                    "--zip", str(bad_zip),
                    "--repo-root", str(repo),
                    "--manifest", str(manifest),
                    "--report", str(report),
                    "--overlay-dir", str(root / "candidate"),
                ],
                cwd=ROOT,
                env=env,
                capture_output=True,
                text=True,
                timeout=30,
                check=False,
            )

            self.assertEqual(result.returncode, 2, result.stdout + result.stderr)
            self.assertIn("not a valid ZIP", result.stderr)
            self.assertFalse(manifest.exists(), "a failed preflight must not create a success manifest")
            self.assertTrue(report.is_file(), "the failure report must still be written")
            report_text = report.read_text(encoding="utf-8")
            self.assertIn("**Result:** FAIL", report_text)
            self.assertIn("not a valid ZIP", report_text)
            self.assertFalse((root / "candidate").exists(), "failed input must not stage a candidate")
            self.assertEqual((repo / "README.md").read_text(encoding="utf-8"), "baseline\n")

    def test_candidate_check_failure_is_annotated_and_update_zip_is_retained(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            repo = root / "repo"
            repo.mkdir()
            (repo / "README.md").write_text("baseline\n", encoding="utf-8")
            update_zip = root / "update.zip"
            with zipfile.ZipFile(update_zip, "w", compression=zipfile.ZIP_DEFLATED) as zf:
                zf.writestr("safe-probe.txt", "valid update bytes")
            manifest = root / "manifest.json"
            report = root / "preflight-report.md"
            env = os.environ.copy()
            env.update({
                "GITHUB_SHA": "a" * 40,
                "GITHUB_RUN_ID": "987654321",
                "GITHUB_REF_NAME": "main",
                "AERUNO_PREFLIGHT_BASE_SHA": "a" * 40,
            })

            preflight = subprocess.run(
                [
                    sys.executable, str(PREFLIGHT),
                    "--zip", str(update_zip),
                    "--repo-root", str(repo),
                    "--manifest", str(manifest),
                    "--report", str(report),
                    "--overlay-dir", str(root / "candidate"),
                ],
                cwd=ROOT, env=env, capture_output=True, text=True, timeout=30, check=False,
            )
            self.assertEqual(preflight.returncode, 0, preflight.stdout + preflight.stderr)
            self.assertIn("**Result:** PASS", report.read_text(encoding="utf-8"))

            # Model a candidate test/build step failing after ZIP validation.
            failed_check = subprocess.run(
                [sys.executable, "-c", "raise SystemExit('intentional candidate-check failure')"],
                cwd=ROOT, capture_output=True, text=True, timeout=30, check=False,
            )
            self.assertNotEqual(failed_check.returncode, 0)

            record_failure(report)
            report_text = report.read_text(encoding="utf-8")
            self.assertIn("**Result:** PASS", report_text)
            self.assertIn("**Candidate checks:** FAIL", report_text)
            self.assertIn("See the failed GitHub Actions step", report_text)
            self.assertTrue(update_zip.is_file(), "Zone 1 must not remove update.zip")
            self.assertEqual(zipfile.is_zipfile(update_zip), True)


class ApplyWorkflowFailureContractTests(unittest.TestCase):
    """Keep the GitHub job graph fail-closed and retain failure evidence."""

    @classmethod
    def setUpClass(cls) -> None:
        cls.workflow = yaml.load(WORKFLOW.read_text(encoding="utf-8"), Loader=yaml.BaseLoader)
        cls.preflight = cls.workflow["jobs"]["preflight"]
        cls.apply = cls.workflow["jobs"]["apply"]

    def test_zone2_requires_a_successful_zone1_job(self) -> None:
        self.assertEqual(self.apply["needs"], "preflight")
        condition = self.apply["if"]
        self.assertIn("github.ref == 'refs/heads/main'", condition)
        self.assertIn("needs.preflight.result == 'success'", condition)
        self.assertNotIn("always()", condition)

    def test_failure_is_annotated_before_always_upload_steps(self) -> None:
        steps = self.preflight["steps"]
        annotate = next(step for step in steps if step.get("name") == "Record preflight failure for artifact")
        stage = next(step for step in steps if step.get("name") == "Stage preflight artifacts")
        upload = next(step for step in steps if step.get("name") == "Upload Zone 1 report, manifest and ZIP")
        mark_green = next(step for step in steps if step.get("name") == "Mark preflight build green")

        self.assertEqual(annotate["if"], "failure()")
        self.assertIn("record_preflight_failure.py", annotate["run"])
        self.assertLess(steps.index(mark_green), steps.index(annotate))
        self.assertLess(steps.index(annotate), steps.index(stage))
        self.assertEqual(stage["if"], "always()")
        self.assertEqual(upload["if"], "always()")
        self.assertIn("manifest.json", stage["run"])
        self.assertIn("preflight-report.md", stage["run"])
        self.assertIn("update.zip", stage["run"])
        self.assertIn("test ! -f", stage["run"])
        self.assertIn("actions/upload-artifact@", upload["uses"])
        self.assertIn("update-preflight-${{ github.run_id }}", upload["with"]["name"])
        self.assertEqual(upload["with"]["if-no-files-found"], "warn")

        zone1_commands = "\n".join(step.get("run", "") for step in steps)
        self.assertNotIn("git rm -q update.zip", zone1_commands)

    def test_privileged_permissions_are_not_granted_to_zone1(self) -> None:
        self.assertEqual(self.preflight["permissions"], {"contents": "read"})
        self.assertEqual(self.apply["permissions"], {"contents": "write", "actions": "write"})



    def test_zone2_rebuilds_against_latest_main_and_preserves_later_uploads(self) -> None:
        steps = self.workflow["jobs"]["preflight"]["steps"]
        baseline = next(
            step for step in steps
            if step.get("name") == "Fetch latest main baseline for candidate testing"
        )
        validate = next(
            step for step in steps
            if step.get("name") == "Validate event ZIP and stage disposable candidate"
        )
        self.assertIn("refs/heads/main", baseline["run"])
        self.assertIn("AERUNO_PREFLIGHT_BASE_SHA", baseline["run"])
        self.assertIn("$GITHUB_WORKSPACE/update.zip", validate["run"])
        self.assertIn('"$RUNNER_TEMP/update-preflight/base"', validate["run"])

        apply_steps = self.workflow["jobs"]["apply"]["steps"]
        publisher = next(
            step for step in apply_steps
            if step.get("name") == "Apply event ZIP to latest safe main with bounded retry"
        )
        self.assertIn("tools/update/publish.py", publisher["run"])
        self.assertIn("--max-push-attempts 5", publisher["run"])
        self.assertNotIn("git rm -q update.zip", publisher["run"])
        self.assertNotIn("git push origin HEAD:main", publisher["run"])


class ApplyWorkflowConcurrencyContractTests(unittest.TestCase):
    """Verify serialization is configured at the whole-workflow boundary."""

    def test_all_apply_runs_share_one_non_cancelling_workflow_group(self) -> None:
        workflow = yaml.load(WORKFLOW.read_text(encoding="utf-8"), Loader=yaml.BaseLoader)
        concurrency = workflow["concurrency"]

        self.assertEqual(concurrency["group"], "apply-update-main")
        self.assertEqual(concurrency["cancel-in-progress"].lower(), "false")
        self.assertNotIn("concurrency", workflow["jobs"]["preflight"])
        self.assertNotIn("concurrency", workflow["jobs"]["apply"])

        self.assertEqual(concurrency["queue"], "max")

        # GitHub can keep up to 100 pending runs in this group while allowing
        # only one active run. FIFO is based on when each run starts waiting,
        # so exact dispatch-time ordering is not guaranteed.


if __name__ == "__main__":
    unittest.main(verbosity=2)
