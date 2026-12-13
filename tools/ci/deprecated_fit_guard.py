#!/usr/bin/env python3
"""Fail closed if Native source or Gradle configuration references deprecated Google Fit APIs."""
from __future__ import annotations
import argparse, re, sys
from pathlib import Path

SOURCE_ROOTS = ("app/src", "domain/src", "spikewriter/src")
BUILD_FILES = ("build.gradle", "build.gradle.kts", "settings.gradle", "settings.gradle.kts", "gradle.properties")
BUILD_DIRS = ("gradle",)
BANNED = [
    re.compile(r"\b(?:Fitness|HistoryClient|RecordingClient|SensorsClient|SessionsClient|ConfigClient|GoalsClient|BleClient)\b"),
    re.compile(r"\bGoogleSignIn\b"),
    re.compile(r"com\.google\.android\.gms\.fitness"),
    re.compile(r"(?:fitness\.googleapis\.com|www\.googleapis\.com/fitness)"),
    re.compile(r"\b(?:FITNESS_ACTIVITY_READ|FITNESS_ACTIVITY_WRITE|FITNESS_LOCATION_READ|FITNESS_LOCATION_WRITE|FITNESS_BODY_READ|FITNESS_BODY_WRITE)\b"),
]
FALLBACK = re.compile(r"\b(?:FitnessLocal|LocalRecordingClient|LocalDataType)\b")
FIT_DEP = re.compile(r"play-services-fitness", re.I)

def od03_approved(root: Path) -> bool:
    logs = root / "docs/log"
    if not logs.exists(): return False
    for path in logs.glob("*.md"):
        try: text = path.read_text(encoding="utf-8")
        except UnicodeError: continue
        if re.search(r"(?im)^\s*OD-03\s*:\s*APPROVED\b", text): return True
    return False

def scan_project(root: Path) -> list[str]:
    issues=[]; approved=od03_approved(root)
    files=[]
    for rel in SOURCE_ROOTS:
        base=root/rel
        if base.exists(): files.extend(p for p in base.rglob("*") if p.is_file() and p.suffix in {".kt",".java",".xml",".js",".ts"})
    for rel in BUILD_FILES:
        p=root/rel
        if p.is_file(): files.append(p)
    for rel in BUILD_DIRS:
        base=root/rel
        if base.exists(): files.extend(p for p in base.rglob("*") if p.is_file() and p.suffix in {".toml",".gradle",".kts"})
    for path in sorted(set(files)):
        try: text=path.read_text(encoding="utf-8")
        except (UnicodeError,OSError) as e:
            issues.append(f"{path.relative_to(root)}: cannot inspect source: {e}"); continue
        rel=path.relative_to(root).as_posix()
        for pattern in BANNED:
            for match in pattern.finditer(text):
                line=text.count("\n",0,match.start())+1
                issues.append(f"{rel}:{line}: prohibited Google Fit API/scope `{match.group(0)}`")
        if not approved:
            for match in FALLBACK.finditer(text):
                line=text.count("\n",0,match.start())+1
                issues.append(f"{rel}:{line}: Recording API on mobile fallback `{match.group(0)}` is blocked until OD-03 approval")
        if path.suffix in {".toml",".gradle",".kts"} and FIT_DEP.search(text) and not approved:
            issues.append(f"{rel}: play-services-fitness dependency is blocked until OD-03 approval")
    return sorted(set(issues))

def main() -> int:
    ap=argparse.ArgumentParser(); ap.add_argument("--root",default="."); args=ap.parse_args()
    issues=scan_project(Path(args.root).resolve())
    if issues:
        print("deprecated-fit-guard: FAIL")
        print("\n".join("- "+x for x in issues)); return 1
    print("deprecated-fit-guard: PASS — no prohibited Fit APIs, scopes, or unapproved fallback dependencies found.")
    return 0
if __name__=="__main__": raise SystemExit(main())
