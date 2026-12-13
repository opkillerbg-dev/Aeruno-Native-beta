# Second full read of sections 6–15: report (12 Dec 2026)
**Reader:** Claude (the Part 3 author). **Not independent of the author of Part 3.** The reading is a document review; no build, test or device run was performed. Findings are judgements with quoted anchors, not proofs of absence.

## 1. Scope and method
| Item | Detail |
|---|---|
| Baseline | commit `11d0327e3b9743de2c1ec1767a4772034864b1d8` (§21 EV-01, EV-08) |
| Files and ranges read in full | `02_SECTIONS_5-9_INTEGRATED.md` lines 1–56, 189–234 (5.7, 5.8), 271–1013 (§6–§9 and the temporary H1–H5 blocks); `03_SECTIONS_10-16_CLEAN.md` lines 1–1386 (front matter, §10–§16). Together about 2,130 lines |
| Method | Every table row printed whole (blank lines removed, **no column or character truncation**). Findings were written to a working notes file after each section. §1–4 were read only at lines 3, 9, 53, 73–79, 85–90 (targeted) |
| Not re-read | `02` lines 57–188 and 235–270 (§5.1–5.6, 5.9–5.11): outside the assignment (§6–§15) and read only in outline in the first pass. Part 3 relies on §5 only through the K/UK/AL/NS/DL IDs, which `ref_check` found in range |
| Machine checks [S, sandbox, static] | (a) `PART3_GRAPH_CHECK_SCRIPT.txt`: task-Needs graph, 145 tasks, 0 cycles; with the cross-references of §14–16 as written, **3 cycles**; with GC-01/GC-02, 0. (b) `PART3_REF_CHECK_SCRIPT.txt`: 145 tasks defined and none cited-but-undefined; no K/M/AL/UK ID out of range; one stale count phrase ("six UK keys", F09). (c) Part 3's own references: every task and test ID it cites exists in §1–16 |
| Limits | One reader. The extra edges in check (a) are my reading of gate and acceptance text. Tables were read, not executed. Anything not listed in §3 as a finding may still hide a conflict |

## 2. Result by section
| § | Read | Result | Findings (CF) |
|---|---|---|---|
| 6 Room, provenance, repair, undo | `02` 271–450 | Consistent. Import modes, item classes, REP-01–11, T-PRV-01–09 agree with 7.6, 8.x and ATX-09–12. `weight_log` identity waits for a [U] characterisation | 21 (confirmed); 31 (6.1 omits `repair_row_log`) |
| 7 Authority Transfer | `02` 451–624 | Consistent internally except the points below. ATC-09/BKX-06 deferral matches SG-AT-05. Restore matrix agrees with ATX-17 | 24 (`armed_at_utc` captured at STAGE; ATC-11 precedes STAGE); 12b (same-day written as MUST without a tag); 02 (PAT.0 prerequisites); 03 (rehearsal evidence) |
| 8 Migration | `02` 625–795 | Consistent. M/K/UK/AL counts (26/40/9/21) and LGX-11 agree; F09 stale | 09 (F09 "six UK keys"); 21 (M14 and T-MIG-03 phase) |
| 9 Backup | `02` 796–976 | Consistent except default adoption. BAK-05 = BKX-01. Layer B design flagged [I] | 27 (G-PRIV defaults "adopted when v1.2 is approved"); 06 (B tests need a Zone-4 build); 05 (9.9 vs OD-12) |
| H1–H5 | `02` 977–1013 | Temporary; H3 lists engineering proposals that Part 3 §19 had omitted | 28; 18 |
| Front matter (OD list, [OR]) | `03` 1–97 | OD-06 recommendation and OD-12 "needed by" read literally | 05, 24 |
| 10 Identity and signing | `03` 98–158 | IDN-01–03 [O]; option B is an "acceptable fallback" but no signing procedure exists for it | 06 |
| 11 Security and CI | `03` 159–266 | CI-17 gap is stated as [V] on `f96535a`; baseline unchanged (EV-08). `T-CI-07` needs Zone 4 | 06; 29 (CI-15 job list) |
| 12.1 GPS | `03` 267–306 | Consistent; D20, D21 cited as [OPEN] | 11 |
| 12.2 Steps | `03` 307–597 | STP-22–26 and 12.2.11 internally inconsistent on `armed_at_utc`; acceptance 7 depends on the wizard | 24; 03 |
| 12.3 AT contract | `03` 598–669 | ATX-07 has no G-AT prerequisite; ATX-04a alternatives are owner choices | 02; 12b |
| 12.4 Backup contract | `03` 670–689 | BKX-08/09 consistent with SG-AT-06 and SG-NB-03; require a "Zone-4-signed" build | 06 |
| 12.5 Legacy contracts | `03` 690–754 | LGX-11 checked row by row against Part 3 §17: all 34 agree | 20 (no share/shell/motion owner, via V11) |
| 13 QA | `03` 755–841 | `T-STP-D17` "next midnight"; Gradle 9.5.0; QA-12 has no task | 25; 08; 22 |
| 14 Graph | `03` 842–952 | Table authoritative. The acyclic claim covers only node and `Needs` edges | 17 (confirmed) |
| 15 Phases and tasks | `03` 953–1254 | 145 tasks. PAT.0, P7.9, P9.12, P12.7, P12 observation, P12.10, P10b.4 as listed below | 02, 03, 05, 07, 15, 16, 21, 22, 26, 32, 33 |
| 16 Gates (read for cross-checks) | `03` 1255–1386 | SG-PRE-01 allows option B while SG-BETA-03 needs `T-CI-ENV-*` green; 16.3 omits P10a.12 | 04, 06, 13, 15, 33 |

