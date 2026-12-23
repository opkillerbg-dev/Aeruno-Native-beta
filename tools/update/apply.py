#!/usr/bin/env python3
"""Apply only the exact files in a successful preflight manifest; never execute ZIP content."""
from __future__ import annotations
import argparse, hashlib, json, os, shutil, stat, sys, tempfile, zipfile
from pathlib import Path
from preflight import Reject, inspect_zip, safe_target

def apply(zip_path: Path, manifest_path: Path, repo_root: Path, expected_branch: str) -> list[str]:
    repo_root = repo_root.resolve()
    branch = os.getenv("GITHUB_REF_NAME", "main")
    if expected_branch != "main" or branch != "main":
        raise Reject(f"apply allowed only on main; ref is {branch!r}")
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    expected_commit = os.getenv("GITHUB_SHA")
    expected_run = os.getenv("GITHUB_RUN_ID")
    if expected_commit and manifest.get("source_commit") != expected_commit:
        raise Reject("preflight manifest was created for a different commit")
    if expected_run and manifest.get("build_run_id") != expected_run:
        raise Reject("preflight manifest belongs to a different workflow run")
    fresh = inspect_zip(zip_path, repo_root)
    for key in ("zip_sha256", "files", "deletions", "file_count", "expanded_bytes", "build_affecting", "deletion_needs_build"):
        if manifest.get(key) != fresh.get(key):
            raise Reject(f"preflight manifest mismatch for {key}")
    if fresh["deletion_needs_build"] and manifest.get("build_status") != "green":
        raise Reject("deletions under app/, domain/, gradle/ or spikewriter/ require a green candidate build")
    if fresh["build_affecting"] and manifest.get("build_status") != "green":
        raise Reject("BUILD-AFFECTING update lacks successful preflight build evidence")
    # Validate every deletion target before the first write; the working tree stays untouched on validation failure.
    deletion_targets = []
    for rel in fresh["deletions"]:
        target = safe_target(repo_root, rel)
        if not target.is_file() or target.is_symlink():
            raise Reject(f"deletion target changed after preflight: {rel}")
        deletion_targets.append((rel, target))
    with zipfile.ZipFile(zip_path) as zf:
        for row in fresh["files"]:
            target = safe_target(repo_root, row["path"])
            target.parent.mkdir(parents=True, exist_ok=True)
            fd, tmp_name = tempfile.mkstemp(prefix=".aeruno-apply-", dir=target.parent)
            tmp = Path(tmp_name)
            try:
                with os.fdopen(fd, "wb") as dst, zf.open(row["path"]) as src:
                    digest = hashlib.sha256()
                    size = 0
                    while True:
                        chunk = src.read(1024 * 1024)
                        if not chunk: break
                        digest.update(chunk); size += len(chunk); dst.write(chunk)
                if size != row["size"] or digest.hexdigest() != row["sha256"]:
                    raise Reject(f"file changed after preflight: {row['path']}")
                # mkstemp creates 0600. Keep the existing mode so executable files stay executable.
                os.chmod(tmp, stat.S_IMODE(target.stat().st_mode) if target.exists() else 0o644)
                os.replace(tmp, target)
            finally:
                tmp.unlink(missing_ok=True)
    changed = []
    for rel, target in deletion_targets:
        target.unlink(); changed.append(rel)
    changed.extend(x["path"] for x in fresh["files"])
    return sorted(changed)

def main() -> int:
    ap=argparse.ArgumentParser()
    ap.add_argument("--zip",default="update.zip")
    ap.add_argument("--manifest",required=True)
    ap.add_argument("--repo-root",default=".")
    ap.add_argument("--expected-branch",default="main")
    ap.add_argument("--output",default="apply-summary.txt")
    args=ap.parse_args()
    try:
        paths=apply(Path(args.zip),Path(args.manifest),Path(args.repo_root),args.expected_branch)
        Path(args.output).write_text("Applied by bytes only; no ZIP content executed.\n"+"\n".join(paths)+"\n",encoding="utf-8")
        print(f"APPLIED {len(paths)} validated paths")
        return 0
    except Exception as e:
        print(f"APPLY REJECTED: {type(e).__name__}: {e}",file=sys.stderr)
        return 2
if __name__ == "__main__": raise SystemExit(main())
