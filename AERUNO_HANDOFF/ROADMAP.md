# AERUNO Native — product and engineering roadmap

**Current source of truth:** [Master Development Plan v1.2 canonical review draft](MASTER_DEVELOPMENT_PLAN_v1.2/MASTER_DEVELOPMENT_PLAN_v1.2_CANONICAL_REVIEW_DRAFT.md).  
**Approval:** A-01 approved/frozen on 13 December 2026.  
**Current milestone:** M0 engineering baseline. P1 remains blocked until SG-PRE passes.

This page is orientation only. The canonical plan's task dependencies, accepted corrections, owner decisions and gate conditions control.

## Product and architecture

AERUNO is a private, single-user Android fitness app. Path A — Kotlin + Jetpack Compose — is selected. The Legacy Capacitor app remains frozen and read-only. After a verified Authority Transfer, Native becomes the sole system of record; there is no continuous sync or dual-writing.

## Current design status

G01 Plan Task 1 (canonical day model and progress metrics) and Task 2 (Weekly Rhythm) are approved at the HTML prototype level. Task 3 (Full Plan Calendar) has not started. Manage Plan V05.2.1 must be revised to match approved Plan logic and metrics before it is submitted for approval. Native Compose implementation follows the technical plan and gates, not the existence of an HTML prototype.

## M0 — baseline and safety

| Task | Status |
|---|---|
| P0.1 — repository baseline | Recorded |
| P0.2 — toolchain/test stack | CI green on Gradle 8.13; Kotlin app/domain test tasks pass |
| P0.3 — domain module | Present; pure-Kotlin boundary test passes |
| P0.4 — update pipeline | Two-zone preflight/apply implementation present; 18 adversarial tests pass; full workflow-level apply path still unverified |
| P0.5 — diagnostics | Debug, spike and step-writer APKs build and pass isolation checks; owner phone verification pending |
| P0.6 — documentation | Complete on review branch `31cd483`; T-LGX-10 and full CI pass; merge/review pending |
| P0.7 — N04 phone check | Owner GO/NO-GO or dated waiver required |
| P0.8 — plan count generator | Implemented; five tests and CI count check pass |
| P0.9 — signing Environment | Secret unavailable outside Environment test passed; required-reviewer/public-repository job waiting |
| P0.10 — security guards | Deprecated API and job-permission checks pass |
| P0.11 — Legacy census | Static parse-only census passes |

**M0 exit:** SG-PRE. No P1 product implementation before every SG-PRE condition is satisfied and recorded.

## Delivery after SG-PRE

| Milestone | Outcome |
|---|---|
| M1 — Domain + shell | Pure Kotlin domain contracts, navigation shell and approved Compose foundation |
| M2 — Persistence | Room data model, portable settings, migrations and export registry |
| M3 — Plan | Plan models, calendar, Weekly Rhythm integration and Manage/Day Actions |
| M4 — Train | Exercise library, workout lifecycle, progression and timers |
| M5 — Run | GPS tracking, recovery, summaries, routes and GPX |
| M6 — Steps + Today | Health Connect-first steps, source labelling, continuity and Today |
| M7 — History + engines | Progress, history, derived engines and settings round-trip |
| M8–M10 — Beta and Authority Transfer | Production identity, migration preview, backups, rehearsal and one owner-authorized transfer |
| M11–M14 — Native-only, Release 1, cutover and retirement | Native-only observation, R1 acceptance, at least 14 consecutive days before cutover, then separate Legacy retirement approval |

## Non-negotiable boundaries

- Do not modify the Legacy source, identity, signing, storage schema or backup format.
- Use the §17 ledger: 23 Release 1, 7 Later, 4 Drop. Feature disposition does not decide historical data disposition.
- Room is authoritative for portable data and settings; DataStore is device-local only.
- Keep both AERUNO-managed backups and Android Auto Backup. Android controls cloud transport quota; never silently truncate.
- Signing Option A is selected, but its Environment approval tests and key-custody procedure remain incomplete.
- Every feature needs logic, data, tests, CI and owner phone evidence; a screen alone is not completion.
