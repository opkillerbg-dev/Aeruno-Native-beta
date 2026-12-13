# AERUNO Native — Master Development Plan v1.2 — PART 3, appendices
## Appendix A. Shared conventions
**Evidence tags.** [V] read in the repository · [S] executed and logged · [D] documented or reported elsewhere, not re-checked · [O] explicit owner decision · [OR] owner requirement of 4 Dec · [I] recommendation or inference · [U] unknown or untested, with a method in §21. [OPEN] = awaiting the owner.
**Finding status (consistency report).** RESOLVED = settled by evidence or by a mechanical reading in Part 3 that touches no owner-controlled decision (patch still listed); PROPOSED = exact correction written, waits for the owner's answer; OPEN = needs evidence or an owner decision first.
**Words.** *Proposed* = written, never run. *Gate* = SG-*. *Native / Legacy* = AERUNO Native / Arya Fit. *AT, PAT* = Authority Transfer and its owner-run event. *C* = cutoff local date.

| Prefix | Meaning | Home |
|---|---|---|
| SET, DAT, PRV, REP | settings, data, provenance, repair | §5, §6 |
| ATR, ATC | authority rules, preconditions | §7 |
| K, UK, AL, M | Legacy keys, absent items, collections | §5, §8 |
| MIG, BAK | migration, backup | §8, §9 |
| IDN, CI | identity, pipeline | §10, §11 |
| GPS, STP | running, steps | §12.1, §12.2 |
| ATX, BKX, LGX | audit-corrected contracts | §12.3–12.5 |
| QA | quality | §13 |
| P, PAT, SG | tasks, transfer, gates | §15, §16 |
| L1–L34, LED | ledger | §17 |
| R-, R1–R25 | risks | §18 |
| D, OD, G-, EP, GC | decisions, proposals, corrections | §19, §23.4 |
| U-, EV- | unverified, evidence | §21 |
| GOV, RR, CF | governance, readiness, findings | §23, report |
| GC, PL | proposed correction (GC-01–GC-17), integration patch item (PL-01–PL-34) | §23.4, `SUPPORT/PART3_INTEGRATION_PATCH_LIST.md` |
| B-nn, A-nn | approval items | `SUPPORT/PART3_APPROVALS_REQUIRED.md` |

Note: `R1` also means "Release 1" in §17 and step-requirement R1–R4 in §12.2; context decides.

## Appendix B. Test catalogue (all proposed; none run)
| Family | Count | Where | First gate needing it |
|---|---|---|---|
| `T-SET-` | 8 | CI | BETA |
| `T-PRV-` | 9 | CI | BETA |
| `T-ATR-` | 8 | CI | BETA |
| `T-MIG-` | 10 | CI; 09 owner RF1 | BETA |
| `T-BAK-A` | 11 | CI/instrumented/device | BETA |
| `T-BAK-B` | 8 | device | AT |
| `T-BKX-` | 10 | CI/instrumented | BETA |
| `T-ATX-` | 11 | CI/instrumented | BETA |
| `T-LGX-` | 10 | CI | BETA |
| `T-GPS-` | 11 | CI + S3 | BETA |
| `T-STP-U` | 23 | CI | BETA |
| `T-STP-D` | 19 | device | BETA (D17–D19: AT) |
| `T-IDN-` | 6 | CI/device | PRE/BETA |
| `T-CI-ENV-` | 3 | CI + owner | PRE (record) |
| `T-CI-` | 11 | CI | BETA |
| `T-LEG-D` | 2 | device | AT/NB |
Gate-by-gate lists are §16.2. Not tests of this plan: the 16 Legacy Node tests run locally (EV-06). Spikes: S1–S5, S2h, S2r, S3-core, S2h-core, S-VAC, S-TRIG, S-BOOT, S-QUOTA, S-REAL, S-RECOV.

