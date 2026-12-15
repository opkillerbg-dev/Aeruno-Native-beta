from __future__ import annotations

import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[3]
PREFLIGHT = ROOT / "tools" / "update" / "preflight.py"
WORKFLOW = ROOT / ".github" / "workflows" / "apply-update.yml"


class PreflightFailureReportingTests(unittest.TestCase):
    """Prove a failed validation leaves a report and exits before apply."""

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
            self.assertEqual(
                (repo / "README.md").read_text(encoding="utf-8"),
                "baseline\n",
            )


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

    def test_failure_report_and_available_inputs_are_staged_even_after_failure(self) -> None:
        steps = self.preflight["steps"]
        stage = next(step for step in steps if step.get("name") == "Stage preflight artifacts")
        upload = next(step for step in steps if step.get("name") == "Upload Zone 1 report, manifest and ZIP")

        self.assertEqual(stage["if"], "always()")
        self.assertEqual(upload["if"], "always()")
        self.assertIn("manifest.json", stage["run"])
        self.assertIn("preflight-report.md", stage["run"])
        self.assertIn("update.zip", stage["run"])
        self.assertIn("test ! -f", stage["run"])
        self.assertIn("actions/upload-artifact@", upload["uses"])
        self.assertIn("update-preflight-${{ github.run_id }}", upload["with"]["name"])
        self.assertEqual(upload["with"]["if-no-files-found"], "warn")

    def test_privileged_permissions_are_not_granted_to_zone1(self) -> None:
        self.assertEqual(self.preflight["permissions"], {"contents": "read"})
        self.assertEqual(
            self.apply["permissions"],
            {"contents": "write", "actions": "write"},
        )


class ApplyWorkflowConcurrencyContractTests(unittest.TestCase):
    """Verify serialization is configured at the whole-workflow boundary."""

    def test_all_apply_runs_share_one_non_cancelling_workflow_group(self) -> None:
        workflow = yaml.load(WORKFLOW.read_text(encoding="utf-8"), Loader=yaml.BaseLoader)
        concurrency = workflow["concurrency"]

        self.assertEqual(concurrency["group"], "apply-update-main")
        self.assertEqual(concurrency["cancel-in-progress"].lower(), "false")
        self.assertNotIn("concurrency", workflow["jobs"]["preflight"])
        self.assertNotIn("concurrency", workflow["jobs"]["apply"])

        # GitHub's default queue policy is single: one run can execute and one
        # can be pending; a newer pending run replaces the older pending run.
        # This confirms mutual exclusion, but it does not prove that every
        # overlapping upload is retained. Keep live main testing out of scope.


if __name__ == "__main__":
    unittest.main(verbosity=2)
