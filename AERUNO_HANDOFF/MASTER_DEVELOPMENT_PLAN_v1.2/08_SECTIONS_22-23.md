# AERUNO Native — Master Development Plan v1.2 — PART 3, sections 22–23
## 22. Requirement traceability and crosswalks
### 22.1 Method
Chain: requirement → task → test or check → acceptance gate. Gate codes: PRE, BETA, AT, NB, R1C = SG-*. **T-** = proposed test, none run. **R:** = review or inspection (weaker than a test; listed so it is visible). **O:** = owner attestation or decision. A range row (`REP-01..REP-07`) covers every ID in it. Coverage generated: **229 requirement IDs defined in table form in sections 1–16, all mapped** [S: script]. The mapping itself is an author judgement [I] and needs independent review. Requirements stated only in prose are not counted.

### 22.2 Requirement → task → test → gate
| Requirement | Task | Test / check | Gate |
|---|---|---|---|
| SET-01 | P3.4 | T-SET-03 | BETA |
| SET-02 | P1.8 | T-SET-01 | PRE |
| SET-03 | P1.8 | T-SET-01,T-SET-03 | BETA |
| SET-04 | P1.8 | T-SET-05 | BETA |
| SET-05 | P1.8,P3.4 | T-SET-04 | BETA |
| SET-06 | P3.2 | T-PRV-02 | BETA |
| SET-07 | P3.6 | T-SET-02 | BETA |
| SET-08 | P10a.1 | T-SET-08,T-MIG-04 | AT |
| SET-09 | P9.7,P10a.7 | T-SET-07 | BETA |
| SET-10 | P3.9 | T-SET-06 | BETA |
| SET-11 | P1.8 | T-SET-03 | BETA |
| SET-12 | P1.8,P9.12 | T-BKX-06 | BETA |
| DAT-01 | P1.4,P3.1 | T-PRV-09 | BETA |
| DAT-02 | P3.10 | T-BAK-A3,T-BAK-A5 | BETA |
| DAT-03 | P3.2 | R: recovery-screen check | BETA |
| DAT-04 | P3.3 | T-BAK-A8,T-ATX-06 | BETA |
| DAT-05 | P3.1 | T-PRV-03 | BETA |
| DAT-06 | P3.3,P7.4 | T-STP-U09,T-STP-U19 | BETA |
| DAT-07 | P6.4 | T-GPS-07 | BETA |
| PRV-01 | P3.1 | T-PRV-05 | BETA |
| PRV-02 | P3.2 | T-PRV-01 | BETA |
| PRV-03 | P3.2 | T-PRV-05 | BETA |
| PRV-04 | P3.2 | T-PRV-02 | BETA |
| PRV-05 | P3.2 | T-PRV-07 | BETA |
| PRV-06 | P3.2 | T-PRV-05 | BETA |
| PRV-07 | P3.9 | T-PRV-06 | BETA |
| PRV-08 | P8 | R: schema review | BETA |
| PRV-09 | P1.9 | T-PRV-01 | BETA |
| PRV-10 | P1.9 | T-PRV-01 | BETA |
| PRV-11 | P10a.1 | T-PRV-02 | NB |
| PRV-12 | P10a.1 | T-PRV-01,T-MIG-08 | AT |
| PRV-13 | P3.2,P10a.1 | R: audit_event assertion | BETA |
| PRV-14 | P1.9 | T-LGX-02 | BETA |
| REP-01..REP-07 | P10a.6 | T-PRV-04 | BETA |
| REP-08..REP-11 | P10a.6 | T-PRV-03 | BETA |
| ATR-01 | P10a.5 | T-ATX-01 | BETA |
| ATR-02 | P4.7 | R: marker and filename check | PRE |
| ATR-03 | P4.8 | T-ATR-07,T-IDN-03 | PRE |
| ATR-04 | P10a.5 | T-ATR-04 | BETA |
| ATR-05 | P10a.5 | T-ATR-03,T-ATR-04 | BETA |
| ATR-06 | P10a.7 | T-ATR-05 | BETA |
| ATR-07 | P1.10 | T-ATR-02,T-STP-U13 | AT |
| ATR-08 | P10a.5 | T-ATR-03 | BETA |
| ATR-09..ATR-11 | P10a.7 | T-ATR-05,T-ATR-06 | BETA |
| ATR-12 | P3.1,P10a.5 | T-ATX-03,T-STP-U23 | BETA |
| ATR-13 | P10a.5 | T-ATX-04 | BETA |
| ATR-14 | P1.13 | T-ATX-02,T-ATX-07 (EP-01) | AT |
| ATC-01 | P4.8,P10a.5 | T-IDN-05 | AT |
| ATC-02 | P10a.5 | T-ATR-04 | AT |
| ATC-03 | P10a.5 | T-MIG-01 | AT |
| ATC-04 | P10a.5,PAT.1 | O: two copies | AT |
| ATC-05 | P10a.4 | T-MIG-05; O: G-DISP | AT |
| ATC-06 | P1.10,PAT.0 | T-ATR-02 | AT |
| ATC-07 | P8.5 | T-MIG-09 | AT |
| ATC-08 | P10a.10 | O: G-USE | AT |
| ATC-09 | P9.10,P10a.9 | T-BAK-A1; O: OD-12 | AT |
| ATC-10 | P10a.5 | T-ATR-01; O: zone | AT |
| ATC-11 | P7.9 | T-STP-D17..D19 | AT |
| ATC-12 | P10a.12,PAT.5 | T-LEG-D01; O | NB |
| ATC-13 | P10a.5,PAT.2 | O: typed phrase | AT |
| ATC-14 | P10a.5 | T-GPS-10,T-ATX-08 | AT |
| MIG-01 | P4.7,P10a.1 | T-MIG-01 | AT |
| MIG-02 | P10b.1 | O: G-RECOV | NB |
| MIG-03 | P10a.1 | T-MIG-07,T-LGX-05 | AT |
| MIG-04 | P10a.4 | T-MIG-04,T-MIG-05 | AT |
| MIG-05 | P10a.1 | T-MIG-04 | AT |
| MIG-06 | P8,P10a.2 | T-MIG-02 | AT |
| MIG-07 | P10a.3 | T-MIG-02,T-MIG-09 | AT |
| MIG-08..MIG-09 | P10a.4 | R: preview and report check | AT |
| MIG-10 | P3.7 | T-MIG-01 | BETA |
| MIG-11 | P1.9 | T-PRV-01 | BETA |
| MIG-12 | P1.9 | T-LGX-02,T-LGX-03 | BETA |
| BAK-01 | P3.5,P3.6,P9.11 | T-BAK-A1..A11 | AT |
| BAK-02 | P10a.9 | T-BAK-B1,T-BAK-B3 | AT |
| BAK-03..BAK-04 | P3.6 | T-BAK-A4,T-BAK-A5 | BETA |
| BAK-05 | P3.6 | T-BKX-01..05 | BETA |
| BAK-06 | P3.6,P10a.8 | R: no secrets/coordinates scan | AT |
| BAK-07 | P9.11 | T-BAK-A6,T-BAK-A7 | AT |
| BAK-08 | P9.11,P9.12 | T-BAK-A8 | AT |
| BAK-09 | P3.5 | T-BAK-A11 | BETA |
| BAK-10 | P10a.7 | T-BAK-A9 | BETA |
| BAK-11 | P9.12 | T-BKX-06 | AT |
| IDN-01..IDN-03 | P4.8 | T-IDN-01..06; O: G-ID,G-KEY | BETA |
| IDN-04..IDN-06 | P0.4 | T-IDN-01 | PRE |
| IDN-07..IDN-08 | P0.10,P4.8 | T-CI-08,T-IDN-02 | BETA |
| IDN-09..IDN-10 | P4.8 | T-IDN-03,T-IDN-05 | BETA |
| IDN-11 | P7.9 | T-STP-D17 | AT |
| IDN-12 | P4.8,P10a.9 | R: build provenance in gate log | AT |
| IDN-13 | P4.8 | T-IDN-06 | BETA |
| CI-01..CI-09 | P0.4 | T-CI-01..05,T-CI-07 | PRE |
| CI-10 | P0.4,P0.10 | T-CI-08 | PRE |
| CI-11 | P0.10 | T-CI-06 | PRE |
| CI-12 | P0.2 | R: version review | PRE |
| CI-13..CI-14 | P0.6,P0.10 | R: guard and settings check | PRE |
| CI-15 | P0.4 | T-IDN-01 | PRE |
| CI-16..CI-17 | P0.4 | T-CI-02,T-CI-09,T-CI-10 | PRE |
| CI-18 | P0.11 | oracle-diff run | PRE |
| CI-19 | P0.4 | T-CI-11 | PRE |
| GPS-01..GPS-02 | P6.4,P6.5 | T-GPS-04,T-GPS-05 | BETA |
| GPS-03 | P6.1 | T-GPS-01,T-GPS-03 | BETA |
| GPS-04 | P3.3,P6.8 | T-BAK-A8 | BETA |
| GPS-05 | P6.5 | R: permission check; S3 | BETA |
| GPS-06 | P6.6 | T-GPS-06 | BETA |
| GPS-07..GPS-08 | P6.3 | R: GPX fake; dependency check | BETA |
| GPS-09..GPS-12 | P6.4 | T-GPS-07..09,T-GPS-11 | BETA |
| GPS-13 | P6.4,P10a.5 | T-GPS-10 | BETA |
| GPS-14 | P6.10 | T-GPS-02 | BETA |
| GPS-15..GPS-16 | P10a.1 | T-LGX-03,T-LGX-05 | AT |
| STP-01..STP-03 | P0.10,P7.2 | T-CI-06,T-STP-U17 | PRE |
| STP-04..STP-12 | P1.12,P7.4 | T-STP-U08..U15 | BETA |
| STP-13..STP-14 | P7.4 | R: offline and stored-field check | BETA |
| STP-15 | P0.5 | T-STP-D10 | BETA |
| STP-16..STP-17 | P1.12 | T-STP-U09,T-STP-U13 | BETA |
| STP-18 | P7.9 | T-STP-D17 | AT |
| STP-19 | P1.2 | T-STP-U20 | BETA |
| STP-20 | P7.7 | R: label check (OD-04) | BETA |
| STP-21 | P1.12 | T-STP-U02..U04 | BETA |
| STP-22..STP-26 | P1.12,P7.9 | T-STP-U21..U23,D17..D19 | AT |
| ATX-01..ATX-02d | P1.13,P10a.5 | T-ATX-01,03,05,06 | AT |
| ATX-03..ATX-04a | P10a.5 | T-ATX-04 | BETA |
| ATX-05 | P10a.5 | T-ATX-08 | BETA |
| ATX-06..ATX-08 | P1.13,P10a.5,PAT | T-ATX-02,07,11 | AT |
| ATX-09..ATX-12 | P1.13,P10b.2 | T-LGX-08,T-ATR-08 | NB |
| ATX-13..ATX-16 | P10a.12,PAT.5 | T-LEG-D01 | NB |
| ATX-17 | P10a.7 | T-ATX-09,T-ATX-10 | BETA |
| ATX-18 | optional | T-LEG-D02 | none |
| BKX-01..BKX-04 | P3.6,P9.11 | T-BKX-01..05 | BETA |
| BKX-05..BKX-06 | P9.12 | T-BKX-06 | AT |
| BKX-07..BKX-08 | P10a.8,P10a.9 | T-BAK-B1..B8,T-BKX-08 | AT |
| BKX-09 | P10a.7 | T-BKX-09 | BETA |
| BKX-10 | P3.9 | T-BKX-10,S-VAC | BETA |
| BKX-11 | P3.6 | T-ATX-09 | BETA |
| LGX-01 | P0.6 | T-LGX-10 | PRE |
| LGX-02..LGX-04 | P0.11,P10a.4 | T-LGX-01 | AT |
| LGX-05..LGX-07 | P1.9 | T-LGX-02,03,09 | BETA |
| LGX-08 | P3.12,P10a.1 | S-REAL,T-LGX-08 | AT |
| LGX-09 | P1.9,P3.1 | T-LGX-09 | BETA |
| LGX-10 | P10a.2 | T-LGX-07 | AT |
| LGX-11 | P12.7 | R: ledger cross-check | R1C |
| LGX-12 | none | R: wording | none |
| LGX-13 | P3.9 | T-LGX-06 | BETA |
| QA-01..QA-02 | all | R: gate report review | all |
| QA-03 | P1.4 | R: injected fakes | PRE |
| QA-04..QA-06 | all | R: gate report review | all |
| QA-07 | P12.7 | R: ledger evidence | R1C |
| QA-08..QA-10 | P0.8 | R: CI history and log template | all |
| QA-11 | P10a.7 | T-BKX-09 | AT |
| QA-12 | P0.8 (**as extended by GC-12; today no task builds the script**, CF-22) | AC1–AC6 of 23.8 when approved; until then R: author-run counts | all |

