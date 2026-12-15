#!/usr/bin/env python3
"""Preserve a useful Zone 1 report when candidate checks fail."""
from __future__ import annotations

import argparse
from pathlib import Path


def record_failure(report_path: Path) -> None:
    report_path.parent.mkdir(parents=True, exist_ok=True)
    if report_path.exists():
        content = report_path.read_text(encoding="utf-8")
        if "**Candidate checks:** FAIL" in content or "**Result:** FAIL" in content:
            return
        if "**Result:** PASS" in content:
            content = content.rstrip() + (
                "\n\n**Candidate checks:** FAIL\n\n"
                "One or more preflight candidate checks failed. "
                "See the failed GitHub Actions step for details.\n"
            )
        else:
            content = (
                "# Update ZIP preflight\n\n**Result:** FAIL\n\n"
                "The preflight workflow did not complete successfully. "
                "See the failed GitHub Actions step for details.\n"
            )
    else:
        content = (
            "# Update ZIP preflight\n\n**Result:** FAIL\n\n"
            "The preflight workflow failed before a report could be generated. "
            "See the failed GitHub Actions step for details.\n"
        )
    report_path.write_text(content, encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--report", required=True)
    args = parser.parse_args()
    record_failure(Path(args.report))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
