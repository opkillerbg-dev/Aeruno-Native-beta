#!/usr/bin/env python3
"""Apply one queued update ZIP to the latest safe main tree, preserving newer uploads."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
from pathlib import Path

SHA = re.compile(r"^[0-9a-f]{40}$")


class PublishError(RuntimeError):
    pass


def git(repo: Path, *args: str, check: bool = True) -> subprocess.CompletedProcess[str]:
    result = subprocess.run(
        ["git", "-C", str(repo), *args],
        capture_output=True,
        text=True,
        timeout=120,
        check=False,
    )
    if check and result.returncode:
        detail = (result.stderr or result.stdout).strip()
        raise PublishError(f"git {' '.join(args)} failed ({result.returncode}): {detail}")
    return result


def fetch_latest_main(source_repo: Path) -> str:
    shallow = git(source_repo, "rev-parse", "--is-shallow-repository").stdout.strip()
    fetch_args = ["fetch", "--no-tags"]
    if shallow == "true":
        fetch_args.append("--unshallow")
    fetch_args += [
        "origin",
        "+refs/heads/main:refs/remotes/origin/main",
    ]
    git(source_repo, *fetch_args)
    return git(source_repo, "rev-parse", "refs/remotes/origin/main").stdout.strip()


def assert_upload_event_precedes_tested_base(
    source_repo: Path, event_commit: str, tested_base: str
) -> None:
    event_is_ancestor = git(
        source_repo,
        "merge-base",
        "--is-ancestor",
        event_commit,
        tested_base,
        check=False,
    )
    if event_is_ancestor.returncode:
        raise PublishError(
            "the preflight base does not include the upload event commit; "
            "refusing a detached or stale update artifact"
        )


def assert_only_upload_zip_advanced(
    source_repo: Path, tested_base: str, latest_main: str
) -> None:
    ancestor = git(
        source_repo,
        "merge-base",
        "--is-ancestor",
        tested_base,
        latest_main,
        check=False,
    )
    if ancestor.returncode:
        raise PublishError(
            "main no longer descends from the exact base tested in Zone 1; "
            "refusing to apply against changed history"
        )

    diff = git(
        source_repo,
        "diff",
        "--quiet",
        f"{tested_base}..{latest_main}",
        "--",
        ".",
        ":(exclude)update.zip",
        check=False,
    )
    if diff.returncode == 1:
        raise PublishError(
            "main changed outside update.zip after Zone 1 tested its candidate; "
            "the update is retained for a fresh preflight"
        )
    if diff.returncode != 0:
        raise PublishError("could not verify changes between the tested and current main trees")


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def publish_update(
    source_repo: Path,
    zip_path: Path,
    manifest_path: Path,
    worktree_path: Path,
    max_push_attempts: int = 5,
) -> int:
    source_repo = source_repo.resolve()
    zip_path = zip_path.resolve()
    manifest_path = manifest_path.resolve()
    worktree_path = worktree_path.resolve()

    if os.getenv("GITHUB_REF_NAME", "main") != "main":
        raise PublishError("publishing is allowed only for the main branch")
    if max_push_attempts < 1 or max_push_attempts > 10:
        raise PublishError("max push attempts must be between 1 and 10")
    if not source_repo.is_dir() or not (source_repo / ".git").exists():
        raise PublishError("trusted source checkout is not a Git working tree")
    if not zip_path.is_file() or zip_path.is_symlink():
        raise PublishError("downloaded update ZIP is missing or is not a regular file")
    if not manifest_path.is_file():
        raise PublishError("preflight manifest is missing")

    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    event_commit = str(manifest.get("source_commit", ""))
    tested_base = str(manifest.get("preflight_base_commit", ""))
    run_id = str(manifest.get("build_run_id", ""))
    if not SHA.fullmatch(event_commit) or not SHA.fullmatch(tested_base):
        raise PublishError("manifest is missing a valid event commit or tested main base")
    if not run_id:
        raise PublishError("manifest is missing its workflow run ID")

    source_head = git(source_repo, "rev-parse", "HEAD").stdout.strip()
    expected_sha = os.getenv("GITHUB_SHA")
    if source_head != event_commit or (expected_sha and expected_sha != event_commit):
        raise PublishError("trusted checkout, workflow event and preflight manifest do not match")
    expected_run = os.getenv("GITHUB_RUN_ID")
    if expected_run and expected_run != run_id:
        raise PublishError("preflight manifest belongs to a different workflow run")

    archive_hash = sha256_file(zip_path)
    if archive_hash != manifest.get("zip_sha256"):
        raise PublishError("downloaded ZIP does not match the preflight manifest SHA-256")

    worktree_path.parent.mkdir(parents=True, exist_ok=True)
    if worktree_path.exists():
        raise PublishError(f"temporary publish worktree already exists: {worktree_path}")

    created_worktree = False
    try:
        latest = fetch_latest_main(source_repo)
        assert_upload_event_precedes_tested_base(source_repo, event_commit, tested_base)
        assert_only_upload_zip_advanced(source_repo, tested_base, latest)
        git(source_repo, "worktree", "add", "--detach", str(worktree_path), latest)
        created_worktree = True

        apply_script = Path(__file__).with_name("apply.py")
        summary_path = worktree_path.parent / f"apply-summary-{run_id}.txt"
        publish_env = os.environ.copy()
        publish_env["GITHUB_REF_NAME"] = "main"
        publish_env["GITHUB_SHA"] = event_commit
        publish_env["GITHUB_RUN_ID"] = run_id

        for attempt in range(1, max_push_attempts + 1):
            # Rebuild the proposed commit from the newest remote main on every
            # attempt. Never try to merge/rebase an already-applied ZIP commit.
            if attempt > 1:
                latest = fetch_latest_main(source_repo)
                assert_only_upload_zip_advanced(source_repo, tested_base, latest)

            git(worktree_path, "reset", "--hard", latest)
            git(worktree_path, "clean", "-fd")

            applied = subprocess.run(
                [
                    sys.executable,
                    str(apply_script),
                    "--zip", str(zip_path),
                    "--manifest", str(manifest_path),
                    "--repo-root", str(worktree_path),
                    "--expected-branch", "main",
                    "--output", str(summary_path),
                ],
                capture_output=True,
                text=True,
                timeout=120,
                check=False,
                env=publish_env,
            )
            if applied.returncode:
                raise PublishError(
                    "trusted Zone 2 apply rejected the artifact: "
                    + (applied.stderr or applied.stdout).strip()
                )

            pending_zip = worktree_path / "update.zip"
            if pending_zip.is_symlink():
                raise PublishError("current main has a symlink at the reserved update.zip path")
            if pending_zip.exists():
                if not pending_zip.is_file():
                    raise PublishError("current main update.zip path is not a regular file")
                if sha256_file(pending_zip) == archive_hash:
                    pending_zip.unlink()
                    print("Removed update.zip because it matches the artifact processed by this run.")
                else:
                    print("Preserved update.zip because a newer/different upload is waiting in main.")
            else:
                print("No update.zip is present on current main; this run is processing its retained artifact.")

            git(worktree_path, "add", "-A")
            staged = git(worktree_path, "diff", "--cached", "--quiet", check=False)
            if staged.returncode == 0:
                print("No repository changes remain after revalidation; nothing needs to be pushed.")
                return 0
            if staged.returncode != 1:
                raise PublishError("could not inspect the staged updater commit")

            git(
                worktree_path,
                "-c", "user.name=update-bot",
                "-c", "user.email=actions@users.noreply.github.com",
                "commit",
                "-m", "Apply validated update ZIP [skip ci]",
            )
            proposed_commit = git(worktree_path, "rev-parse", "HEAD").stdout.strip()

            push = git(
                worktree_path,
                "push",
                "origin",
                "HEAD:refs/heads/main",
                check=False,
            )
            if push.returncode == 0:
                print(f"PUBLISHED {proposed_commit} to main on attempt {attempt}.")
                return 0

            # A new update.zip push may have advanced main after our fetch.
            # Retry only when the tested code tree is unchanged; all other
            # main changes fail closed and leave the incoming ZIP untouched.
            advanced = fetch_latest_main(source_repo)
            if advanced == latest:
                detail = (push.stderr or push.stdout).strip()
                raise PublishError(f"git push failed and main did not advance: {detail}")
            assert_only_upload_zip_advanced(source_repo, tested_base, advanced)
            if attempt == max_push_attempts:
                raise PublishError(
                    f"main kept advancing during upload handling; exhausted {max_push_attempts} safe retries"
                )
            print(
                f"main advanced during push (attempt {attempt}); "
                "rebuilding the update commit on the new main head"
            )

        raise PublishError("publish retry loop ended unexpectedly")
    finally:
        if created_worktree:
            git(source_repo, "worktree", "remove", "--force", str(worktree_path), check=False)
            git(source_repo, "worktree", "prune", check=False)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--source-repo", required=True)
    parser.add_argument("--zip", required=True)
    parser.add_argument("--manifest", required=True)
    parser.add_argument("--worktree", required=True)
    parser.add_argument("--max-push-attempts", type=int, default=5)
    args = parser.parse_args()
    try:
        return publish_update(
            Path(args.source_repo),
            Path(args.zip),
            Path(args.manifest),
            Path(args.worktree),
            args.max_push_attempts,
        )
    except Exception as error:
        print(f"PUBLISH REJECTED: {type(error).__name__}: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
