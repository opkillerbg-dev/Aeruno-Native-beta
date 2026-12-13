# START HERE — AERUNO Native

**Status updated:** 13 December 2026  
**Repository:** `opkillerbg-dev/Aeruno-Native-beta` · branch `main`  
**Source snapshot reviewed for Stage 1:** `5bc619056b6789d5b54dca19c010c14354017428`  
**Canonical plan:** `AERUNO_HANDOFF/MASTER_DEVELOPMENT_PLAN_v1.2/MASTER_DEVELOPMENT_PLAN_v1.2_CANONICAL_REVIEW_DRAFT.md`

## Current status

The v1.2 plan has been consolidated into one review document containing detailed sections 1–16, the 13 December owner decisions, authoritative amendments, current sections 17–23, open approvals and appendices. Original section and integration files are retained as supporting history, not competing current reading copies.

The plan is **not owner-approved or frozen**. A-01 still requires explicit owner review and approval. Until A-01 and the M0 entry gates are complete, do not begin product implementation.

## Read first

1. The canonical v1.2 review draft linked above.
2. `docs/log/2026-12-13_stage1-documentation-closure.md` for the reconciliation log and remaining checks.
3. `AGENTS.md` for repository safety and collaboration rules.
4. `AERUNO_HANDOFF/PROTOTYPE_HISTORY.md` only when working on the bounded N04/S1 native quality checks.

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

No product implementation is authorised until A-01 is explicitly approved and M0 entry gates pass. Signing Option A is selected, but the GitHub Environment approval path must pass its tests before any production signing. The exact production application ID remains open. No credentials, keys, personal data or backups go in the public repository.

## Update workflow

Upload one `update.zip` to the repository root. `Apply update` extracts included relative paths, commits them and runs its configured build workflow. The current updater skips `.github/` files. Never include credentials, signing material, personal data, backups or Legacy source. `DELETE.txt` support is approved as a future P0.4 requirement; it is not implemented in the current updater until verified.
