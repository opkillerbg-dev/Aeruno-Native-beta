#!/usr/bin/env python3
"""Validate an untrusted AERUNO update ZIP and optionally stage a disposable overlay."""
from __future__ import annotations
import argparse, hashlib, json, os, shutil, stat, sys, tempfile, unicodedata, zipfile
from pathlib import Path, PurePosixPath

MAX_FILES = 2000
MAX_EXPANDED = 50_000_000
PROTECTED_PREFIXES = (".github/", "tools/update/", "tools/ci/", "tools/plan/", "tools/census/", "gradle/wrapper/", "aeruno_handoff/legacy-reference/")
PROTECTED_FILES = {"gradlew", "gradlew.bat"}  # root Gradle launch scripts
KEY_NAMES = {"keystore.properties", "local.properties", "google-services.json"}
KEY_SUFFIXES = (".jks", ".keystore", ".p12", ".pfx", ".pem")
BUILD_ROOTS = ("app/", "domain/", "gradle/", "spikewriter/")
BUILD_FILES = {"build.gradle", "build.gradle.kts", "settings.gradle", "settings.gradle.kts", "gradle.properties"}

class Reject(ValueError):
    pass

def safe_path(raw: str, allow_directory: bool = False) -> str:
    if not isinstance(raw, str) or not raw or "\x00" in raw or "\\" in raw:
        raise Reject(f"invalid path: {raw!r}")
    if raw.startswith("/") or raw.startswith("//") or (len(raw) >= 2 and raw[1] == ":"):
        raise Reject(f"absolute or drive path: {raw!r}")
    if unicodedata.normalize("NFC", raw) != raw:
        raise Reject(f"non-canonical Unicode path: {raw!r}")
    is_dir = raw.endswith("/")
    if is_dir and not allow_directory:
        raise Reject(f"directory entries are not allowed: {raw!r}")
    clean = raw[:-1] if is_dir else raw
    parts = clean.split("/")
    if not clean or any(p in ("", ".", "..") for p in parts):
        raise Reject(f"dot, empty or traversal segment: {raw!r}")
    if any(":" in p or p.endswith((".", " ")) for p in parts):
        raise Reject(f"non-portable path segment: {raw!r}")
    if any(p.casefold() == ".git" for p in parts):
        raise Reject(f"Git metadata path is forbidden: {raw!r}")
    return clean

def protected_reason(path: str) -> str | None:
    folded = path.casefold()
    if folded in PROTECTED_FILES:
        return f"protected path: {path}"
    for prefix in PROTECTED_PREFIXES:
        if folded.startswith(prefix):
            return f"protected path: {path}"
    parts = folded.split("/")
    name = parts[-1]
    if name in KEY_NAMES or name == ".env" or name.startswith(".env.") or name.endswith(KEY_SUFFIXES):
        return f"key/secret-like path: {path}"
    return None

def is_build_path(path: str) -> bool:
    folded = path.casefold()
    return folded.startswith(BUILD_ROOTS) or PurePosixPath(path).name.casefold() in BUILD_FILES

def safe_target(root: Path, rel: str) -> Path:
    root = root.resolve()
    target = root.joinpath(*rel.split("/"))
    # Refuse symlinks anywhere in the destination chain (including the target).
    cursor = root
    parts = rel.split("/")
    for index, part in enumerate(parts):
        cursor = cursor / part
        if cursor.is_symlink():
            raise Reject(f"repository path traverses a symlink: {rel}")
        if index < len(parts) - 1 and cursor.exists() and not cursor.is_dir():
            raise Reject(f"repository path has a non-directory parent: {rel}")
    if target.exists() and target.is_dir():
        raise Reject(f"destination is an existing directory: {rel}")
    resolved = target.resolve(strict=False)
    if resolved != root and root not in resolved.parents:
        raise Reject(f"destination escapes repository: {rel}")
    return target

def existing_casefold_map(root: Path) -> dict[str, str]:
    result: dict[str, str] = {}
    for base, dirs, files in os.walk(root, followlinks=False):
        dirs[:] = [d for d in dirs if d != ".git"]
        for name in files + dirs:
            path = (Path(base) / name).relative_to(root).as_posix()
            if path == "update.zip":
                continue
            folded = path.casefold()
            previous = result.get(folded)
            if previous is not None and previous != path:
                raise Reject(
                    f"repository already contains a case-folding collision: {previous} / {path}"
                )
            result[folded] = path
    return result

