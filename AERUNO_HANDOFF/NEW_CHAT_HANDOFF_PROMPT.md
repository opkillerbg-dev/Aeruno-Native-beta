# AERUNO Native — current continuation handoff

This handoff reflects the repository state reviewed on 15 December 2026. Always inspect the actual current `main` HEAD before changing code; the commit below is the last reviewed main baseline before the P0.6 branch was created.

## Project identity and boundaries

- Repository: `opkillerbg-dev/Aeruno-Native-beta`.
- Architecture: Path A — Kotlin + Jetpack Compose, selected by the owner on 23 November 2026.
- Product: private, single-user Android fitness app. Public/commercial distribution, Play Store release and multi-user operation are outside current scope.
- The Legacy Capacitor app is frozen and read-only. Never edit Legacy source, identity, signing, storage schema or backup format from this repository.
- There is no continuous sync or dual-writing. After a separately verified Authority Transfer, Native becomes the sole system of record.
- Current prototype ID: `com.aeruno.nativeprototype`, minSdk 31. This is not the production ID. Exact production ID (OD-01) remains open.
- Inspect the actual repository before every code change. Preserve working functionality, use small tested increments, and record every task's evidence and untested items.

## Authority and current baseline

- Master Development Plan v1.2 was explicitly approved/frozen by the owner on 13 December 2026 (A-01).
- M0 P0.1–P0.11 is the current engineering-baseline milestone. **P1 product implementation remains blocked until SG-PRE passes.**
- Last reviewed main commit before the P0.6 branch: `30ad7db159ef05b13cf45f2e241e582d863ba02e`.
- Latest reviewed green main workflow: Build debug APK run #57 on that commit. All four configured jobs passed. This does not establish phone behaviour, production signing, feature parity, migration, backup restore or performance.
- Canonical plan: `AERUNO_HANDOFF/MASTER_DEVELOPMENT_PLAN_v1.2/MASTER_DEVELOPMENT_PLAN_v1.2_CANONICAL_REVIEW_DRAFT.md`.
- Start page: `START_HERE.md`. Engineering status: `docs/ENGINEERING_DECISION_LOG.md`. Current design status: `AERUNO_HANDOFF/CURRENT_DESIGN_STATE.md`.

## Current M0 checkpoint

| Task | Status |
|---|---|
| P0.1 | Repository baseline recorded |
| P0.2 | Gradle 8.13 toolchain and test stack; CI app/domain test tasks green |
| P0.3 | Pure-Kotlin `:domain` module and boundary test present |
| P0.4 | Two-zone updater implemented; 18 adversarial tests pass; end-to-end workflow run still needed |
| P0.5 | Debug, spike and step-writer APKs build; owner phone checks remain |
| P0.6 | Documentation supersession and T-LGX-10 implemented; all four Build debug APK jobs pass on review branch `31cd483`; merge pending |
| P0.7 | Owner N04 phone GO/NO-GO or dated waiver required |
| P0.8 | Deterministic plan count generator; five tests and CI count check pass |
| P0.9 | Environment secret-isolation check passed; required-reviewer/public-repository job is waiting |
| P0.10 | Deprecated API and job-permission guards pass |
| P0.11 | Static parse-only Legacy census passes |

Do not close SG-PRE from a green build alone. Its requirements are condition-by-condition in §16.2 of the canonical plan. GC-17 is approved and requires P0.7 to be recorded.

## Locked decisions to preserve

- Room is the source of truth for portable data and portable settings. DataStore is only for device-local preferences/state. Portable settings are included in AERUNO-managed export and round trips.
- After Authority Transfer, Native is the only system of record. Legacy remains frozen/read-only; no dual-writing or routine re-import.
- Legacy retirement is a separate final stage after cutover acceptance, archives, field dispositions, restore checks and owner approval.
- Both AERUNO-managed backups and Android Auto Backup are retained. Their privacy, completeness and recovery constraints differ.
- Signing Option A is selected: offline permanent key, two independent encrypted copies and an owner-required GitHub Environment approval gate. No production key is created in M0. Option B is the recorded contingency if A fails its tests.
- Old Money Light first; build role-based theme support for later light and dark themes. Forest is the brand identity. Big Shoulders Display, Instrument Serif and Inter remain the approved font families.
- Keep ordinary appearance/FX controls; the full Glass Studio editor is dropped.
- Same-local-day and within-120-minute Authority Transfer rule is approved; R-A uses a separate rehearsal database.
- Health Connect is preferred for steps; fallback remains open until S2/S2h evidence. Start with foreground reads, show the source and preserve arming continuity. Do not combine Legacy and Native partial daily totals.
- Discarded runs stay recoverable for 30 days. Bridge only short GPS signal gaps and flag bridged distance; never bridge actual run interruptions.
- Weekly Rhythm uses seven equal full-width tap regions; no drag-to-scrub.
- N04 closes only on the owner's phone GO/NO-GO or a dated waiver. S1 is the performance comparison; the former N05 benchmark is superseded.
- Feature ledger: 23 R1 / 7 LATER / 4 DROP. The 70 K/UK/AL migration-field dispositions remain separately open.

## Remaining owner-controlled work

- P0.7: complete the N04 phone check or record a dated waiver; later complete S1.
- P0.9: complete the required-reviewer/public-repository Environment test or record the approved Option B fallback if Option A fails.
- OD-01: choose the exact production application ID before P4.8 and any real-data build.
- OD-03: choose any step fallback only after Health Connect/S2/S2h device evidence.
- OD-12: keep scheduled export off until destination, route policy and encryption settings are recorded.
- G-USE, G-DISP/G-RECOV, G-AT and G-RET remain later owner gates.
- Run S-QUOTA and real-device backup/restore, GPS, steps and performance checks at their specified milestones.

## Next work sequence

1. Review and merge the P0.6 draft PR after confirming the branch checks and file diff.
2. Reconcile P0.4's workflow-level preflight-to-apply evidence; its implementation and adversarial tests pass, but end-to-end workflow execution remains unverified. Do not upload real `update.zip` files until the updater has passed a live test on `main`; one tiny test ZIP for that live test is the only exception (see `START_HERE.md`).
3. Complete the owner-only P0.7 and P0.9 gates.
4. Assemble the SG-PRE report with every condition and evidence link. Do not start P1 until it passes.
5. After SG-PRE, follow the canonical task graph and build small vertical slices; do not treat a design prototype as implemented product functionality.

## Visual/product references

The eight-image Visual Reference Pack is complete and should not be recreated. Approved G01 HTML prototypes are design/interaction specifications only. Frozen Legacy source and the feature inventory remain the functional reference. Preserve Old Money × Liquid Glass and the established AERUNO visual identity.
