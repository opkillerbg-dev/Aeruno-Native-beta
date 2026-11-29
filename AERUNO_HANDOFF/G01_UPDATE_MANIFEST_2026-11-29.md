# Repository update manifest — 29 November 2026

**Target:** `opkillerbg-dev/Aeruno-Native-beta`, branch `main`.  
**Base commit:** `701ae952fe4e2255eb75ebc9ef266e80cf7a1747` (23 November 2026).  
**Delivery:** `update.zip`, exact repo-relative paths, no enclosing top-level folder.

## Added

- `AERUNO_HANDOFF/CONTINUATION_UPDATE_2026-11-29.md`
- `AERUNO_HANDOFF/G01_UPDATE_MANIFEST_2026-11-29.md`
- `design/plan-screen/G01_V06.1C_TASK_1_2_APPROVED_STATUS_2026-11-29.md`
- `design/plan-screen/aeruno_g01_v06_1c_2_2_e_final_qa.html`

## Updated

- `START_HERE.md`
- `README.md`
- `AERUNO_HANDOFF/CURRENT_DESIGN_STATE.md`
- `AERUNO_HANDOFF/ROADMAP.md`
- `AERUNO_HANDOFF/PROJECT_OVERVIEW.md`
- `design/plan-screen/README.md`

## Intentionally untouched

- Kotlin/Compose app source, Gradle files, dependencies and Android manifest.
- `.github/workflows/` (the Apply update workflow skips workflow files).
- The legacy reference source, its app identity, storage schema, signing, backup format and services.
- The separate Visual Reference Pack ZIP and other historical design artifacts.
- Production app identity, signing, data migration/import and release configuration.

## Application instructions

Upload `update.zip` to the root of the repository. The existing Apply update workflow extracts entries at their repo-relative paths, commits them and attempts to start a debug APK build. This update contains no `.github/` workflow files and no secrets, keys, personal data or backups.