def read_delete_list(data: bytes, repo_root: Path) -> list[str]:
    try:
        text = data.decode("utf-8", errors="strict")
    except UnicodeDecodeError as e:
        raise Reject(f"DELETE.txt must be UTF-8: {e}")
    result, seen = [], set()
    for line_no, line in enumerate(text.splitlines(), 1):
        if not line.strip():
            continue
        path = safe_path(line)
        if path.casefold() == "delete.txt" or path.casefold() == "update.zip":
            raise Reject(f"DELETE.txt line {line_no}: cannot delete control file {path}")
        reason = protected_reason(path)
        if reason:
            raise Reject(f"DELETE.txt line {line_no}: {reason}")
        if path.casefold().startswith("docs/log/"):
            raise Reject(f"DELETE.txt line {line_no}: existing evidence logs are immutable: {path}")
        key = path.casefold()
        if key in seen:
            raise Reject(f"DELETE.txt line {line_no}: duplicate/case-colliding deletion {path}")
        seen.add(key)
        target = safe_target(repo_root, path)
        if not target.exists() or not target.is_file():
            raise Reject(f"DELETE.txt line {line_no}: target is not an existing file: {path}")
        result.append(path)
    return sorted(result)

def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()

def inspect_zip(zip_path: Path, repo_root: Path) -> dict:
    repo_root = repo_root.resolve()
    if not zipfile.is_zipfile(zip_path):
        raise Reject("update input is not a valid ZIP")
    files, seen, zip_directories, deletions, delete_seen = [], set(), set(), [], False
    expanded = 0
    existing = existing_casefold_map(repo_root)
    with zipfile.ZipFile(zip_path) as zf:
        infos = zf.infolist()
        file_infos = [i for i in infos if not i.is_dir()]
        if len(file_infos) > MAX_FILES:
            raise Reject(f"ZIP has {len(file_infos)} files; maximum is {MAX_FILES}")
        for info in infos:
            raw = info.filename
            rel = safe_path(raw, allow_directory=info.is_dir())
            if rel.casefold() == "update.zip" or rel.casefold().startswith("update.zip/"):
                raise Reject(f"reserved workflow input path: {rel}")
            if info.is_dir():
                reason = protected_reason(rel + "/")
                if reason:
                    raise Reject(reason)
                key = rel.casefold()
                if key in seen:
                    raise Reject(f"ZIP path is both a file and directory: {rel}")
                if key in zip_directories:
                    raise Reject(f"duplicate or case-folding directory collision in ZIP: {rel}")
                if key in existing and existing[key] != rel:
                    raise Reject(f"case-folding collision with repository path {existing[key]}: {rel}")
                zip_directories.add(key)
                continue
            if info.flag_bits & 0x1:
                raise Reject(f"encrypted ZIP entries are not allowed: {rel}")
            mode = (info.external_attr >> 16) & 0xFFFF
            kind = stat.S_IFMT(mode)
            if kind == stat.S_IFLNK:
                raise Reject(f"symlink entry is not allowed: {rel}")
            if kind not in (0, stat.S_IFREG):
                raise Reject(f"device or special file is not allowed: {rel}")
            reason = protected_reason(rel)
            if reason:
                raise Reject(reason)
            key = rel.casefold()
            if key in seen or key in zip_directories:
                raise Reject(f"duplicate, case-folding or file/directory collision in ZIP: {rel}")
            parts = rel.split("/")
            for i in range(1, len(parts)):
                parent = "/".join(parts[:i]).casefold()
                if parent in seen:
                    raise Reject(f"file is used as a directory in ZIP: {parts[:i]}")
            if any(existing_file.startswith(key + "/") for existing_file in seen):
                raise Reject(f"file path conflicts with nested ZIP entry: {rel}")
            seen.add(key)
            if key in existing and existing[key] != rel:
                raise Reject(f"case-folding collision with repository path {existing[key]}: {rel}")
            parts = rel.split("/")
            for i in range(1, len(parts)):
                parent = "/".join(parts[:i])
                found = existing.get(parent.casefold())
                if found is not None and found != parent:
                    raise Reject(f"case-folding collision with repository directory {found}: {parent}")
            target = safe_target(repo_root, rel)
            if rel.casefold().startswith("docs/log/") and target.exists():
                raise Reject(f"existing evidence log entries are immutable: {rel}")
            if key == "delete.txt":
                if rel != "DELETE.txt":
                    raise Reject("DELETE.txt must use this exact root-level spelling")
                delete_seen = True
                expanded += info.file_size
                if expanded > MAX_EXPANDED:
                    raise Reject(f"expanded ZIP exceeds {MAX_EXPANDED} bytes (50 MB)")
                data = zf.read(info)
                deletions = read_delete_list(data, repo_root)
                continue
            expanded += info.file_size
            if expanded > MAX_EXPANDED:
                raise Reject(f"expanded ZIP exceeds {MAX_EXPANDED} bytes (50 MB)")
            digest = hashlib.sha256()
            actual_size = 0
            with zf.open(info, "r") as src:
                while True:
                    chunk = src.read(1024 * 1024)
                    if not chunk:
                        break
                    actual_size += len(chunk)
                    if actual_size > info.file_size or expanded - info.file_size + actual_size > MAX_EXPANDED:
                        raise Reject(f"entry expands beyond declared/allowed size: {rel}")
                    digest.update(chunk)
            if actual_size != info.file_size:
                raise Reject(f"ZIP size mismatch for {rel}: declared {info.file_size}, read {actual_size}")
            files.append({"path": rel, "size": actual_size, "sha256": digest.hexdigest()})
    if not files and not deletions:
        raise Reject("update ZIP contains no usable files or deletions")
    overlap = {row["path"].casefold() for row in files} & {path.casefold() for path in deletions}
    if overlap:
        raise Reject("a path cannot be both written and deleted: " + ", ".join(sorted(overlap)))
    build_affecting = any(is_build_path(x["path"]) for x in files) or any(is_build_path(x) for x in deletions)
    deletion_needs_build = any(x.startswith(BUILD_ROOTS) for x in deletions)
    return {"format_version": 1, "zip_sha256": sha256_file(zip_path),
            "file_count": len(files), "expanded_bytes": expanded,
            "files": sorted(files, key=lambda x: x["path"]), "deletions": deletions,
            "build_affecting": build_affecting, "deletion_needs_build": deletion_needs_build,
            "build_status": "pending" if build_affecting or deletion_needs_build else "not_required"}

