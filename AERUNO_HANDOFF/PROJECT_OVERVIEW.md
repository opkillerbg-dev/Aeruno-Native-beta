# AERUNO project overview — status amendment 15 December 2026

> The canonical v1.2 Master Development Plan was explicitly approved and frozen by the owner on 13 December 2026 (A-01). M0 engineering-baseline work is in progress. P1 product implementation remains blocked until SG-PRE passes. Older product/design notes remain useful context but do not override the current plan, owner decisions or dated engineering evidence.

## Product goal

AERUNO is a personal Android fitness app covering workout plans, strength sessions, run/walk training, GPS tracking, all-day steps, progress/history, plan management, reminders and supporting utilities. The existing legacy app is currently working and remains the functional reference during development of the new native app.

**The owner selected Path A on 23 November 2026: a new native Android app using Kotlin + Jetpack Compose.** AERUNO Native is intended to become a complete alternative to the current legacy app. The two codebases remain separate during development; the legacy app is not modified from this repository. Native feature parity, import/migration and production cutover have not happened and remain separate delivery gates.

## Legacy app and native workspace

| | Legacy AERUNO app | AERUNO Native workspace |
|---|---|---|
| Repository | Separate legacy repo; read-only frozen copy under `AERUNO_HANDOFF/legacy-reference/` | `opkillerbg-dev/Aeruno-Native-beta` |
| Technology | Capacitor 6 WebView, JavaScript and Java Android services | Kotlin + Jetpack Compose; native prototype and experiments |
| Role | Working functional reference and fallback during migration | New app being developed as the native alternative |
| Status | Working app according to owner/project records; do not alter from this repo | Prototype only; not feature-complete or release-ready |
| Identity | Legacy app ID/signing/storage are frozen | `com.aeruno.nativeprototype` is temporary; production identity remains open |

The native prototype does not currently contain the legacy app's full product logic, data persistence, GPS/steps services or feature parity. Its existing Compose/theme/font/glass code is an engineering starting point, not evidence that those product features are implemented.

## Design and functionality sources

- Primary art direction: `AERUNO_Visual_Reference_Pack_v1/` (included in this repository), with interpretation guidance in `AERUNO_HANDOFF/VISUAL_REFERENCE_PACK_GUIDE.md`. Start with the pack's `README.md` and `03_design_rules/CLAUDE_VISUAL_HANDOFF.md`.
- Visual identity: Old Money × Liquid Glass, with solid information surfaces and selective glass.
- Functional reference: actual source in `AERUNO_HANDOFF/legacy-reference/`, plus `AERUNO_HANDOFF/FEATURE_INVENTORY.md` and `AERUNO_HANDOFF/ARCHITECTURE.md`.
- Current G01 Plan checkpoint: `AERUNO_HANDOFF/CURRENT_DESIGN_STATE.md`.
- Path A implementation sequence: `AERUNO_HANDOFF/IMPLEMENTATION_PATH_A_PLAN_2026-11-23.md` and `AERUNO_HANDOFF/ROADMAP.md`.

## Current G01 Plan status

Task 1 (canonical day model and progress metrics) and Task 2 (Weekly Rhythm) have passed prototype review and final QA. Task 3 (Full Plan Calendar) has not started. The latest HTML is a design/interaction reference only; the native Compose Plan implementation is not yet started. See `design/plan-screen/G01_V06.1C_TASK_1_2_APPROVED_STATUS_2026-11-29.md` for the exact scope and evidence.

## Historical context

The project evolved from Arya Fit to AERUNO. The legacy app reached roughly 150 iterations. The earlier V2 visual experiment and Smooth/Lite performance history are historical context, not the new product target. The cause of the V2 lag was not proven; do not treat it as evidence about the new Compose app or as a reason to revive V2.

## Open decisions

- Production app ID, release signing and distribution.
- Exact legacy export/import experience and data migration test plan.
- Exact production application ID (OD-01), step fallback after Health Connect evidence (OD-03), scheduled-export policy (OD-12), feature-use review (G-USE), 70 migration-field dispositions/recovery (G-DISP/G-RECOV), Authority Transfer (G-AT) and eventual Legacy retirement (G-RET).
- The actual Room/DataStore responsibility split is decided (D23); its schema, repositories and migrations still need implementation.
- N04 phone result/waiver, S1 performance comparison, Environment approval-path tests, real-device backup/restore, GPS and steps evidence remain outstanding.

The Path A architecture choice itself is not open unless the owner explicitly revises it.
