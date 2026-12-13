# AERUNO Native — Master Development Plan v1.2 — PART 3, section 19
## 19. Owner-decision register (updated 12 Dec 2026, after the second full read of §6–§15)
**Canonical** once reviewed; supersedes `SUPPORT/OPEN_OWNER_DECISIONS_UPDATED_2026-12-07.md` (kept as history). **No decision was made in Part 3.** Recommendations are [I]. "By" = latest safe point.

### 19.1 Rules
- DEC-01: only a dated owner statement, recorded in `docs/log/`, changes OPEN to decided.
- DEC-02: approving v1.2 approves no OPEN item and no [I] proposal listed in 19.5. **No default is adopted by silence.** Wording that says otherwise is superseded by this rule: §1 (G-PRIV "default adopted unless objected"), §2 ("a default adopted when this plan is approved"), 9.3 and H3 (channel defaults "adopted when v1.2 is approved"), and the 7 Dec list section E (route-channel defaults, same-day cutoff, `steps.source_preference`) (CF-12, CF-27; patch PL-12, PL-13). The owner confirms DEC-02 under A-02.
- DEC-02a: where the app needs a behaviour before an answer exists, it takes the **operating state** already written in the text (for G-PRIV: A1 include, A2 ask each time, A3 unset so scheduled export stays off, B exclude). An operating state is not a recorded approval and is shown as "not yet decided" in the gate report.
- DEC-03: an unanswered item blocks its "By" point. The app takes the safe state where one is defined.

### 19.2 Already decided [O]
| ID | Decision |
|---|---|
| O1 | Path A: Kotlin + Jetpack Compose |
| O2 | Legacy untouched and available until retirement approved |
| O3–O5 | Forest palette and three fonts; Variant C ×1.14; session-pill timer face Option 2 |
| O6 | Tabs: Today, Plan, Train, Progress, Me |
| O7 / V11-D5 | G01 Task 1 and 2; closed-day semantics |
| D9 | Forest production identity; theme-ready tokens |
| D11 | Floating bottom nav stays fixed (`OWNER_DECISIONS_OVERRIDE_2026-11-22.md` line 39 [V]; missing from §2: CF-10) |
| D14 | Four stages; 34-row ledger; no silent drop |
| D15 (part), D17/D18 (principles) | Update-ZIP kept where safe; read-only preflight; no untrusted code with write or signing rights; workflows outside ZIPs |
| D16 | Compose-first |
| D23 | Room authoritative for portable data and settings; DataStore device-local |
| D24 | One global Authority Transfer; one historical migration; no continuous sync |
| D25 | Legacy retirement is a separate final stage |
| D26 | AERUNO-managed backup plus Android Auto Backup supplement |
| D1/D19 principle | First real-data build uses production ID and stable production key |
| [OR] | Step requirements of 4 Dec (Health Connect preferred, `aggregate()`, one source, no deprecated Fit) |

