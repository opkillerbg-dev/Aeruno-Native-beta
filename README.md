# AERUNO Native Android — development workspace

> Start with [`START_HERE.md`](START_HERE.md). It identifies the current task, authoritative handoff documents and project boundaries.

**Architecture:** Path A — native Kotlin + Jetpack Compose, selected by the owner on 23 November 2026.  
**Product objective:** build a complete native alternative to the currently working legacy AERUNO app.  
**Current code status:** native prototype / foundation work, not a feature-complete replacement.

The legacy app remains in its separate repository as the working functional reference and must not be modified from this repository. The native app is being developed separately. Do not claim feature parity, user-data migration or cutover until their own implementation and verification gates pass.

## Current design checkpoint

G01 Plan Task 1 (canonical day model and progress metrics) and Task 2 (Weekly Rhythm, week navigation, canonical state visuals, selection decoupling and progress synchronization) are approved at the HTML prototype level. The latest file is [`design/plan-screen/aeruno_g01_v06_1c_2_2_e_final_qa.html`](design/plan-screen/aeruno_g01_v06_1c_2_2_e_final_qa.html). Task 3 — Full Plan Calendar — is next and has not started.

See [`AERUNO_HANDOFF/CURRENT_DESIGN_STATE.md`](AERUNO_HANDOFF/CURRENT_DESIGN_STATE.md) for current product status and [`design/plan-screen/G01_V06.1C_TASK_1_2_APPROVED_STATUS_2026-11-29.md`](design/plan-screen/G01_V06.1C_TASK_1_2_APPROVED_STATUS_2026-11-29.md) for implementation and QA evidence.

## Visual reference pack

The complete eight-image art-direction reference pack, individual image reviews, consolidated visual direction, canonical navigation specification and Claude handoff are included in [`AERUNO_Visual_Reference_Pack_v1/`](AERUNO_Visual_Reference_Pack_v1/). Read [`AERUNO_HANDOFF/VISUAL_REFERENCE_PACK_GUIDE.md`](AERUNO_HANDOFF/VISUAL_REFERENCE_PACK_GUIDE.md) before using the references. The pack informs visual direction; repository and legacy-source evidence remain authoritative for product behaviour.

## Build the current native prototype

GitHub Actions builds the debug APK through the **Build debug APK** workflow. A green run proves compilation, not that every feature works or that the UI has been tested on a device.

1. Open the repository **Actions** tab.
2. Open the newest **Build debug APK** run and confirm success.
3. Download the `aeruno-native-debug-apk` artifact.
4. Extract and install the APK.
5. A fresh debug signing key may require uninstalling the previous prototype first. The current prototype has no production data.

## Delivering repository updates

The **Apply update** workflow expects one file named `update.zip` uploaded to the repository root. ZIP entries must be paths relative to the repository root, with no enclosing project folder. The workflow extracts and commits those files, removes `update.zip`, and attempts to start the debug APK build. Files under `.github/` are skipped and must be added manually.

## Identity and data boundaries

- Temporary prototype package ID: `com.aeruno.nativeprototype`.
- Final production package ID, signing and distribution: not decided.
- Legacy package ID, signing, `aryaApp2` storage key/schema, backup format and native services: frozen; do not change without explicit owner approval.
- A deliberate, validated export/import strategy is required before migrating legacy data. No production user data or credentials belong in this public repository.
