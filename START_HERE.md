# START HERE — AERUNO Native

**Status updated:** 13 December 2026  
**Repository:** `opkillerbg-dev/Aeruno-Native-beta` · branch `main`  
**Latest inspected baseline for final plan reconciliation:** `741fd67c194ccf8d08e1c3ef349fb987b52c9cfd`  
**Master plan:** `AERUNO_HANDOFF/MASTER_DEVELOPMENT_PLAN_v1.2/`

## Current status

The v1.2 plan has been reconciled against the owner decisions recorded on 13 December 2026. Read the current integration pack at:

`AERUNO_HANDOFF/MASTER_DEVELOPMENT_PLAN_v1.2/FINAL_INTEGRATION/`

The decision register, feature ledger, backup rules, signing route, transfer contract, milestones and correction statuses now have current owner-approved wording. The plan remains a **draft and is not frozen**: A-01 still requires the owner's explicit approval after review. The exact production ID and several evidence-dependent/later-stage decisions remain open.

## Read in this order

1. `AERUNO_HANDOFF/MASTER_DEVELOPMENT_PLAN_v1.2/OWNER_APPROVED_INTEGRATION_2026-12-13.md`
2. `AERUNO_HANDOFF/MASTER_DEVELOPMENT_PLAN_v1.2/FINAL_INTEGRATION/README.md`
3. `FINAL_INTEGRATION/01_SECTIONS_1-16_AMENDMENTS.md`
4. `FINAL_INTEGRATION/17_FEATURE_LEDGER.md`
5. `FINAL_INTEGRATION/19_OWNER_DECISION_REGISTER.md`
6. `FINAL_INTEGRATION/20_MILESTONES_AND_GATES.md`
7. `FINAL_INTEGRATION/21_EVIDENCE_STATUS.md`
8. Original detailed section files 01–09 for full requirements and contracts, applying the new amendment layer wherever wording conflicts.

## Approval and evidence rules

- `[O]` = explicit owner decision; `[I]` = engineering proposal; `[OPEN]` = unresolved; `[U]` = unverified; `[S]` = actually tested with evidence recorded.
- Silence never approves a decision or default.
- A successful GitHub debug build proves only the checks declared in that workflow. It does not prove phone behaviour, production signing, Health Connect, GPS, migration or backup restore.
- Historical approvals lists from 12 December are not current. Use the 13 December decision register and `FINAL_INTEGRATION/REMAINING_OWNER_APPROVALS.md`.

## Product and architecture

AERUNO is a private, single-user Android fitness app. Path A — Kotlin + Jetpack Compose — remains selected. Legacy is frozen/read-only and is not to be modified from this repository. Native has not yet completed feature parity, migration, Authority Transfer, cutover acceptance or Legacy retirement.

## Design direction

Finish Old Money Light first. Keep an extensible theme foundation for additional light and dark themes later. Basic appearance and FX controls remain in scope; the full Glass Studio editor is dropped. Do not interpret the original single-palette wording as a permanent limit on future themes.

## Current engineering boundary

No app code, Gradle, manifest, GitHub workflow, signing key or Legacy file change is authorised by this documentation package. The owner must approve the complete plan (A-01) and M0 entry gates must pass before implementation starts. The selected signing route is Option A, but its Environment approval tests remain pending. The exact production app ID remains open.

## Update workflow

Upload one `update.zip` to the repository root. `Apply update` extracts the included relative paths, commits them and starts `Build debug APK`. The current workflow skips `.github/` files. Never include credentials, signing material, personal data or backups. After every upload, inspect changed paths and both workflow results. `DELETE.txt` support is an approved requirement but is not yet implemented in the current workflow; its safe handling belongs to P0.4.