### 19.3 Owner gates (all OPEN)
| Gate | Question | Recommendation [I] | By | Blocks | Unanswered |
|---|---|---|---|---|---|
| G-ID = OD-01 | Production application ID | Owner-controlled reverse-DNS; no Legacy ID, `prototype` or `beta` | before P4.8 | P4.8, SG-BETA-02 | No real data |
| G-KEY = OD-02 | Key custody and signing path. Options A (offline key + approval-gated Environment, Zone 4), B (sign locally on the owner's computer), C (generate in CI), D (reuse Legacy key); C and D are "not recommended" and "rejected" in 10.3. If B is chosen, the signing procedure and gate wording of GC-05 apply | A: offline key, two encrypted copies, approval-gated environment; B as fallback only if `T-CI-ENV-01` fails or the owner prefers it | before P4.8 and any production-ID rehearsal | P4.8, SG-AT-08 | No release build |
| G-PRIV | Route inclusion per channel | §9.3: snapshot include; manual ask; scheduled unset; cloud and transfer exclude | defaults: before P4.8; scheduled: with OD-12 | SG-AT | Scheduled export stays off |
| G-USE | Which features are actually used | Answer from real use; first pass P4.9 | P10a.10 | SG-AT-04 | No AT |
| G-DISP | Disposition of every K, UK, AL row (70, generated) | Approve row by row after loss preview. First look: AL19, UK07–UK09, AL14 | SG-AT | SG-AT-03, SG-RET-04 | No AT |
| ↳ G-RECOV | Per field: read Legacy storage read-only? | Only after S-RECOV, only for fields that matter | with G-DISP | P10b.1 | No recovery read |
| G-AT | Approve the transfer, day C | A morning with no Legacy activity | SG-AT-11, then the day | PAT | Legacy stays authoritative |
| G-RET | Retire Legacy | Only after SG-CUT and two archives | SG-RET | uninstall | Legacy stays installed |

### 19.4 Product decisions OD-01 to OD-12 (all OPEN)
| ID | Question | Recommendation [I] | By |
|---|---|---|---|
| OD-01 | = G-ID | see 19.3 | before P4.8 |
| OD-02 | = G-KEY | see 19.3 | before P4.8 |
| OD-03 (V11-D6 fallback) | Step fallback: none, sensor, or Recording API on mobile (Play services) | Health Connect first; decide on S2/S2h evidence | after S2; SG-AT-09 if needed |
| OD-04 | Step source labelling | Show source on Today and history | P7.7 |
| OD-05 | Health Connect background read | No at first | P7.3 |
| OD-06 | AT-day steps: (a) full day, (b) partial from arming, (c) composite (breaks STP-05, not designed) | (a) if armed before day C, else (b) | before SG-AT |
| OD-07 | `DELETE.txt` in ZIPs | Yes, bytes-only, protected paths | P0.4 |
| OD-08 | Owner as required reviewer for signing | Yes, if `T-CI-ENV-01` passes | P0.9 |
| OD-09 | Daily step totals in Auto Backup payload | Allow, with privacy note | before SG-AT |
| OD-10 (V11-D8) | Android 12/13 support level (minSdk 31) | "Supported, device-unverified" | P12 |
| OD-11 | Observation period | ≥14 consecutive days Native-only | SG-CUT |
| OD-12 (D-ENC) | Scheduled export: plaintext local, plaintext synced, encrypted, or deferred; route inclusion | Encrypted if any copy may sync; else plaintext local; never call plaintext safe | first scheduled export (P9.12) and SG-AT-05 |

### 19.5 Engineering proposals needing explicit approval [I]
| ID | Proposal | By | If refused |
|---|---|---|---|
| EP-01 | **Same-day cutoff** (ATR-14, ATX-06, 7.3): the final export and the commit happen on the same local date C; no cross-midnight transfer is offered; a flagged "late entry" action exists for Native rows dated before C. **Remains an engineering proposal. It is not adopted, and not approved by approving v1.2.** Exact text: §23.4 GC-08/GC-07 context and `SUPPORT/PART3_APPROVALS_REQUIRED.md` item B-01 | explicit YES or NO before P1.13 fixes INV-1–INV-4 | Redesign INV-1–INV-4, ATC-12, `T-ATX-02/07`, `T-STP-D17..D19`, OD-06 option (c) (composite day, which breaks STP-05), §7.3 and the PAT procedure; plan revision |
| EP-02 | Late-entry action for Native rows dated before C | P10a.5 | Block such rows |
| EP-03 | Rehearsal in a separate store on the production build (R-A) | P3.11 | R-B or R-C (ATX-04a) |
| EP-04 | Backup validity contract, durable GPS spool, post-commit task machine | P3.11 | Plan revision (data safety) |
| EP-05 | Thresholds: boot read 150 ms; import 60 s; payload 1/2 MB; snapshots 7 daily + 4 weekly, 200 MB or 3×; barrier 5 s; `pre_restore` 7 d; dead interval 120 min; arming lead 24 h; `spool_sync_s` 2 s; T1 10 s; pairing 5 min/20% | each at its spike | Set new values with evidence |
| EP-06 | `steps.source_preference` default `auto` | P7.1 | Choose another default |
| EP-07 | Ledger dispositions of §17 (23 / 8 / 3, generated) | scope: SG-BETA; each defer/drop: SG-R1C | Rows stay Open |
| EP-08 | Sequencing, gate-text and contract corrections GC-01–GC-17 (§23.4), **each answered separately**; none is approved by this register | SG-PRE (GC-01–GC-05, GC-12), later ones at their phase | The affected gate or task cannot pass as written, or the text stays ambiguous |
| EP-09 | Data-format proposals registered in Part 1 H3 and V11-D3 row: raw preservation of unmapped Legacy values in `import_meta`; Layer B as a logical payload (B2) rather than raw database files; logical NDJSON as the canonical export format; deterministic UUIDv5 import IDs with provenance and tombstones (D26 approved the two backup layers, not this design) | P3.11 (SDR) | SDR records [OPEN] alternatives; B1 (raw files) is rejected in 9.5 for stated reasons |

### 19.6 Carried V11 decisions that the 7 Dec list omitted (CF-11)
| ID | Question | State | By |
|---|---|---|---|
| D4 | Close, replace or waive N04/N05 | OPEN (V11: close N04, replace N05 with S1) | P0.7 / P2a |
| D7 | Include, defer or drop optional rows | OPEN, per row (§17) | P11 |
| D10 | Overlap design and foundation work | OPEN, non-blocking (no recorded answer found in the files checked) | P0 |
| D12 | Manage Plan: approve V05.2.1 or revise | OPEN | P4.5 |
| D13 | More palettes, dark theme, font options | OPEN, after Release 1 | after SG-R1C |
| D20 | Keep discarded runs hidden 30 days | OPEN | P6.6 |
| D21 | Signal-gap bridging (default: Legacy parity, flagged) | OPEN | P6.1 |
| D22 | Weekly Rhythm hit-region approach (V11 line 1172: full-bleed tiles, no drag-scrub, E8) | OPEN. P2b cites D22 next to the trailing placeholders as if settled (PL-10) | P2b |

Closed by supersession: V11-D2 (import add/replace → §6.5, D24), V11-D3 (→ D26), V11-D6 primary (→ [OR]), V11-D8 (→ OD-10), V11-D19 (→ D1/D19).

### 19.7 Conditional
| ID | Raised when | Question |
|---|---|---|
| R-ATTR | RF1 shows more than one programme with activity (P3.12) | Which programme owns plan-relative logs? By P10a.1 |
| D-D2D | Only if device transfer matters | Separate full payload for device transfer (low priority) |
| Waivers | Any failed gate condition (QA-06) | Per condition, in writing |
