from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "tools" / "ci"))

from stale_document_guard import find_stale_references, _stale_phrases  # noqa: E402


class StaleDocumentGuardTests(unittest.TestCase):
    def test_current_repository_has_no_superseded_active_instructions(self) -> None:
        findings = find_stale_references(ROOT)
        details = "\n".join(f"{path}:{line}: {phrase}" for path, line, phrase in findings)
        self.assertEqual(findings, [], details)

    def test_stale_phrase_is_reported_with_path_and_line(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            target = root / "README.md"
            phrase = _stale_phrases()[0]
            target.write_text("Current guidance.\n" + phrase + "\n", encoding="utf-8")
            findings = find_stale_references(root)

        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0][0], "README.md")
        self.assertEqual(findings[0][1], 2)

    def test_historical_folder_is_preserved_and_exempt(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            target = root / "docs" / "historical" / "old.md"
            target.parent.mkdir(parents=True)
            target.write_text(_stale_phrases()[0], encoding="utf-8")
            findings = find_stale_references(root)

        self.assertEqual(findings, [])

    def test_nested_historical_originals_folder_is_exempt(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            target = root / "docs" / "HISTORICAL_ORIGINALS" / "old.md"
            target.parent.mkdir(parents=True)
            target.write_text(_stale_phrases()[1], encoding="utf-8")
            findings = find_stale_references(root)

        self.assertEqual(findings, [])

    def test_non_document_files_are_not_scanned(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            target = root / "src" / "Example.kt"
            target.parent.mkdir(parents=True)
            target.write_text(_stale_phrases()[0], encoding="utf-8")
            findings = find_stale_references(root)

        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main(verbosity=2)