def stage_overlay(repo_root: Path, overlay_dir: Path, manifest: dict, zip_path: Path) -> None:
    repo_root, overlay_dir = repo_root.resolve(), overlay_dir.resolve()
    if overlay_dir.exists():
        shutil.rmtree(overlay_dir)
    def ignore(directory, names):
        ignored = {".git", ".gradle", ".kotlin", "build", "update.zip", "node_modules", ".idea"}
        return [n for n in names if n in ignored]
    shutil.copytree(repo_root, overlay_dir, ignore=ignore, symlinks=False)
    with zipfile.ZipFile(zip_path) as zf:
        for record in manifest["files"]:
            target = safe_target(overlay_dir, record["path"])
            target.parent.mkdir(parents=True, exist_ok=True)
            with zf.open(record["path"]) as src, target.open("wb") as dst:
                shutil.copyfileobj(src, dst)
    for rel in manifest["deletions"]:
        target = safe_target(overlay_dir, rel)
        if target.exists():
            target.unlink()

def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--zip", dest="zip_path", default="update.zip")
    ap.add_argument("--repo-root", default=".")
    ap.add_argument("--manifest", default="manifest.json")
    ap.add_argument("--report", default="preflight-report.md")
    ap.add_argument("--overlay-dir")
    ap.add_argument("--mark-build-green", action="store_true")
    args = ap.parse_args()
    manifest_path, report_path = Path(args.manifest), Path(args.report)
    if args.mark_build_green:
        data = json.loads(manifest_path.read_text(encoding="utf-8"))
        data["build_status"] = "green"
        manifest_path.write_text(json.dumps(data, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        return 0
    try:
        result = inspect_zip(Path(args.zip_path), Path(args.repo_root))
        result["source_commit"] = os.getenv("GITHUB_SHA", "local")
        result["build_run_id"] = os.getenv("GITHUB_RUN_ID", "local")
        result["preflight_base_commit"] = os.getenv(
            "AERUNO_PREFLIGHT_BASE_SHA", os.getenv("GITHUB_SHA", "local")
        )
        if args.overlay_dir:
            stage_overlay(Path(args.repo_root), Path(args.overlay_dir), result, Path(args.zip_path))
        manifest_path.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        report_path.write_text("# Update ZIP preflight\n\n**Result:** PASS\n\n" +
            f"- Files: {result['file_count']}\n- Expanded bytes: {result['expanded_bytes']} / {MAX_EXPANDED}\n" +
            f"- Deletions: {len(result['deletions'])}\n- BUILD-AFFECTING: {str(result['build_affecting']).upper()}\n" +
            f"- Build required for deletions: {result['deletion_needs_build']}\n- Build status: {result['build_status']}\n" +
            f"- ZIP SHA-256: `{result['zip_sha256']}`\n", encoding="utf-8")
        return 0
    except Exception as e:
        report_path.write_text(f"# Update ZIP preflight\n\n**Result:** FAIL\n\n`{type(e).__name__}: {e}`\n", encoding="utf-8")
        print(f"PRE-FLIGHT REJECTED: {e}", file=sys.stderr)
        return 2

if __name__ == "__main__":
    raise SystemExit(main())
