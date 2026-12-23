# START HERE — AERUNO Native

**Status updated:** 23 December 2026  
**Repository:** `opkillerbg-dev/Aeruno-Native-beta` · branch `main`  
**Latest green `main` HEAD:** `ee584307db174c9219bc9d9784123c08e43af04f` (PR #2 merged; [Build debug APK #87](https://github.com/opkillerbg-dev/Aeruno-Native-beta/actions/runs/51226404348) passed all 4 jobs)  
**Canonical plan:** `AERUNO_HANDOFF/MASTER_DEVELOPMENT_PLAN_v1.2/MASTER_DEVELOPMENT_PLAN_v1.2_CANONICAL_REVIEW_DRAFT.md`

## Current status

The v1.2 plan is consolidated into one document containing sections 1–16, the 13 December owner decisions, authoritative amendments, current sections 17–23, open approvals and appendices. Original section and integration files remain as supporting history, not competing reading copies.

The complete v1.2 plan was explicitly approved and frozen by the owner on 13 December 2026 (A-01). M0 is authorized. **P1 and later product code remain blocked until all SG-PRE conditions pass.**

## Read first

1. Issue #5 (`STATUS - read this first`) for current team assignments and live status.
2. Issue #4 (`AI reports board`) for rules, report format and recent reviews.
3. The canonical v1.2 plan linked above.
4. `docs/ENGINEERING_DECISION_LOG.md` for owner decisions and the engineering checkpoint.
5. `AGENTS.md` for repository safety and collaboration rules.
6. `AERUNO_HANDOFF/PROTOTYPE_HISTORY.md` only when working on N04/S1 native quality checks.

The old section files 01–09 and `FINAL_INTEGRATION/` folder are retained for provenance and detailed diff review. They are subordinate to the canonical draft and its precedence rules.

## Approval and evidence rules

- `[O]` = explicit owner decision; `[I]` = engineering proposal; `[OPEN]` = unresolved; `[U]` = unverified; `[S]` = check actually run with evidence.
- Silence never approves a decision or default.
- A successful GitHub debug build proves only the checks declared in that workflow. It does not prove phone behaviour, production signing, Health Connect, GPS, migration or backup restore.
- Evidence is timestamped to the actual commit/workflow that produced it. Later documentation commits do not inherit earlier build evidence.

## Product and architecture

AERUNO is a private, single-user Android fitness app. Path A — Kotlin + Jetpack Compose — remains selected. Legacy is frozen/read-only and must not be modified from this repository. Native has not yet completed feature parity, migration, Authority Transfer, cutover acceptance or Legacy retirement.

## Design direction

Old Money Light is the first theme to complete. Build an extensible theme foundation that can support later light and dark themes. Basic appearance and FX controls remain in scope; the full Glass Studio editor is dropped. Forest remains the brand identity; the first palette is not a permanent limit on theme capability.

## Current engineering boundary

A-01 is approved; M0 is authorized. P1 and later product implementation is not authorized until SG-PRE passes. Signing Option A is selected, but the GitHub Environment approval path must pass its tests on a fresh run before any production signing (do not approve stale run `49115171821`). The exact production application ID (`OD-01`) remains open. No credentials, keys, personal data or backups go in the public repository.

## Update workflow

The hardened P0.4 updater is merged on `main` (`ee58430`, PR #2) in `.github/workflows/apply-update.yml`, `tools/update/preflight.py`, `tools/update/apply.py`, and `tools/update/publish.py`. It separates read-only ZIP preflight (Zone 1) from privileged bytes-only apply (Zone 2), protects `.github/`, `tools/update/`, `tools/ci/`, `tools/plan/`, `tools/census/`, `gradlew`, `gradlew.bat`, `gradle/wrapper/`, and `AERUNO_HANDOFF/legacy-reference/`, and queues concurrent pushes.

**Important:** the updater has not yet run live on `main`. Do not upload real update ZIPs until one tiny harmless test ZIP passes live on `main`. Never include credentials, signing material, personal data, backups or Legacy source in an update ZIP.

## M0 / SG-PRE status (as of 23 December 2026)

- **Merged into `main`:** PR #1 (`P0.6` doc supersession + `T-LGX-10` guard), PR #6 (`P0.2` Gradle 8.13 record), PR #3 (`AI_ACCOUNT_WORKFLOW.md`), and PR #2 (`P0.4` updater hardening, `ee58430`).
- **Open draft PRs:** PR #7 (`T-CI-11` manual checksum audit workflow, updated with Account 7's four fixes), PR #8 (`SG-PRE-03` `AT_ALLOWED` flag + `T-IDN-03` test).
- **Done on `main`:** `P0.1`, `P0.2` (notes marked not confirmed), `P0.3`, `P0.6`, `P0.8`, `P0.10`, `P0.11`, and `SG-PRE-02` (Build #87 green on `ee58430`).
- **Still open before P1 can start:**
  - `P0.4`: live test of the merged updater on `main` (tiny test ZIP only) + `T-CI-11` (`gradle/verification-metadata.xml` commit after Kotlin plugin marker POM check and audit).
  - `P0.5`: owner phone install check of the spike APK alongside the debug APK (from Build #87).
  - `P0.7`: owner N04 phone blur check (GO / NO-GO / waiver).
  - `P0.9`: cancel stale run `49115171821` and pass a fresh `environment-approval-test.yml` run.
  - `SG-PRE-03`: merge `AT_ALLOWED` flag + `T-IDN-03` test (draft PR #8).
  - `SG-PRE-04`: conditionally not yet triggered (no importer/database yet; banner mandatory at `P4.7`).
  - `SG-PRE-05`: owner review of the open-decisions list (confirm none was settled by default).

Do not begin P1 before SG-PRE passes.
