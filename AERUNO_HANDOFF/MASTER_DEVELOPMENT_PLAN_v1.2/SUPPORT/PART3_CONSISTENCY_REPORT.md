# Part 3 consistency report, sections 1–23 (updated 12 Dec 2026, after the second full read of §6–§15)
**Not an approval.** Sections 1–16 are unchanged. Every finding is marked **RESOLVED** (the resolution is stated in Part 3 and touches no owner-controlled decision; a text patch may still be pending at final integration), **PROPOSED** (exact correction written; waits for the owner's explicit answer) or **OPEN** (needs an owner decision or evidence first). Nothing is owner-approved by appearing here. The independent review's changes of 12 Dec (EV-08, EV-09, U-SRC-1/4 closed, CF-01, CF-20, CF-22 wording) are preserved.

## A. Method and limits
- First pass (11 Dec): targeted reading with truncated cells in §6–§13. **Second pass (12 Dec): §6–§15 read in full, no truncation** (`PART3_SECOND_READ_REPORT_S6-15.md`: ranges, method, limits). §16 and the Part 2 front matter were read for cross-checks.
- Scripted [S, static]: 79 `[U` lines mapped (Appendix E); 145 tasks covered by §20; 229 table requirement IDs mapped in §22; every task and test ID cited in Part 3 exists; cycle check `PART3_GRAPH_CHECK_SCRIPT.txt` (EV-11); reference check (EV-12).
- Not done: any build, CI, device, migration or `T-*` run. One reader (the Part 3 author); an independent read of §1–5 beyond targeted lines is still advisable.

## B. Findings and status
| CF | Sev. | Finding | Status | Resolution / where | Patch · GC | Owner needed |
|---|---|---|---|---|---|---|
| 01 | M | Baseline `f96535a…` in §3, P0.1, README; owner states `11d0327…` | **RESOLVED** | Live `main` verified at `11d0327…`; 2 ahead, 0 behind, 26 paths all `.md`/`.txt` (EV-08); U-SRC-1/4 closed | PL-01 | no |
| 02 | **H** | PAT.0 needs G-AT; SG-AT needs PAT.0; G-AT is inside SG-AT and also needs SG-AT. Cycle [S EV-11] | **PROPOSED** | PAT.0 needs P10a.5 + candidate date; G-AT recorded last | PL-14 · GC-01 | yes: GC-01 |
| 03 | **H** | P7.9 acceptance needs a REHEARSAL-mode transfer (wizard P10a.5) which needs P7.9; reaches P7t→P10a-core. Cycle [S EV-11] | **PROPOSED** | P7.9/P7.10 close on code, `U21..U23`, `D01..D14`; `D17..D19` at P10a.11 (SG-AT-07) | PL-15 · GC-02 | yes: GC-02 |
| 04 | M | §16.3 SG-AT omits P10a.12 required by SG-AT-12 | **RESOLVED** | §16.3 is derived from §16.2; reads "P10a.8 to P10a.12" | PL-16 · GC-03 | no |
| 05 | M | SG-BETA needs all of P9; P9.12 Needs OD-12, due at SG-AT-05 | **PROPOSED** | Refusal gate closes without OD-12; encryption/enabling wait for OD-12 or its deferral | PL-17 · GC-04 | yes: GC-04 |
| 06 | **H** | Option-B local signing cannot satisfy "Zone-4-signed" (IDN-12, SG-AT-06, BKX-08, P4.8, P10a.9, P12.6) or `T-CI-ENV` green (SG-BETA-03) | **PROPOSED** | Exact path-B procedure, record and wording; applies only if OD-02 = B. Security trade-off stated | PL-18 · GC-05 | **yes: OD-02** and GC-05 |
| 07 | M | P12 "Two-week observation" vs OD-11 [OPEN] | **RESOLVED** | Length is whatever OD-11 records (recommendation ≥14 days). OD-11 stays OPEN | PL-19 · GC-06 | no (OD-11 later) |
| 08 | L | Gradle 9.5.0 (P0.2, 13.4) vs CI 8.13 [V] | **RESOLVED** | Pinned and recorded at P0.2; 9.5.0 is a [U] candidate | PL-02 | no |
| 09 | L | F09 "six UK keys" vs nine | **RESOLVED** | "nine UK keys" | PL-03 | no |
| 10 | L | D11 decided (override file line 39 [V]) but absent from §2 | **RESOLVED** | §19.2 records it; §2 row proposed | PL-04 | no |
| 11 | M | D4, D7, D10, D12, D13, D20, D21, D22 missing from the 7 Dec list; P2b cites open D22 as settled | **RESOLVED** (register) | §19.6 lists them, all OPEN; list marked superseded | PL-05, PL-10 | decisions later |
| 12a | **H** | "Adopted unless owner objects" mechanism (§2, 7 Dec list E, 9.3, H3) adopts proposals by silence | **RESOLVED** | DEC-02/DEC-02a: no default adopted by silence; operating states unchanged | PL-12 · GC-13 | confirm DEC-02 (A-02) |
| 12b | **H** | Same-day cutoff is written as a MUST (ATR-14, 7.3, ATX-06) without a proposal tag | **OPEN** | Stays an engineering proposal (EP-01). Tags added at integration. Exact consequences in approvals B-01 | PL-13 | **yes: B-01** |
| 13 | M | SG-R1C-01 scope text omits rows that P9 and the ledger place in Release 1 | **PROPOSED** | Scope = ledger R1 rows; SG-R1C-04 governs | PL-28 · GC-16 | with EP-07 |
| 14 | L | App icon picker LATER (V11 K) vs DROP? (Appendix 3) | **OPEN** | §17 uses DROP?; owner answers | — | yes: A-05 |
| 15 | M | SG-NB-07 "rest recorded as not needed" but P10b.4 awaits P11 features | **PROPOSED** | "awaiting feature" state | PL-26 · GC-14 | yes: GC-14 |
| 16 | M | P12.7 Needs only P10a.10; ledger closure needs P11 decisions | **PROPOSED** | Needs add P11 decisions | PL-27 · GC-15 | yes: GC-15 |
| 17 | M | 14.2 "acyclic" covers node and `Needs` edges only; cycles 02/03 slipped through | **RESOLVED** | Graph check with gate and acceptance edges: 3 cycles as written, 0 after GC-01/02 (EV-11) | PL-34 | no |
| 18 | L | Temporary blocks and "Part 3 pending" statuses remain | **PROPOSED** (integration step) | Delete at final integration | PL-09 | no |
| 19 | L | R-IDs cited in H2 never defined | **RESOLVED** | Defined in §18 | — | no |
| 20 | M | No task owns run share image (L14), refresh-rate behaviour (L32), motion (L33). P8.4 is PR screens, not share | **RESOLVED** (assignment) | Share → P6.8; shell/refresh rate → P2a.4; motion specs → P2a.1, checklist → P12.1. No new task ID. Design questions U-SHARE-1, U-SHELL-1 stay [U] | PL-20–PL-23 · GC-10 | no |
| 21 | M | `T-MIG-03` (weight_log identity) at P10a, identities freeze at P3.11 | **PROPOSED** | Run in P1.9; P1.9 also needs P1.7 | PL-24 · GC-11 | yes: GC-11 |
| 22 | L | QA-12 counts script has no owner | **PROPOSED** | P0.8 owns `tools/plan/generate_counts.py`; AC1–AC6 in §23.8 | PL-25 · GC-12 | yes: GC-12 |
| 23 | M | §12–§15 cite V11 sections as normative | **PROPOSED** (integration step) | Copy into appendix or state "normative by reference" | PL-11 | no |
| 24 | **H** | `armed_at_utc` captured at STAGE yet must precede the cutoff: every AT day would be partial | **PROPOSED** | `armed_at_utc` = start of the current observed grant (new DL-16); STAGE probe recorded as `probe_at_utc` | PL-31 · GC-07 | yes: GC-07 |
| 25 | M | `T-STP-D17` "cutoff at the next midnight" vs same-day rule | **PROPOSED** (depends on B-01) | Arm ≥24 h earlier; same-day rehearsal | PL-32 · GC-08 | with B-01 |
| 26 | L | P12.10 "Freeze v1.2" after Release 1 vs freeze at approval | **PROPOSED** | Frozen at owner approval; P12.10 = Release 1 freeze note | PL-33 · GC-09 | yes: A-01 |
| 27 | M | G-PRIV channel defaults "adopted when v1.2 is approved unless the owner objects" (§1, 9.3, H3) | **RESOLVED** | Same as 12a; G-PRIV stays OPEN with operating states | PL-12 · GC-13 | confirm DEC-02 (A-02) |
| 28 | M | Part 1 H3 proposals missing from §19 (raw preservation, Layer B logical payload, NDJSON, UUIDv5) | **RESOLVED** | EP-09 added | — (H3 deleted by PL-09) | EP-09 answer at P3.11 |
| 29 | L | CI-15 job list omits `legacy-census-diff` | **RESOLVED** | Add to CI-15 | PL-06 | no |
| 30 | L | L21: V11 "LATER" vs P11.9 "DROP proposed" | **OPEN** | §17 keeps LATER; owner decides defer or drop | PL-29 · GC-16 | yes: A-05 |
| 31 | L | 6.1 store table omits `repair_row_log` | **RESOLVED** | Add the name | PL-07 | no |
| 32 | L | 14.2 sends estimates to "section 16" | **RESOLVED** | "section 20 (none given)" | PL-08 | no |
| 33 | L | SG-PRE-01 omits P0.7 while §16.3 says SG-PRE = P0 | **PROPOSED** | Add "P0.7 recorded or waived (D4)" | PL-30 · GC-17 | yes: GC-17 |
Totals (generated from this table): 33 findings, 34 rows because CF-12 is split into 12a and 12b: **RESOLVED 16, PROPOSED 15, OPEN 3** (12b, 14, 30). Two PROPOSED rows (18, 23) are final-integration steps that need no owner answer.

## C. Section by section (1–23)
| § | State | Notes |
|---|---|---|
| 1 | Needs edit | Scope wording CF-13; "default adopted unless objected" CF-27 |
| 2 | Needs edit | D11 missing (10); default-by-silence (12a); baseline (01) |
| 3 | Needs edit | Record live baseline and documentation-only comparison from EV-08; Gradle (08) |
| 4 | Consistent | — |
| 5 | Not fully re-read | 5.7/5.8 read; DL-16 proposed (CF-24); G-DISP counts 40/9/21 unchanged |
| 6 | Needs edit | 6.1 table (31); `weight_log` timing (21) |
| 7 | Needs edit | Same-day tags (12b); `armed_at` (24); PAT.0 (02) |
| 8 | Needs edit | F09 (09); T-MIG-03 phase (21) |
| 9 | Needs edit | G-PRIV wording (27); OD-12 timing (05) |
| 10 | Needs edit | Option B (06) |
| 11 | Needs edit | CI-15 (29); path B (06) |
| 12 | Needs edit | STP-22/ATX-06 (24); ATX-07 (02); D17 (25) |
| 13 | Needs edit | Gradle (08); D17 (25); QA-12 owner (22) |
| 14 | Needs edit | Cycles (02, 03, 17); estimates wording (32) |
| 15 | Needs edit | 02, 03, 05, 06, 07, 15, 16, 20, 21, 22, 26, 30 |
| 16 | Needs edit | 04, 06, 13, 15, 33 |
| 17 | Updated | 34 rows; no feature lost; task owners for L14/L32/L33 (20); L21 note (30) |
| 18 | Updated | R-SIGNB, R-COUNT, R-GATE updated |
| 19 | Updated | DEC-02a, EP-01 explicit, EP-08 widened, EP-09 |
| 20 | Updated | Gate ordering 20.1a |
| 21 | Updated | EV-10–EV-12 added; reviewer's EV-08/09 and U-SRC closures preserved; U-STP-22, U-SIGN-1, U-SHELL-1, U-SHARE-1, U-CNT-1, U-GATE-1 added |
| 22 | Updated | 22.6 deltas; QA-12 row |
| 23 | Updated | 23.4 GC-01–GC-17; 23.8 count script |

## D. Preserved
Path A; D23–D26; the 34 rows; the corrected Authority Transfer, rehearsal, recovery, GPS spool and backup contracts are referenced and changed only by the proposals PL-14, PL-15, PL-17, PL-18, PL-31 and PL-32, each awaiting the owner's answer.