### 22.3 Owner requirements
| Requirement | Plan | Gate |
|---|---|---|
| Path A | §2, §4 | all |
| D23 | §5, §6; SET, DAT | BETA |
| D24 | §7, §8, §12.3; ATR, ATC, ATX; LGX-12 | AT, NB |
| D25 | §16, §23.5; P12.8, P12.9 | CUT, RET |
| D26 | §9, §12.4; BAK, BKX | AT |
| Production ID before real data | §10; IDN-01; P4.8 | BETA |
| Safe update ZIP | §11; CI | PRE |
| Step requirements R1–R4 | §12.2, §13.3, §15 P7, §16.4 | BETA, AT |
| 34-row ledger, no silent drop | §17 | AT, R1C |
| No workout/run quotas | QA-01; §16 | all |
| Evidence tags; no unrun [S] | QA-02; §21 | all |

### 22.4 Source-plan crosswalk
| V11 | v1.2 |
|---|---|
| Verdict, A, B | §1, §3 |
| C feature inventory; Appendix 3 | §17 |
| D design system | §4, P2a (V11 text still referenced) |
| E architecture, product rules | §4–§7, §15 |
| F background reliability; G data | §5–§9, §12 |
| H CI | §10, §11 |
| I testing | §13 |
| J risks | §18 |
| K milestones; L next actions | §14–§16, §20 |
| Appendix 1 decisions | §19 |
| Appendix 2, 4 evidence, unverified | §21 |
| Appendix 5 crosswalk | §22 |
| "Changes from v1.0" | §23.7 |

