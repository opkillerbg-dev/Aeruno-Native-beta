#!/usr/bin/env python3
"""T-LGX-10: reject superseded prototype-era instructions in active documentation."""
from __future__ import annotations

import argparse
from pathlib import Path
import sys

DOCUMENT_SUFFIXES = {".md", ".mdx", ".rst", ".txt", ".adoc"}


def _stale_phrases() -> tuple[str, ...]:
    # Split fragments so this guard does not match its own source text.
    return (
        "".join(("No repo ", "secrets needed")),
        "".join(("This bounded prototype experiment ", "uses mock data only")),
        "".join(("One card at a time", " (section 9)")),
        "".join(("Keep the temporary native ", "app ID")),
        "".join(("DataStore is the proposal", " for settings")),
    )


def _is_historical(path: Path) -> bool:
    """Historical folders are preserved verbatim and excluded from current-doc checks."""
    for part in path.parts:
        folded = part.casefold()
        if folded == "historical" or folded.startswith("historical_") or folded.startswith("historical-"):
            return True
    return False


def find_stale_references(root: Path) -> list[tuple[str, int, str]]:
    """Return (relative path, one-based line, phrase) for active-doc matches."""
    root = root.resolve()
    findings: list[tuple[str, int, str]] = []
    phrases = tuple(phrase.casefold() for phrase in _stale_phrases())

    for path in sorted(root.rglob("*")):
        if not path.is_file():
            continue
        try:
            relative = path.relative_to(root)
        except ValueError:
            continue
        if _is_historical(relative):
            continue
        if any(part.casefold() in {".git", ".gradle", "build", ".idea"} for part in relative.parts):
            continue
        if path.suffix.casefold() not in DOCUMENT_SUFFIXES:
            continue
        try:
            content = path.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue

        for line_number, line in enumerate(content.splitlines(), start=1):
            folded_line = line.casefold()
            for phrase in phrases:
                if phrase in folded_line:
                    findings.append((relative.as_posix(), line_number, phrase))

    return findings


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Check active docs for superseded prototype-era instructions.")
    parser.add_argument("--root", default=".", help="repository root to scan")
    args = parser.parse_args(argv)

    root = Path(args.root)
    if not root.is_dir():
        print(f"stale-document-guard: repository root not found: {root}", file=sys.stderr)
        return 2

    findings = find_stale_references(root)
    if findings:
        for path, line, phrase in findings:
            print(f"STALE {path}:{line}: {phrase}", file=sys.stderr)
        print(f"stale-document-guard: FAIL ({len(findings)} matches)", file=sys.stderr)
        return 1

    print("stale-document-guard: PASS — no superseded prototype-era instructions in active documentation.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