## 3. Findings confirmed or created by the full read
Anchors are `file:line` at the baseline.
| CF | Evidence (quoted, shortest) | New? |
|---|---|---|
| 02 | `03:1199` PAT.0 "Needs G-AT"; PAT header "runs only after SG-AT is green and the owner has decided G-AT"; `03:1300` SG-AT-02 and `03:1310` SG-AT-12 need the PAT.0 report; `03:1309` SG-AT-11 is G-AT; 14.1 "G-AT | SG-AT" | confirmed |
| 03 | `03:1134` P7.9 "Check passes in a REHEARSAL-mode transfer"; P10a.5 Needs P7.9; P7.10 "Complete `T-STP-D01..D19` log"; `03:1365` SG-BETA includes P7.9–P7.10 while SG-BETA-06 logs only D01–D14 | confirmed |
| 04 | `03:1366` SG-AT "plus P10a.8 to P10a.11" vs SG-AT-12 | confirmed |
| 05 | `03:1170` P9.12 Needs "OD-12"; `03:83` OD-12 "before the first scheduled export (P9.12) and before SG-AT-05"; 16.3 SG-BETA includes P9 | confirmed |
| 06 | `03:117` IDN-12 "Zone-4-signed"; `03:245` "falls back to option B"; `03:1276` SG-PRE-01 "or key custody falls back to option B"; `03:1288` SG-BETA-03 `T-CI-ENV-01..03`; `02:937` 9.8 | confirmed, widened (P4.8, P10a.9, P12.6, BKX-08) |
| 07 | `03:1238` "Two-week observation"; `03:82` OD-11 [OPEN]; SG-CUT-02 | confirmed |
| 09 | `02:758` F09 "six UK keys" | confirmed |
| 12 | `01:79` "a default adopted when this plan is approved"; 7 Dec list E "Same-day cutoff … adopted when v1.2 is approved unless the owner objects"; `02:469` ATR-14 MUST; `02:1004` H3 calls it an engineering proposal | confirmed; split into 12a (silence) and 12b (tag) |
| 15 | `03:1322` SG-NB-07 "the rest are recorded as not needed"; P10b.4 Needs "the feature exists" | confirmed |
| 16 | `03:1248` P12.7 Needs "P10a.10" only | confirmed |
| 17 | `03` 14.2: checks cover "the node table" and "the task tables" | confirmed; EV-11 shows 3 cycles |
| 20 | V11 Appendix 3 row 14 "B summary, route, GPX; R1 share"; row 32 "refresh-rate behaviour [U]"; row 33 "Compose animation specs (E7)"; v1.2 P6.8 "Summary, route, GPX export"; P8.4 "PR screens"; P2a.4 predictive back only | confirmed; the first Part 3 draft's "P8.4" was wrong (reviewer correct) |
| 21 | `02:351` and M14 "shape fixed by T-MIG-03"; `02:779` T-MIG-03 in 8.7; no P10a task lists T-MIG-03; P3.11 freezes identities | confirmed |
| 22 | `03:774` QA-12; `03:984` P0.8 = ledger and log template only | confirmed |
| 24 | `03:438` STP-22 "captured during STAGE"; `02:488`; 12.2.11 and `03:618` INV-3 "armed_at_utc < cutoff_instant_utc for a gap-free day C"; same-day puts STAGE on date C | confirmed (literal reading makes every AT day partial) |
| 25 | `03:815` `T-STP-D17` "with the cutoff at the next midnight"; D18 and D19 assume a same-day rehearsal | confirmed |
| 26 | `03:1251` P12.10 "Freeze v1.2"; `01:9` "After approval this plan is frozen" | confirmed |
| 27 | `02:840` "Defaults below are adopted when v1.2 is approved unless the owner objects"; `01:53`; `02:1002` | **new** |
| 28 | `02:1004` lists proposals (raw preservation, Layer B logical payload, NDJSON, UUIDv5) that Part 3 §19 omitted | **new** |
| 29 | `03:181` CI-15 omits `legacy-census-diff` that `03` 13.2 and P0 list | **new** |
| 30 | V11 Appendix 3 row 21 "LATER"; `03:1231` P11.9 "DROP proposed (replaced by Layer A)" | **new** |
| 31 | `02:279` 6.1 table lacks `repair_row_log` | **new** |
| 32 | `03:915` "milestone plan (section 16)" | **new** |
| 33 | `03:1276` SG-PRE-01 omits P0.7; §16.3 "SG-PRE | P0"; P0 Definition of Done "All P0 tasks done" | **new** |

