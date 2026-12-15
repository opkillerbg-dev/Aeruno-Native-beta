#!/usr/bin/env python3
"""Prove Gradle rejects a dependency with no trusted checksum entry.

This test creates a disposable local Maven repository and project. It does not
change the repository's dependency catalog or download any test dependency.
"""

from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
import tempfile
import textwrap
import zipfile
from pathlib import Path


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--gradle",
        default="./gradlew",
        help="Gradle wrapper executable (default: ./gradlew)",
    )
    parser.add_argument(
        "--verification-metadata",
        default="gradle/verification-metadata.xml",
        help="Verification metadata to copy into the disposable project",
    )
    parser.add_argument(
        "--timeout-seconds",
        type=int,
        default=240,
        help="Maximum time allowed for the isolated Gradle check",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    repo_root = Path(__file__).resolve().parents[2]

    gradle = Path(args.gradle)
    if not gradle.is_absolute():
        gradle = (repo_root / gradle).resolve()

    metadata = Path(args.verification_metadata)
    if not metadata.is_absolute():
        metadata = (repo_root / metadata).resolve()

    if not gradle.is_file():
        print(f"ERROR: Gradle wrapper not found: {gradle}", file=sys.stderr)
        return 2
    if not metadata.is_file() or metadata.stat().st_size == 0:
        print(f"ERROR: Verification metadata missing or empty: {metadata}", file=sys.stderr)
        return 2

    group = "org.aeruno.ci"
    artifact = "unlisted-probe"
    version = "1.0"
    component_path = f"{group.replace('.', '/')}/{artifact}/{version}"
    filename = f"{artifact}-{version}"
    expected_missing_text = "checksum is missing from verification metadata"

    with tempfile.TemporaryDirectory(prefix="aeruno-gradle-verification-") as tmp:
        project = Path(tmp)
        metadata_dir = project / "gradle"
        metadata_dir.mkdir(parents=True, exist_ok=True)
        shutil.copy2(metadata, metadata_dir / "verification-metadata.xml")

        # Request Gradle's detailed verification failure in the console.
        (project / "gradle.properties").write_text(
            "org.gradle.dependency.verification.console=verbose\n",
            encoding="utf-8",
        )

        repository = project / "repo" / component_path
        repository.mkdir(parents=True, exist_ok=True)

        (repository / f"{filename}.pom").write_text(
            textwrap.dedent(
                f"""\
                <?xml version="1.0" encoding="UTF-8"?>
                <project xmlns="http://maven.apache.org/POM/4.0.0">
                  <modelVersion>4.0.0</modelVersion>
                  <groupId>{group}</groupId>
                  <artifactId>{artifact}</artifactId>
                  <version>{version}</version>
                </project>
                """
            ),
            encoding="utf-8",
        )

        with zipfile.ZipFile(repository / f"{filename}.jar", "w") as jar:
            jar.writestr("probe.txt", "Disposable AERUNO dependency-verification probe.\n")

        (project / "settings.gradle").write_text(
            "rootProject.name = 'aeruno-dependency-verification-probe'\n",
            encoding="utf-8",
        )
        (project / "build.gradle").write_text(
            textwrap.dedent(
                """\
                repositories {
                    maven { url = uri("$rootDir/repo") }
                }

                configurations {
                    unlistedProbe
                }

                dependencies {
                    unlistedProbe 'org.aeruno.ci:unlisted-probe:1.0'
                }

                tasks.register('resolveUnlistedProbe') {
                    doLast {
                        def resolved = configurations.unlistedProbe.resolve()
                        if (resolved.empty) {
                            throw new GradleException('Probe dependency unexpectedly resolved empty')
                        }
                        println('UNLISTED_PROBE_RESOLVED')
                    }
                }
                """
            ),
            encoding="utf-8",
        )

        command = [
            str(gradle),
            "--no-daemon",
            "--offline",
            "--console=plain",
            "-p",
            str(project),
            "resolveUnlistedProbe",
        ]
        print("Running isolated Gradle checksum-negative test.")
        print("Expected result: dependency verification blocks the unlisted artifact.")

        try:
            result = subprocess.run(
                command,
                cwd=project,
                text=True,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                check=False,
                timeout=args.timeout_seconds,
            )
        except subprocess.TimeoutExpired:
            print("ERROR: Gradle negative test timed out.", file=sys.stderr)
            return 2
        except OSError as exc:
            print(f"ERROR: Could not launch Gradle wrapper: {exc}", file=sys.stderr)
            return 2

        output = result.stdout or ""
        if result.returncode == 0:
            print(output[-12000:])
            print(
                "ERROR: Gradle accepted a dependency without a verification checksum.",
                file=sys.stderr,
            )
            return 1

        detailed_failure = (
            "Dependency verification failed" in output
            and expected_missing_text in output
        )
        summarized_failure = (
            "Dependency verification failed" in output
            and f"{filename}.jar" in output
            and f"{filename}.pom" in output
        )
        if not (detailed_failure or summarized_failure) or "UNLISTED_PROBE_RESOLVED" in output:
            print(output[-16000:])
            print(
                "ERROR: Gradle failed, but not for the expected missing-checksum reason.",
                file=sys.stderr,
            )
            return 1

        print(output[-5000:])
        print("PASS: Gradle rejected the unlisted dependency checksum as expected.")
        return 0


if __name__ == "__main__":
    raise SystemExit(main())
