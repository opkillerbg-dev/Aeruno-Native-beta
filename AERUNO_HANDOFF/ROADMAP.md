# AERUNO Native — product and engineering roadmap

**Current source of truth:** [Master Development Plan v1.2 canonical review draft](MASTER_DEVELOPMENT_PLAN_v1.2/MASTER_DEVELOPMENT_PLAN_v1.2_CANONICAL_REVIEW_DRAFT.md).  
**Status:** owner review pending; A-01 is OPEN. This page is orientation only and never overrides canonical task/gate tables.

## Product and architecture

AERUNO is a private, single-user Android fitness app. Path A — Kotlin + Jetpack Compose — is selected. The Legacy Capacitor app remains frozen and read-only. After a verified Authority Transfer, Native becomes the sole system of record; there is no continuous sync or dual-writing.

## Current design status

G01 Plan Task 1 (canonical day model and progress metrics) and Task 2 (Weekly Rhythm) are approved at the HTML prototype level. Full Plan Calendar and connected Plan journey review remain pending. Manage Plan V05.2.1 must be revised to match approved Plan logic and metrics before it is submitted for approval. Native Compose implementation follows the technical plan and gates, not the existence of an HTML prototype.

## Delivery stages

| Stage | Outcome | Current status |
|---|---|---|
| 0. Plan approval and M0 | Explicit A-01; baseline, tooling, security and evidence gates | Pending |
| 1. Native foundation and domain | Compose shell, theme roles, navigation, domain models, repositories, tests and accessibility | Pending A-01/M0 |
| 2. Persistence and Plan | Room portable data/settings, DataStore device-local state, schema/export registry, Plan vertical slice | Pending |
| 3. Train and Run | Workout lifecycle, timers, GPS recording, recovery, summaries and sharing | Pending |
| 4. Steps, Today and history | Step source, source labelling, arming continuity, Today, history, analytics and parity | Pending |
| 5. Backup and migration readiness | AERUNO-managed backups, Android Auto Backup, import preview, restore, transfer rehearsal | Pending |
| 6. Authority Transfer and Native-only Beta | One controlled transfer; Legacy frozen; Native-only use and recovery | Pending owner gate |
| 7. Release 1 candidate and cutover | Approved R1 ledger, tests, device evidence and 14 consecutive Native-only days | Pending |
| 8. Legacy retirement | Two verified archives, field dispositions, restore proof and explicit G-RET | Pending; separate final stage |

## Non-negotiable boundaries

- No implementation before A-01 and M0 entry gates pass.
- No change to Legacy app, ID, signing key, storage schema or backup format.
- Use the §17 ledger: 23 Release 1, 7 Later, 4 Drop. Feature disposition does not decide historical data disposition.
- Old Money Light first; build an extensible light/dark theme foundation. Keep basic appearance and FX controls; drop the full Glass Studio editor.
- Keep both AERUNO-managed backups and Android Auto Backup. Android controls cloud transport quota; never silently truncate.
- Signing Option A is selected, but its Environment approval tests remain pending.
- Every feature needs logic, data, tests, CI and owner phone evidence; a screen alone is not completion.
