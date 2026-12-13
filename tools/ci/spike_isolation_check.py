#!/usr/bin/env python3
"""P0.5 guard: keep sensors/read Health Connect in the spike variant and WRITE_STEPS in the separate test app."""
from __future__ import annotations
import argparse
import re
import subprocess
import sys
import zipfile
from pathlib import Path

SPIKE_MARKER = b"AERUNO_P0_5_SPIKE_DIAGNOSTICS_ONLY"
FORBIDDEN_MAIN = (
    "android.permission.health.READ_STEPS",
    "android.permission.health.WRITE_STEPS",
    "android.permission.ACTIVITY_RECOGNITION",
    "android.permission.ACCESS_FINE_LOCATION",
    "android.permission.ACCESS_COARSE_LOCATION",
    "HealthPermission.getWritePermission",
    "insertRecords(",
)

def source_issues(root: Path) -> list[str]:
    errors: list[str] = []
    main = root / "app/src/main"
    if not main.is_dir():
        return ["app/src/main is missing"]
    for path in sorted(p for p in main.rglob("*") if p.is_file() and p.suffix.lower() in {".kt", ".java", ".xml"}):
        try:
            content = path.read_text(encoding="utf-8")
        except (UnicodeError, OSError) as exc:
            errors.append(f"{path.relative_to(root)}: cannot inspect: {exc}")
            continue
        for token in FORBIDDEN_MAIN:
            if token in content:
                errors.append(f"{path.relative_to(root)}: forbidden main-source permission/write marker {token}")
    spike_manifest = root / "app/src/spike/AndroidManifest.xml"
    if not spike_manifest.is_file():
        errors.append("app/src/spike/AndroidManifest.xml is missing")
    else:
        text = spike_manifest.read_text(encoding="utf-8")
        if "android.permission.health.READ_STEPS" not in text:
            errors.append("spike manifest must declare READ_STEPS")
        if "android.permission.health.WRITE_STEPS" in text:
            errors.append("spike manifest must not declare WRITE_STEPS")
    spike_sources = list((root / "app/src/spike").rglob("*.kt")) if (root / "app/src/spike").exists() else []
    if not any(SPIKE_MARKER.decode() in p.read_text(encoding="utf-8") for p in spike_sources):
        errors.append("spike-only diagnostic marker is missing from spike sources")
    for path in spike_sources:
        text = path.read_text(encoding="utf-8")
        for token in ("android.permission.health.WRITE_STEPS", "HealthPermission.getWritePermission", "insertRecords("):
            if token in text:
                errors.append(f"{path.relative_to(root)}: spike must not contain Health Connect write code ({token})")
    writer_manifest = root / "spikewriter/src/main/AndroidManifest.xml"
    if not writer_manifest.is_file():
        errors.append("spikewriter manifest is missing")
    else:
        text = writer_manifest.read_text(encoding="utf-8")
        if "android.permission.health.WRITE_STEPS" not in text:
            errors.append("spikewriter manifest must declare WRITE_STEPS")
        if "android.permission.health.READ_STEPS" in text:
            errors.append("spikewriter does not need READ_STEPS")
    writer_sources = list((root / "spikewriter/src/main").rglob("*.kt")) if (root / "spikewriter/src/main").exists() else []
    combined_writer = "\n".join(p.read_text(encoding="utf-8") for p in writer_sources)
    for token in ("AlertDialog", "insertRecords(", "deleteRecords<StepsRecord>", "clientRecordIdsList", "aeruno-p0-5-d09-overlap-test"):
        if token not in combined_writer:
            errors.append(f"spikewriter source is missing required manual-write/cleanup marker: {token}")
    return errors

def badging_package(aapt2: Path, apk: Path) -> str:
    result = subprocess.run([str(aapt2), "dump", "badging", str(apk)], capture_output=True, text=True, check=True)
    match = re.search(r"(?m)^package: name='([^']+)'", result.stdout)
    if not match:
        raise ValueError(f"could not read package from {apk}")
    return match.group(1)

