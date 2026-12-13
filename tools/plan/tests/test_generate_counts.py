from __future__ import annotations

import json
import shutil
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
GENERATOR = ROOT / "tools" / "plan" / "generate_counts.py"
PLAN = ROOT / "AERUNO_HANDOFF" / "MASTER_DEVELOPMENT_PLAN_v1.2" / "MASTER_DEVELOPMENT_PLAN_v1.2_CANONICAL_REVIEW_DRAFT.md"
LEDGER = ROOT / "AERUNO_HANDOFF" / "FEATURE_LEDGER.md"
CENSUS = ROOT / "docs" / "census" / "LEGACY_CENSUS.json"
TEMPLATE = ROOT / "docs" / "log" / "_TEMPLATE.md"


def run_generator(out_dir: Path, *, plan: Path = PLAN, check: bool = True) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(GENERATOR),
         "--plan", str(plan),
         "--ledger", str(LEDGER),
         "--census", str(CENSUS),
         "--template", str(TEMPLATE),
         "--out-dir", str(out_dir),
         "--date", "2026-12-13",
         "--generator-sha", "p08-test-sha",
         *( ["--check"] if check else [] )],
        cwd=ROOT,
        capture_output=True,
        text=True,
        timeout=30,
        check=False,
    )


class GenerateCountsTests(unittest.TestCase):
    def test_ac1_same_inputs_produce_byte_identical_outputs(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            a, b = Path(temp) / "a", Path(temp) / "b"
            first = run_generator(a)
            second = run_generator(b)
            self.assertEqual(first.returncode, 0, first.stdout + first.stderr)
            self.assertEqual(second.returncode, 0, second.stdout + second.stderr)
            self.assertEqual((a / "COUNTS_2026-12-13.md").read_bytes(), (b / "COUNTS_2026-12-13.md").read_bytes())
            self.assertEqual((a / "COUNTS_LATEST.json").read_bytes(), (b / "COUNTS_LATEST.json").read_bytes())

    def test_ac2_current_reconciled_source_counts_are_reproduced(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            out = Path(temp)
            result = run_generator(out)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            data = json.loads((out / "COUNTS_LATEST.json").read_text(encoding="utf-8"))
            counts = data["counts"]
            self.assertEqual(counts["feature_rows"], 34)
            self.assertEqual((counts["feature_R1"], counts["feature_LATER"], counts["feature_DROP"]), (23, 7, 4))
            self.assertEqual(counts["K_rows"], 40)
            self.assertEqual(counts["UK_rows"], 9)
            self.assertEqual(counts["AL_rows"], 21)
            self.assertEqual(counts["K_UK_AL_rows"], 70)
            self.assertEqual(counts["M_rows"], 26)
            self.assertEqual(counts["tasks"], 145)
            self.assertEqual(counts["task_graph_nodes"], 145)
            self.assertEqual(counts["task_graph_edges"], 184)
            self.assertEqual(counts["requirement_ids"], 260)
            self.assertEqual(counts["test_ids"], 116)
            historical = data["historical_review_comparison"]["historical_figures"]
            self.assertEqual(historical["feature_dispositions"], {"R1": 23, "LATER": 8, "DROP": 3})
            self.assertEqual(historical["requirement_ids_mapped"], 229)
            self.assertEqual(historical["task_needs_graph_nodes_and_edges"], {"nodes": 146, "edges": 202})
            self.assertTrue(data["historical_review_comparison"]["comparison_notes"])
            markers = {item["key"]: item["value"] for item in data["count_markers"]}
            self.assertGreaterEqual(len(markers), 14)
            self.assertEqual(markers["feature_rows"], 34)
            self.assertEqual(markers["feature_R1"], 23)
            self.assertEqual(markers["feature_LATER"], 7)
            self.assertEqual(markers["feature_DROP"], 4)
            self.assertEqual(markers["K_UK_AL_rows"], 70)
            self.assertEqual(markers["tasks"], 145)
            self.assertEqual(markers["task_graph_nodes"], 145)
            self.assertEqual(markers["task_graph_edges"], 184)
            self.assertEqual(markers["requirement_ids"], 260)
            self.assertEqual(markers["test_ids"], 116)
            self.assertEqual(markers["open_U"], 96)
            self.assertEqual(markers["open_OD"], 5)
            self.assertEqual(markers["open_G"], 7)
            self.assertEqual(markers["open_EP"], 0)

    def test_ac3_seeded_count_mismatch_fails_check(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            temp_path = Path(temp)
            seeded = temp_path / "plan-seeded.md"
            source = PLAN.read_text(encoding="utf-8")
            seeded.write_text("<!--count:feature_rows-->33\n" + source, encoding="utf-8")
            result = run_generator(temp_path / "out", plan=seeded)
            self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertIn("feature_rows says 33, generated 34", result.stderr)

    def test_ac4_gate_report_template_has_generated_counts_and_sha_block(self) -> None:
        content = TEMPLATE.read_text(encoding="utf-8")
        self.assertIn("Generated counts", content)
        self.assertIn("generator commit SHA", content)
        self.assertIn("Gate report block (C.4)", content)

    def test_ac5_runs_without_network_or_android_and_under_30_seconds(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            started = time.monotonic()
            result = run_generator(Path(temp))
            elapsed = time.monotonic() - started
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertLess(elapsed, 30.0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