## Appendix C. Record templates
**C.1 Ledger row** (`AERUNO_HANDOFF/FEATURE_LEDGER.md`, P0.8): L#, feature, disposition, state, tasks, acceptance, evidence links, owner decision + date.
**C.2 Engineering decision log:** ID, date, finding, evidence tag, decision, who, affects (IDs), does it trigger GOV-03 (y/n).
**C.3 Device log (QA-10):** date, device, Android + patch, SDK extension, Health Connect version, build, procedure ID, ground truth, PASS/FAIL/INCONCLUSIVE, attachments.
**C.4 Gate report:** gate, commit, build digest, each condition with result and link, open [U], waivers, generated counts, owner line.

## Appendix D. Data-to-feature mapping
Authoritative: LGX-11 table (§12.5) and registers §5, §8. Not duplicated here. §17 "Data" column is its index.

## Appendix E. Map of every [U] line in sections 1–16 (file `MASTER_DEVELOPMENT_PLAN_v1.2_DRAFT_SECTIONS_1-16.md`, baseline of this review)
Checked by script: all 79 lines mapped; each ID exists in §21. The mapping is an author judgement [I].

| Line | ID |
|---|---|
| 13 | definition or procedure text, no open item |
| 91 | U-SRC-2 |
| 104 | U-CI-6 |
| 105 | U-CI-6 |
| 106 | U-CI-2 |
| 128 | U-LEG-1 |
| 172 | definition or procedure text, no open item |
| 175 | U-SRC-1 |
| 211 | U-LEG-1 |
| 284 | U-MIG-1 |
| 292 | U-MIG-2 |
| 298 | U-MIG-3 |
| 330 | U-MIG-1 |
| 493 | U-DAT-1 |
| 494 | U-DAT-2 |
| 512 | U-MIG-4 |
| 649 | U-STP-15 |
| 819 | U-MIG-5 |
| 861 | U-MIG-6 |
| 880 | U-MIG-7 |
| 931 | U-LEG-2 |
| 982 | U-ATX-4 |
| 1024 | U-BKX-2 |
| 1066 | U-BKX-6 |
| 1067 | U-BKX-7 |
| 1072 | U-BKX-3 |
| 1102 | U-QA-1 |
| 1170 | definition or procedure text, no open item |
| 1188 | definition or procedure text, no open item |
| 1236 | U-ID-3 |
| 1286 | U-ID-1 |
| 1288 | U-ID-2 |
| 1311 | U-ID-3 |
| 1315 | U-ATX-3 |
| 1355 | U-CI-3 |
| 1356 | U-CI-4 |
| 1357 | U-CI-5 |
| 1414 | U-CI-2 |
| 1458 | U-GPS-3 |
| 1528 | U-STP-14 |
| 1529 | U-STP-08 |
| 1563 | U-STP-18 |
| 1567 | U-STP-03 |
| 1629 | U-STP-09 |
| 1630 | U-STP-18 |
| 1635 | U-STP-09 |
| 1657 | U-STP-19 |
| 1663 | U-STP-20 |
| 1691 | U-STP-15 |
| 1705 | U-STP-21 |
| 1743 | U-STP-01 |
| 1744 | U-STP-09 |
| 1750 | U-ALL |
| 1824 | U-LEG-3 |
| 1827 | U-LEG-1 |
| 1845 | U-ATX-1 |
| 1859 | U-BKX-3 |
| 1862 | U-BKX-4 |
| 1875 | U-CEN-3 |
| 1876 | U-LEG-2 |
| 1877 | U-LEG-6 |
| 1943 | definition or procedure text, no open item |
| 1964 | U-QA-1 |
| 1972 | definition or procedure text, no open item |
| 1983 | U-STP-09 |
| 1990 | U-STP-10 |
| 2015 | U-ALL |
| 2138 | definition or procedure text, no open item |
| 2154 | U-SRC-1 |
| 2155 | U-QA-2 |
| 2192 | U-QA-3 |
| 2269 | U-APP-1 |
| 2304 | U-STP-14 |
| 2312 | U-STP-01 |
| 2342 | U-APP-2 |
| 2445 | definition or procedure text, no open item |
| 2470 | U-ALL |
| 2511 | U-ALL |
| 2561 | definition or procedure text, no open item |
