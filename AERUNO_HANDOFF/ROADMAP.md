# AERUNO roadmap — native Android app

> **Master technical phase sequence:** see `AERUNO_HANDOFF/MASTER_DEVELOPMENT_PLAN_v1.2/`. As of 10 Dec 2026, sections 1–16 are an integrated working draft; Part 3 (sections 17–23), final review and owner approval are pending. The v1.2 plan is the detailed source for engineering dependencies, phases and gates once approved. This document remains the high-level design/product roadmap and background; do not use its earlier phase ordering to override the v1.2 technical sequence.

**Architecture:** Path A — Kotlin + Jetpack Compose, selected by the owner on 23 November 2026.  
**Product objective:** deliver a complete native alternative to the currently working legacy AERUNO app.  
**Current design phase:** G01 Plan — Weekly Rhythm approved; Full Plan Calendar next.

This roadmap supersedes pre-23-November planning that treated native Compose and rebuilt WebView as undecided. It does not claim that the native app or any migrated feature is complete.

| # | Phase | Status | Exit condition |
|---|---|---|---|
| 0 | Select architecture | **Complete** | Owner decision for Path A is recorded |
| 1 | Finish G01 Plan design package | **In progress** | Task 1 canonical model/metrics and Task 2 Weekly Rhythm approved; Task 3 Full Plan Calendar designed; whole Plan journey reviewed |
| 2 | Design remaining app journeys | Pending | Today, Train/workout, Run, Progress/history, Me/profile/settings and support flows have approved designs and verified behaviour specs |
| 3 | Close native visual-quality proof gates | Pending | N04 progressive blur review and N05 benchmark/device evidence are completed or explicitly resolved; CI remains green |
| 4 | Establish native app foundation | Pending | Compose app shell, canonical navigation, theme/tokens, state patterns, accessibility, system insets and CI verified |
| 5 | Establish domain, data and migration foundations | Pending | Kotlin models/use cases, repository boundaries, persistence/schema versioning, tests and legacy import/export strategy approved |
| 6 | Implement the app in vertical slices | Pending | Each slice includes Compose UI, Kotlin behaviour, persistence/native integrations, automated tests, CI and owner phone verification |
| 7 | Migrate legacy data safely | Pending | Explicit importer and backup/restore round trips verified with representative data and failure cases |
| 8 | Full device validation | Pending | Lifecycle, permissions, GPS, steps, timers, notifications, widgets, accessibility, performance and battery checked for included features |
| 9 | Release preparation | Pending | Owner decisions recorded for package ID, signing, distribution, privacy and cutover |

## Current G01 sequence

1. Task 1 — canonical day model and progress metrics: **complete / approved**.
2. Task 2 — Weekly Rhythm: **complete / approved**. It includes programme-week navigation, a fixed seven-column rhythm, partial-week placeholders, canonical state visuals, edited/swapped markers, day-selection decoupling and progress synchronization.
3. Task 3 — Full Plan Calendar: **next / not started**. Use real calendar months/dates, Sunday–Saturday columns, real leading/trailing blanks and canonical date/day mapping.
4. End-to-end Plan review: **pending**. Verify main Plan, Weekly Rhythm, calendar, Session Card, Manage Plan and Day Actions as one connected experience.
5. Native Compose Plan implementation: follow the Path A implementation plan only after the design package is approved and technical gates are ready.

Detailed current checkpoint: `CURRENT_DESIGN_STATE.md`. Task 1/2 implementation and QA evidence: `../design/plan-screen/G01_V06.1C_TASK_1_2_APPROVED_STATUS_2026-11-29.md`.

## Path A rules

- The legacy application remains separate, working and read-only from this repository during native development.
- HTML prototypes are design/interaction specifications, not production WebView screens and not auto-converted Kotlin.
- Recreate approved screens in Compose and implement their state/domain logic, persistence, Android integrations and tests.
- Port pure JavaScript business engines to Kotlin with equivalent tests. Rework DOM/global-dependent controllers rather than copying them wholesale.
- Reuse/adapt Java Android services only after reviewing Capacitor coupling, manifests, permissions, lifecycle and target SDK compatibility.
- Existing user data requires a deliberate, validated export/import strategy. Do not change legacy identity or data formats without explicit approval.
- `com.aeruno.nativeprototype` remains a temporary prototype ID; release identity/signing are open.
- N04/N05 measure native prototype quality within Path A. They do not reopen the architecture decision by default.

Principles: inspect before changing; preserve working systems; use small reviewable tasks; report evidence honestly; do not mark a feature migrated based on a visual prototype alone.
