# START HERE — AERUNO Native project

**Status updated: 10 December 2026**  
**Repository:** `opkillerbg-dev/Aeruno-Native-beta` · branch `main`  
**Verified baseline:** `f96535a1d9c10e1f6a95aa979db76d7d0804e8bf` (live `main` compared on 10 Dec 2026; identical, zero commits ahead/behind).  
**Current master-plan draft:** `AERUNO_HANDOFF/MASTER_DEVELOPMENT_PLAN_v1.2/`.

## Read this first

The v1.2 working plan now has integrated sections **1–16**. Part 3 (sections 17–23), final assembly, independent full-plan review and owner approval are still pending. The plan is **not frozen** and is not yet the approved implementation baseline.

1. `AERUNO_HANDOFF/MASTER_DEVELOPMENT_PLAN_v1.2/README.md` — plan status and reading order.
2. `AERUNO_HANDOFF/MASTER_DEVELOPMENT_PLAN_v1.2/MASTER_DEVELOPMENT_PLAN_v1.2_DRAFT_SECTIONS_1-16.md` — combined reading copy.
3. `AERUNO_HANDOFF/MASTER_DEVELOPMENT_PLAN_v1.2/01_SECTIONS_1-4_INTEGRATED.md` — executive summary, decisions and architecture.
4. `AERUNO_HANDOFF/MASTER_DEVELOPMENT_PLAN_v1.2/02_SECTIONS_5-9_INTEGRATED.md` — settings, storage/provenance, Authority Transfer, migration and backup.
5. `AERUNO_HANDOFF/MASTER_DEVELOPMENT_PLAN_v1.2/03_SECTIONS_10-16_CLEAN.md` — identity, security/update process, GPS/steps, QA, dependencies, phases and gates.
6. `AERUNO_HANDOFF/MASTER_DEVELOPMENT_PLAN_v1.2/SUPPORT/` — audit, change history, owner decisions and unverified evidence.

**Do not treat the plan's proposals as owner-approved decisions.** `[O]` means owner approved, `[I]` means engineering proposal, `[OPEN]` requires the owner, and `[U]` means unverified. A test listed in the plan is not a passed test.

## Product and architecture

AERUNO is a personal Android fitness app. The existing Legacy app is the working functional reference. The owner selected **Path A — Kotlin + Jetpack Compose** on 23 November 2026. Native is a separate app and is still a prototype; feature parity, migration, Authority Transfer and production cutover have not happened.

The master plan's four delivery stages are Native Beta with Authority Transfer, Release 1 candidate, cutover acceptance and Legacy retirement. Legacy stays available until its retirement gate is explicitly approved. The frozen Legacy source under `AERUNO_HANDOFF/legacy-reference/` is read-only; never edit it from this repository.

## Current design checkpoint

G01 Plan Task 1 (canonical day model and progress metrics) and Task 2 (Weekly Rhythm) are approved at the HTML prototype/design level. Task 3 — Full Plan Calendar — has not started. The latest approved reference remains `design/plan-screen/aeruno_g01_v06_1c_2_2_e_final_qa.html`. These files are design/interaction specifications, not native Compose implementation.

See `AERUNO_HANDOFF/CURRENT_DESIGN_STATE.md`, `AERUNO_HANDOFF/VISUAL_REFERENCE_PACK_GUIDE.md` and `design/plan-screen/G01_V06.1C_TASK_1_2_APPROVED_STATUS_2026-11-29.md` for the existing checkpoint and evidence.

## Working rules

- Inspect source before making changes. Preserve existing functionality and established requirements.
- The owner makes architecture, identity, signing, design and release decisions. Do not silently resolve conflicts.
- Keep changes small and reviewable. Record changes and evidence in `docs/log/` when implementing code.
- Do not claim a screen is implemented because an HTML prototype exists.
- Do not claim smoothness or device compatibility without actual owner-phone evidence.
- No secrets, keystores, passwords, tokens, personal data or personal backups in this public repository.
- Keep `.github/` workflow files out of normal `update.zip` packages; the current workflow skips them.
- The older `AERUNO_HANDOFF/ROADMAP.md` and `IMPLEMENTATION_PATH_A_PLAN_2026-11-23.md` remain useful for G01 design process and background. For the v1.2 technical phase sequence, use the v1.2 plan folder. P0.6 explicitly schedules reconciliation of stale prototype-era instructions before implementation.

## Current repository implementation status

The repository still contains the native prototype and its Compose/design-quality experiments. This update only adds planning and handoff documents; it does not add product features, change Gradle, alter the manifest, change CI or build an APK. The first engineering phase is P0 in v1.2, subject to completion and owner approval of the full plan.

## Build and update workflow

The **Build debug APK** workflow builds the current debug prototype. A green build proves compilation and configured checks, not feature completeness or device smoothness.

The **Apply update** workflow expects one file named `update.zip` uploaded to the repository root. Entries must be exact repository-relative paths with no enclosing folder. `.github/` files are skipped and must be added by hand. The workflow commits the extracted content and attempts to start the debug build. Review the contents of any update ZIP before uploading it.