**V11 dependency (CF-23).** Sections 12–15 still cite V11 F6–F8, F7a, F14, I2, I4, I6–I10 as normative. V11 therefore stays in `SUPPORT/` and those subsections are normative **by reference only**, where not superseded by v1.2. Preferred fix at final integration: copy them into an appendix.

### 22.5 Audit findings
AUD-C1–C10, D1–D7, E1–E5, F1–F6 → disposition per `SUPPORT/PART2_AUDIT_DISPOSITION_MATRIX.md` and §12.3–12.5. Part 3 does not re-adjudicate them. Residuals found by the Part 3 reviews: CF-02, 03, 24, 25 (see 23.4).

### 22.6 Traceability under the proposed corrections (applies only if approved)
| Requirement | Today | Under the proposal |
|---|---|---|
| STP-22–STP-26, ATC-11, ATX-06 INV-3 | P1.12, P7.9; `T-STP-U21..U23`, `D17..D19` at SG-AT | adds DL-16 (P1.8), `probe_at_utc`; `T-STP-U21/U22` extended; P7.9 closes before the rehearsal, `D17..D19` at P10a.11 (GC-02, GC-07, GC-08) |
| ATX-07, ATX-08 step 0, SG-AT-02, SG-AT-12 | PAT.0 needs G-AT (cycle) | PAT.0 needs P10a.5 and a candidate date (GC-01) |
| BKX-05, BKX-06, OD-12 | P9.12 needs OD-12 | refusal gate closes at SG-BETA; enabling and encryption at OD-12 or deferral (GC-04) |
| IDN-12, BKX-08, SG-AT-06, CI-09 | Zone-4 only | "via the OD-02 path"; path B record and `T-CI-07B` if OD-02 = B (GC-05) |
| MIG-06 `weight_log` identity, M14 | `T-MIG-03` at P10a | `T-MIG-03` in P1.9, before P3.11 (GC-11) |
| QA-12 | no owner task | P0.8 with AC1–AC6 (GC-12) |
| L14 share, L32 refresh rate, L33 motion | no task | P6.8, P2a.4, P2a.1 and P12.1 (GC-10) |
| SG-NB-07, P12.7 | wording, Needs | GC-14, GC-15 |

