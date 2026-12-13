# Section 20 — reconciled milestones, order and gates

**Planning status:** the order below is the reconciled working sequence. It is not a release date estimate and it does not authorise code before A-01.

## 20.1 Milestone sequence

| Milestone | Work | Entry | Exit | Owner action / note |
|---|---|---|---|---|
| M0 — Baseline and safety | P0.1–P0.11; include count-generation work in P0.8; include `DELETE.txt` guard work in P0.4; owner N04 gate P0.7. | A-01 approved; approved GC corrections recorded; repository baseline captured. | SG-PRE | Record N04 phone result or dated waiver; run required update/security and signing-Environment checks. No product feature work before this gate. |
| M1 — Domain, theme foundation and shell | P1.1–P1.13, P2a.1–P2a.7, P2b.1–P2b.6. | P0.3; P0.11 before P1.8/P1.9. | E12 fixtures and approved P2b interaction. | S1 performance comparison; G01 Task 1/2 reference retained; revise Manage Plan before approval. Old Money Light first, theme architecture extensible. |
| M2 — Persistence and provenance | P3.1–P3.12. | M1 dependencies; S4, S3-core, S2h-core. | Schema/data review (SDR), export registry and P3 tests. | Provide RF1; final field mapping remains open until preview. |
| M3 — Plan slice | P4.1–P4.9. | P2b, P3.1–P3.4, S5. | Production-ID build. | G-ID exact value and G-KEY Option A route/tests must be ready before P4.8. No real data while production identity/signing is unverified. |
| M4 — Train | P5.1–P5.8. | P4.3–P4.4. | P5 acceptance. | Complete phone session checks. |
| M5 — Run | P6.1–P6.10. | P3.3, P2a and S3. | T1–T4 evidence and run acceptance. | S3 protocol; apply D20/D21; P6.8 share card/PNG task and privacy note. |
| M6 — Steps and Today | P7.1–P7.10. | P0.5, P1.12, P3.3. | Unit-level step contracts; transfer-only D17–D19 rehearsal evidence moved to P10a.11. | S2/S2h series; OD-03/04/05; no premature fallback choice. |
| M7 — History, settings and backup engines | P8.1–P8.5, P9.1–P9.12. | P5.3, P6.2, P7.4. | Oracle parity; backup validity/refusal tests. | OD-12 remains off/deferred unless policy is recorded. Layer A is full recovery route; Layer B is supplementary. |
| M8 — Beta readiness | P10a.1–P10a.7. | M3–M7. | SG-BETA. | Rehearsal on production identity/signed build, separate rehearsal store. |
| M9 — Pre-transfer | P10a.8–P10a.12. | SG-BETA. | SG-AT. | G-USE, G-DISP/G-RECOV, G-PRIV, OD-06, OD-09, OD-12 or recorded deferral; two encrypted key copies. G-AT recorded last. |
| M10 — Authority Transfer | PAT.0–PAT.5. | PAT.0 runs before SG-AT closes; PAT.1–PAT.5 only after SG-AT and G-AT. | `AT_COMPLETE`. | Owner performs the actual transfer. Before commit, abort safely; after commit, resume post-commit tasks/fix forward. |
| M11 — Native-only Beta | P10b.1–P10b.4. | PAT. | SG-NB. | Native-only observation; Legacy remains frozen. Feature-dependent future work is marked “awaiting feature”. |
| M12 — Release 1 candidate | P11.1–P11.10 and P12.1–P12.7. | SG-NB. | SG-R1C. | Follow §17 R1 scope; all P11 optional-feature choices must be recorded; OD-10 evidence status shown honestly. |
| M13 — Cutover acceptance | P12.8 and observation. | SG-R1C. | SG-CUT. | At least 14 consecutive days of Native-only observation, backup/restore/parity evidence and explicit owner acceptance. |
| M14 — Legacy retirement | P12.9 and retirement procedure. | SG-CUT. | SG-RET. | Two verified Legacy archives, absent-field dispositions, restore verification, and explicit G-RET. Retire the installed Legacy app only; retain the source reference. |

## 20.2 Gate ordering corrections

1. P10a.5 (wizard with dry-run) → PAT.0 read-only preflight against a non-final export and candidate date → preflight report in hand → SG-AT conditions → G-AT recorded last → PAT.1 onward.
2. P7.9 closes on unit tests and `T-STP-U21..U23`; transfer-specific D17–D19 evidence is collected in P10a.11 (SG-AT-07), not required to close the earlier step implementation phase.
3. P7.10 device log records D01–D14; D17–D19 are explicitly deferred to the production-build rehearsal.
4. P9.12 must refuse scheduled export until OD-12 policy is recorded. That refusal path can be tested/closed while scheduling remains disabled. Enabling or encryption is not silently inferred.
5. P1.9 includes P1.7 and runs T-MIG-03 before P3.11 locks import identity.
6. P12.7 depends on P11 decisions. A feature that cannot be delivered because a dependency is not yet available is recorded “awaiting feature”, not “not needed”.
7. SG-R1C scope is the R1 set in §17, with SG-R1C-04 controlling completion. The high-level list in the old gate table is only a summary.
8. SG-PRE-01 explicitly includes P0.7 N04 phone result or the owner’s recorded waiver.

## 20.3 Immediate order after A-01

1. Capture current repository commit and file-change baseline in P0.1.
2. Complete P0.2–P0.4, P0.11 and required security preflight. Add/delete support remains a code/workflow task, not already implemented.
3. Record N04 GO/NO-GO or owner waiver (P0.7). Do not infer it from CI.
4. Complete count generation (P0.8) and the GitHub Environment approval-path checks (P0.9). If Option A tests fail, stop and report; Option B is a contingency, not an automatic fallback without recording the result.
5. Complete P0.5 spikes needed to start owner device checks. Only then proceed to M1.

## 20.4 Owner long poles and dependencies

- Start the S2/S2h and S3 device series early enough to inform OD-03 and GPS/step implementation.
- Prepare the redacted migration fixture RF1 before identity freeze; resolve 70 K/UK/AL dispositions from the actual preview.
- Select the exact production ID before P4.8.
- Keep scheduled exports off until OD-12 is recorded.
- Do not perform Authority Transfer until all gates are green and the owner explicitly records G-AT.