## 4. Checks that found nothing
- K/UK/AL/M/AL ranges (40/9/21/26) and F-fixtures F01–F13 agree across 5.5–5.6, 8.2–8.3, 8.6, LGX-03 (except F09 wording).
- LGX-11 ledger data mapping equals the "Data" column of Part 3 §17 for all 34 rows.
- Every task `Needs` reference resolves; no dependency cycle in the `Needs` columns alone.
- Test families and counts: T-SET 8, T-PRV 9, T-ATR 8, T-MIG 10, T-BAK-A 11, T-BAK-B 8, T-BKX 10, T-ATX 11, T-LGX 10, T-GPS 11, T-STP-U 23, T-STP-D 19, T-IDN 6, T-CI 11, T-CI-ENV 3, T-LEG-D 2 (Part 3 Appendix B) agree with the ranges cited in §13.4 and §16.2.
- Restore matrix (7.7) agrees with ATX-17, BKX-09 and `T-ATR-05`.
- Layer B quota conflict (A6) is stated and designed to the stricter bound; no contradiction.
- ATC-09, BKX-06 and SG-AT-05 agree that a recorded deferral does not block the transfer.
- D11 has an owner source (`OWNER_DECISIONS_OVERRIDE_2026-11-22.md` line 39 [V]); D22 does not (V11 line 1172, needed by P2b).

## 5. What the full read did not settle
- Whether Gradle 9.5.0 exists and builds this project (P0.2).
- Whether Health Connect exposes enough to define arming better than "first observed grant" (D18, D19).
- Whether a share image should draw the route (privacy) — a design choice for P6.8.
- §5 outside 5.7/5.8 and §1–4 beyond the targeted lines were not re-read; an independent reader should cover them.