## 23. Governance, change control and release readiness
### 23.1 Roles
Owner: decides, approves, runs device protocols and PAT. Design partner (ChatGPT): design. Claude: implementation and artifacts, one task card at a time (`AGENTS.md`). Independent reviewer: audits before freeze; approves nothing.

### 23.2 Precedence
1. Newest dated owner decision. 2. `AGENTS.md` safety rules where not superseded (P0.6). 3. v1.2 sections 1–23 (§23.4 readings apply only after approval). 4. Engineering decision log (cannot override 1–3). 5. V11 and historical originals: reference only.

### 23.3 Change control
| ID | Rule |
|---|---|
| GOV-01 | v1.2 is a draft until the owner records approval. **Approval freezes it** (01 change-control rule); P12.10 is read as the Release 1 freeze note (GC-09, proposed). |
| GOV-02 | After freeze, findings go to `docs/ENGINEERING_DECISION_LOG.md` (template C.2). |
| GOV-03 | A change to architecture, safety, data integrity, authority model or critical path needs a dated plan revision and owner approval. |
| GOV-04 | IDs (tasks, tests, requirements, decisions, ledger rows) are never renumbered or reused. |
| GOV-05 | A gate condition changes only by revision; skipping one needs a written waiver (QA-06). Waivers never cover an open data-loss or double-count defect. |
| GOV-06 | One card at a time; green CI before a card counts; log entry per card. |
| GOV-07 | Any schema change ships with migration test and export-registry update in the same change. |
| GOV-08 | A change to package ID, signing or app data needs explicit owner approval. |