def apk_permissions(aapt2: Path, apk: Path) -> str:
    result = subprocess.run([str(aapt2), "dump", "permissions", str(apk)], capture_output=True, text=True, check=True)
    return result.stdout

def dex_has_marker(apk: Path) -> bool:
    with zipfile.ZipFile(apk) as archive:
        return any(SPIKE_MARKER in archive.read(name) for name in archive.namelist() if re.fullmatch(r"classes\d*\.dex", name))

def verify_apks(aapt2: Path, debug: Path, spike: Path, release: Path, writer: Path) -> list[str]:
    errors: list[str] = []
    expected = {
        debug: "com.aeruno.nativeprototype",
        spike: "com.aeruno.nativeprototype.spike",
        release: "com.aeruno.nativeprototype.release-placeholder",
        writer: "com.aeruno.nativeprototype.spikewriter",
    }
    for apk, package in expected.items():
        if not apk.is_file():
            errors.append(f"APK not found: {apk}")
            continue
        try:
            actual = badging_package(aapt2, apk)
            if actual != package:
                errors.append(f"{apk}: expected package {package}, got {actual}")
        except Exception as exc:
            errors.append(f"{apk}: package check failed: {exc}")
    for apk, forbidden, required in [
        (debug, ("android.permission.health.READ_STEPS", "android.permission.health.WRITE_STEPS", "android.permission.ACTIVITY_RECOGNITION", "android.permission.ACCESS_FINE_LOCATION"), ()),
        (spike, ("android.permission.health.WRITE_STEPS",), ("android.permission.health.READ_STEPS", "android.permission.ACTIVITY_RECOGNITION", "android.permission.ACCESS_FINE_LOCATION")),
        (release, ("android.permission.health.READ_STEPS", "android.permission.health.WRITE_STEPS", "android.permission.ACTIVITY_RECOGNITION", "android.permission.ACCESS_FINE_LOCATION"), ()),
        (writer, ("android.permission.health.READ_STEPS", "android.permission.ACTIVITY_RECOGNITION", "android.permission.ACCESS_FINE_LOCATION"), ("android.permission.health.WRITE_STEPS",)),
    ]:
        if not apk.is_file():
            continue
        try:
            permissions = apk_permissions(aapt2, apk)
            for item in forbidden:
                if item in permissions:
                    errors.append(f"{apk}: unexpectedly declares {item}")
            for item in required:
                if item not in permissions:
                    errors.append(f"{apk}: missing required {item}")
        except Exception as exc:
            errors.append(f"{apk}: permission check failed: {exc}")
    if spike.is_file() and not dex_has_marker(spike):
        errors.append("spike APK does not contain the P0.5 marker")
    if release.is_file() and dex_has_marker(release):
        errors.append("release APK contains spike-only code")
    if writer.is_file() and not zipfile.is_zipfile(writer):
        errors.append("spikewriter artifact is not a valid APK archive")
    return errors

def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", default=".")
    parser.add_argument("--source-only", action="store_true")
    parser.add_argument("--aapt2")
    parser.add_argument("--debug-apk")
    parser.add_argument("--spike-apk")
    parser.add_argument("--release-apk")
    parser.add_argument("--writer-apk")
    args = parser.parse_args()
    root = Path(args.root).resolve()
    errors = source_issues(root)
    if not args.source_only:
        required = [args.aapt2, args.debug_apk, args.spike_apk, args.release_apk, args.writer_apk]
        if any(not value for value in required):
            errors.append("APK verification requires --aapt2 and all four --*-apk paths")
        elif not errors:
            errors.extend(verify_apks(Path(args.aapt2), *(Path(p) for p in required[1:])))
    if errors:
        print("spike-isolation-check: FAIL")
        print("\n".join("- " + error for error in errors))
        return 1
    print("spike-isolation-check: PASS — main app stays permission/write-free; only spike and writer variants contain their declared permissions; release excludes spike code.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
