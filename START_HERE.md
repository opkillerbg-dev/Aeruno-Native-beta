# START HERE — AERUNO Native

**Status updated:** 13 December 2026  
**Repository:** `opkillerbg-dev/Aeruno-Native-beta` · branch `main`  
**Latest verified documentation baseline:** `d53db87d0c6c9617334b47b1f1f7531869ceab06`  
**Master plan:** `AERUNO_HANDOFF/MASTER_DEVELOPMENT_PLAN_v1.2/`

## Current status

The v1.2 plan has working drafts for sections 1–23. Individual owner decisions were recorded on 13 December 2026 and the decision update was successfully applied to `main`. The current controlling integration record is:

`AERUNO_HANDOFF/MASTER_DEVELOPMENT_PLAN_v1.2/OWNER_APPROVED_INTEGRATION_2026-12-13.md`

The complete v1.2 plan is **still a draft and is not frozen**. A-01 (whole-plan approval) remains open. Some older section text and historical checklists still show pre-decision statuses; read the 13 December integration record as the controlling status until those sections are reconciled.

## Read in this order

1. `AERUNO_HANDOFF/MASTER_DEVELOPMENT_PLAN_v1.2/README.md` — plan status and reading order.
2. `AERUNO_HANDOFF/MASTER_DEVELOPMENT_PLAN_v1.2/OWNER_APPROVED_INTEGRATION_2026-12-13.md` — current owner approvals, overrides and open decisions.
3. `docs/log/2026-12-13_owner-decisions-plan-v1.2.md` — dated decision evidence.
4. `AERUNO_HANDOFF/MASTER_DEVELOPMENT_PLAN_v1.2/MASTER_DEVELOPMENT_PLAN_v1.2_DRAFT_SECTIONS_1-16.md` — combined working copy of sections 1–16.
5. The individual section files for authoritative detail, plus `08_SECTIONS_22-23.md` for governance, traceability and proposed corrections.
6. `AERUNO_HANDOFF/MASTER_DEVELOPMENT_PLAN_v1.2/SUPPORT/` — audit reports, patch list, evidence gaps and historical source material.

## Approval and evidence rules

- `[O]` = explicit owner decision; `[I]` = engineering proposal; `[OPEN]` = unresolved owner decision; `[U]` = unverified; `[S]` = actually tested with its evidence recorded.
- Silence never approves a proposal or default.
- A successful CI build proves that the workflow built the APK and passed its listed checks; it does not prove the app works on the owner's phone.
- Do not call a proposed test passed. Keep unknowns open until the stated evidence exists.

## Product and architecture

AERUNO is a private, single-user Android fitness app. The owner selected **Path A — Kotlin + Jetpack Compose** on 23 November 2026. Native remains a prototype; feature parity, migration, Authority Transfer and production cutover have not happened. The Legacy app and `AERUNO_HANDOFF/legacy-reference/` are read-only and must not be modified from this repository.

The delivery stages remain Native Beta with Authority Transfer, Release 1 candidate, cutover acceptance and Legacy retirement. Retirement is a separate final stage and cannot happen before the approved cutover conditions are met.

## Design direction

Finish **Old Money Light** first. The theme architecture must support additional light and dark themes later. Keep basic appearance and FX controls; the separate full Glass Studio editor is dropped. Do not treat the original single-palette specification as a permanent restriction on future themes.

## Current engineering boundary

No application code, Gradle configuration, manifest, GitHub workflow or Legacy file changes are authorised by the 13 December documentation decisions. The complete plan must first be reconciled, independently reviewed and explicitly approved (A-01), then the M0 entry gates must pass.

## Repository workflow

The owner places one `update.zip` at the repository root. The `Apply update` workflow unpacks the files, commits them and starts `Build debug APK`. Keep ZIP paths relative to the repository, never include `.github/` workflow files, credentials, signing material, personal data or backups. Check the Actions result and changed paths after every update.

For the latest verified status, inspect the `main` branch and GitHub Actions directly; dates and commit hashes in older notes are historical snapshots.