### 23.4 Proposed corrections GC-01–GC-17 (none approved)
Sections 1–16 are **not edited**. Each GC is a proposal: until the owner answers it, the original text stands and the open finding stays open (EP-08, DEC-02). Class: **M** mechanical (no owner-controlled decision touched; may be applied at final integration), **E** engineering contract, gate or dependency (needs the owner's explicit YES), **O** touches an owner decision (needs the owner's explicit answer to that decision). Exact wording, consequences and alternatives: `SUPPORT/PART3_INTEGRATION_PATCH_LIST.md` (PL-xx). Status of every finding: `SUPPORT/PART3_CONSISTENCY_REPORT.md`.

| GC | CF | Class | Proposal (summary) | Patch |
|---|---|---|---|---|
| GC-01 | 02 | E | PAT.0 needs P10a.5 and a candidate date, **not** G-AT; G-AT is recorded last as SG-AT-11 and is not a prerequisite of SG-AT-11 itself; PAT.1 needs a passed SG-AT and G-AT | PL-14 |
| GC-02 | 03 | E | P7.9/P7.10 close on code, `T-STP-U21..U23` and `D01..D14`; `D17..D19` are logged at P10a.11 (SG-AT-07 already says so); 12.2.14 acceptance 7 moves with them | PL-15 |
| GC-03 | 04 | M | §16.3: SG-AT also needs P10a.12 (SG-AT-12 already requires it) | PL-16 |
| GC-04 | 05 | E | P9.12 Needs OD-12 is read as: the refusal gate closes without it; the encryption path and the enabling of P9.11 wait for OD-12 or its recorded deferral (due at SG-AT-05) | PL-17 |
| GC-05 | 06 | **O** (OD-02) | If key custody is option B: a stated signing procedure, signing record, gate wording "production-signed via the OD-02 path", `T-CI-07B`, `T-CI-ENV-*` recorded N/A. If option A: no change | PL-18 |
| GC-06 | 07 | M | P12 "two-week observation" becomes "observation period per OD-11" (OD-11 stays OPEN) | PL-19 |
| GC-07 | 24 | E | `armed_at_utc` = start of the current unbroken observed `READ_STEPS` grant, persisted device-locally (new DL-16), copied at STAGE; the STAGE probe time is recorded separately as `probe_at_utc` | PL-31 |
| GC-08 | 25 | E, depends on EP-01 | `T-STP-D17`: arm ≥24 h earlier; rehearsal under the same-day invariants; no "next midnight" cutoff | PL-32 |
| GC-09 | 26 | O (plan approval) | Plan frozen at the owner's approval (01 change-control rule, GOV-01); P12.10 becomes the Release 1 freeze note | PL-33 |
| GC-10 | 20 | M | Ledger obligations get task owners: run share image → P6.8; refresh-rate and shell behaviours → P2a.4; motion specs → P2a.1, checklist → P12.1. P8.4 stays PR screens. No new task ID | PL-20–PL-23 |
| GC-11 | 21 | E | `T-MIG-03` characterisation runs in P1.9 (before the P3.11 identity freeze); P1.9 also needs P1.7 | PL-24 |
| GC-12 | 22 | E | P0.8 owns the count-generation script: `tools/plan/generate_counts.py`, acceptance AC1–AC6 (23.8) | PL-25 |
| GC-13 | 27, 12a | O-process | Remove approval-by-silence for G-PRIV channel defaults and other "adopted unless objected" wording (DEC-02, DEC-02a) | PL-12 |
| GC-14 | 15 | E | SG-NB-07: P10b items waiting for a feature are recorded "awaiting feature", not "not needed" | PL-26 |
| GC-15 | 16 | E | P12.7 also needs the P11 decisions | PL-27 |
| GC-16 | 13, 30 | O (ledger, EP-07) | SG-R1C-01 scope is the ledger's Release 1 rows (§17) and SG-R1C-04 governs; P11.9 label for L21 follows the owner's answer | PL-28, PL-29 |
| GC-17 | 33 | E | SG-PRE-01 lists P0.7 (N04 result recorded, or the owner's recorded waiver, D4) | PL-30 |

Mechanical items without a GC (CF-01, 08, 09, 10, 11, 18, 19, 23, 29, 31, 32) are PL-01–PL-11.

### 23.5 Release readiness
Applies to every build that holds real data; items add to §16, they do not replace it.

| ID | Check | From |
|---|---|---|
| RR-01 | Commit SHA, CI run, APK SHA-256, certificate digest recorded | SG-BETA |
| RR-02 | `versionCode` higher than installed; upgrade-over-install tested on a non-authoritative store | SG-BETA |
| RR-03 | Verified complete export taken **before** installing over authoritative data | after PAT |
| RR-04 | Schema change: migration test from every shipped version; no destructive fallback | SG-BETA |
| RR-05 | Export registry complete; guards green | SG-BETA |
| RR-06 | No spike code, test screens or mock labels presented as data | SG-BETA |
| RR-07 | Permission list matches the disclosure text | SG-R1C |
| RR-08 | Known limitations and open [U] printed | all gates |
| RR-09 | Rollback stated: before AT reinstall is allowed; after AT only higher `versionCode` fix-forward or verified restore, never uninstall without an independent verified export | all |
| RR-10 | Licences recorded (fonts, exercise images, libraries) | SG-R1C |
| RR-11 | Post-release: recovery path if the app will not open (snapshot, last export, key custody note) written | SG-R1C |

Stages: Native Beta with AT (SG-PRE → SG-NB), Release 1 candidate (SG-R1C), cutover acceptance (SG-CUT), Legacy retirement (SG-RET). Retirement removes the installed Legacy app only; reference source stays (D25).

### 23.6 Approval and final integration (owner-triggered)
1. Independent review of 1–23. 2. Owner answers the approvals list (`SUPPORT/PART3_APPROVALS_REQUIRED.md`). 3. Apply accepted patches (`SUPPORT/PART3_INTEGRATION_PATCH_LIST.md`) and answers into 1–16 as a dated revision. 4. Apply PL-01–PL-11 (mechanical). 5. Remove temporary blocks (integration status, ambiguities, "Part 3 not started") (CF-18, PL-09). 6. Regenerate counts with the 23.8 script, or by the sandbox method until P0.8 exists, and re-run the graph check (U-GATE-1). 7. Merge into one file; checksum. 8. Owner records approval. Only approved patches are applied. **None of 3–8 is done. v1.2 is not frozen or approved.**

### 23.7 What changed from v1.1
| Area | v1.2 |
|---|---|
| Settings and authority | D23: Room holds portable settings |
| Migration | One global Authority Transfer; add-only supplements; provenance |
| Backup | AERUNO-managed layers plus Auto Backup; validity contract |
| Identity and CI | Production ID/key before real data; four trust zones |
| Steps | Health Connect primary; fallback evidence-gated |
| GPS | Durable spool; four tolerances T1–T4 |
| Roadmap | P10a, PAT, P10b; seven gates; cutover and retirement separated |
| Quality | Device protocols; no quotas; generated counts |

### 23.8 Count-generation script: assignment (QA-12, GC-12, proposed)
Today no task builds it (CF-22): P0.8 creates the ledger and the log template only, and P0.11's "counts are generated" covers the Legacy registry only.
| Item | Proposal |
|---|---|
| Owner task | **P0.8**, extended; Needs P0.1 and P0.11 (the registry counts come from `docs/census/LEGACY_CENSUS.json`) |
| Path | `tools/plan/generate_counts.py` (Python 3 standard library only; not a protected path, so changes go through the preflight) |
| Inputs | the integrated plan file (path fixed at final integration), `AERUNO_HANDOFF/FEATURE_LEDGER.md`, `docs/census/LEGACY_CENSUS.json` |
| Generated counts | ledger rows and dispositions (R1 / LATER / DROP? / closed / deferred / dropped); K, UK, AL, M rows; tasks; graph nodes and edges; requirement IDs and test IDs per family; open [U], OD, G- and EP items |
| Outputs | `docs/log/COUNTS_<date>.md` and `docs/log/COUNTS_LATEST.json`; the block is pasted into every gate report with the script's commit SHA |
| Mode `--check` | exits non-zero when a number in plan prose marked with a count token (`<!--count:key-->N`) differs from the generated value; prose without tokens is listed as "unchecked" |
| AC1 | two runs on the same inputs give byte-identical output |
| AC2 | on the integrated plan it reproduces the author-run counts of this review (34 rows, 23/8/3 dispositions, 145 tasks, 70 K/UK/AL rows) or the differences are explained |
| AC3 | `--check` fails on a seeded mismatch (a copy with 34 changed to 33) |
| AC4 | the gate report template (Appendix C.4) contains the counts block |
| AC5 | runs in under 30 s, no network, no Android dependency |
| AC6 | a CI job calls it; adding the job is a workflow paste by the owner (CI-03), not part of this plan correction |
This section specifies; it adds no code and no workflow. The sandbox checks of EV-10 to EV-12 are not this script.

