# AERUNO Native — Master Development Plan v1.2 — PART 3, sections 17–18
**Status:** working draft, 11 Dec 2026. Not frozen, not approved. Planning only. Baseline `11d0327e3b9743de2c1ec1767a4772034864b1d8`. Tags as Appendix A.

## 17. Feature ledger (34 rows)

### 17.1 Rules
| ID | Rule |
|---|---|
| LED-01 | 34 rows, numbers L1–L34 stable. No row is added, merged, renumbered or removed. |
| LED-02 | Dispositions: **R1** (Release 1), **LATER**, **DROP?** (proposed drop). All are proposals [I] (V11 Appendix 3; D14 approves the ledger and four stages, not each row). |
| LED-03 | State: **Open**, **Migrated and verified**, **Deferred (owner)**, **Dropped (owner)**. Every row is Open today [V: no product code]. |
| LED-04 | Deferred or Dropped needs the owner's dated record. Silence is not approval. An unapproved LATER or DROP? row stays Open and fails SG-R1C-04. |
| LED-05 | A row the owner uses (G-USE) must be built before SG-AT or explicitly paused by the owner (SG-AT-04, ATC-08), whatever its disposition. |
| LED-06 | A row closes only on its acceptance criteria plus logged evidence (QA-02, QA-07). UI completion alone closes nothing. |
| LED-07 | Dropping a feature never drops its data. K, UK, AL dispositions are separate (G-DISP). |
| LED-08 | Counts are generated from this table (QA-12). |

### 17.2 Ledger
"Beta" = needed for SG-BETA by §16.2 or by the §16.3 phase list. "Data" = LGX-11.

| L | Feature | Disp. | Beta | Tasks | Depends on | Data | Acceptance criteria (all proposed) |
|---|---|---|---|---|---|---|---|
| 1 | Today dashboard | R1 | yes | P7.7 | L3, L7, L13, L15 | AL20 | Every day state renders; "no data" never shown as 0; view-model test per state; owner phone check |
| 2 | Readiness score | R1 (owner confirms wanted) | yes | P9.6 | L3, L15; P1.7 | K01, K29, K36–K38, M16, M17 | Equals oracle on F07 at fixed date (`T-MIG-02`, `T-LGX-07`); override persists |
| 3 | Plan, plan list, day view | R1 | yes | P1.1–P1.6, P2b, P4.3–P4.6 | D12, D22 | M03, M05–M08, M22, AL19 | E12 numbers 15/20/20/16% reproduce; `MonthGrid` cases pass; imported plan equals Legacy; owner phone walk-through |
| 4 | Plan generator, onboarding | R1 (default plan first) | yes | P4.2, P9.1–P9.3 | P1.7 | M02, M04, AL11 | Equals oracle; onboarding runs once and not again after restore |
| 5 | Plan builder | R1 | yes | P9.4 | L4 | M03 | Only `vplan`-valid plans saved; builder walk-through |
| 6 | Smart Week | R1 | yes | P9.5 | L3, L4 | AL19, M07, M08 | Equals `coachcalc` goldens; preview, apply, undo; hand edits preserved |
| 7 | Workout session, sets, progression | R1 | yes | P5.1–P5.3, P5.6 | L3 | M05, M12–M14, K31–K33 | Equals oracle on F06; process death loses no logged set; provenance on rows |
| 8 | Timers, wake lock | R1 | yes | P5.4, P5.5 | L7 | K02, K03 | Rest cue within logged tolerance with screen off; monotonic-clock tests |
| 9 | Hands-free player | LATER | if used | P11.1 | P5, P6.9 | K32, AL04 | Owner deferral record; or set count, rest, voice checklist |
| 10 | Exercise library (108; 62 pictured) | R1 | yes | P4.1, P5.7 | image licence (U-V11-8) | K06 | All 108 load; search and detail work; licence recorded before SG-R1C |
| 11 | Online library (opt-in) | LATER | if used | P11.2 | INTERNET permission (owner) | AL08 | Deferral record; or opt-in, offline fallback |
| 12 | Swap exercise | R1 | if used | P4.4, P5.8 | G-USE | M22, AL01 | Swap survives restart; AL01 disposition executed. If unused, still built before SG-R1C or deferred by owner |
| 13 | GPS run tracking | R1 | yes | P6.1, P6.3–P6.7, P6.10 | S3, D20, D21 | K04, K11, K12, K17, K24, K26, K27, AL02 | T1–T4 met; `T-GPS-01..11`; 30 min screen-off run; recovery sheet per class |
| 14 | Run summary, PRs, route, share, GPX | R1 (share in R1, not Beta) | yes, except share | P6.2, P6.8 (summary, route, GPX; **run share image: P6.8 as extended by PL-20, GC-10**), P8.4 (PR screens only) | L13 | M09–M11, K30 | Oracle parity; GPX equals persisted points; routes flagged `legacy_decimated`; PR list equals oracle (P8.4); share image checklist per P6.8 extension (V11 Appendix 3 row 14) |
| 15 | All-day steps | R1 | yes | P7.1–P7.5, P7.9, P9.9 | OD-03/04/05/06, S2 | K39, K40, K08, AL03 | 12.2.14 criteria 1–9 |
| 16 | Progress, history, analytics | R1 | yes | P8.1, P8.2, P8.5 | L7, L14, L15 | M21, K34, K35 | Integers exact, floats 1e-9; parity sheet equals Legacy |
| 17 | Body map and heat | LATER | if used | P8 (if used) else P11.3 | G-USE | K29, UK02 | Deferral record; or recovery/volume parity |
| 18 | Weekly review card | LATER | if used | P8 (if used) else P11.4 | G-USE | K39 input | Deferral record; or oracle parity and share |
| 19 | Streaks and goals | R1 | yes | P1.3, P8.3 | L3, L15 | K24, K40 | Streak equals Legacy on F04 and on RF1 |
| 20 | Backup export and import | R1 | yes | P1.11, P3.6, P4.7, P9.10–P9.12, P10a.1, P10a.7–P10a.9 | OD-12, G-PRIV | UK01, UK03 | §8.7 and §9.10 acceptance |
| 21 | File sync | LATER (V11 Appendix 3; **P11.9 labels it "DROP proposed": CF-30, owner decides, A-05**) | if used | P11.9 | none | AL06, AL13 | Owner record: deferred or dropped (D26 export replaces the function; replacement still needs the same record) |
| 22 | Storage safety, migrations | R1 | yes | P3.1–P3.5, P3.9, P3.10, P10a.6 | S-VAC, S-TRIG | AL17, M01 | `T-PRV-01..09`, `T-BAK-A2/A3`; no destructive migration; recovery screen |
| 23 | Notifications and nudges | R1 | yes (reminders) | P7.8, P9.7 | permission | K08, K09, K15, K28 | Fires once; re-armed after boot, time change, restore; nudge goldens |
| 24 | Widgets | LATER | if used | P11.5 | L15 | AL05, K09 | Deferral record; or reads `steps_day` only |
| 25 | Voice cues | R1 | yes | P6.9 | L13 | K10, AL04 | Cue at each km and interval change; audio focus device check |
| 26 | App icon picker | DROP? | no | P11.6 | owner | AL07 | Owner drop record, or six aliases work |
| 27 | Run weather | LATER | if used | P11.7 | network and location (owner) | AL09 | Deferral record; or opt-in forecast |
| 28 | Settings, Glass studio, Lite, skins | R1 settings + FX level; **Glass studio and skins DROP?** | yes | P2a.1, P2a.3, P9.8 | D13; drop record | K13, K14, K16, K18–K23, K25, UK07–UK09, AL12, AL15 | Every typed K round-trips; FX levels work; separate owner record for each dropped sub-part |
| 29 | Help layer | LATER | if used | P11.8 | P9 | AL10, UK04–UK06 | Deferral record; or contextual help checklist |
| 30 | Loading gate | DROP? (platform splash) | no | none (P2a replaces) | owner | none | Owner drop record; splash behaves on phone |
| 31 | Offline / PWA | DROP? (native is offline) | no | P11.10 | owner | cache only | Owner drop record; app works in flight mode |
| 32 | Android shell | R1 | yes | P2a.4 (**as extended by PL-21, GC-10: edge-to-edge, insets, predictive back, refresh-rate behaviour**), P12.1, P12.3 | S5 | none | Edge-to-edge, insets, predictive back on phone; refresh-rate request implemented or recorded as not requested, with the device observation (V11 row 32 marks it [U]) |
| 33 | Motion | R1 | yes | P2a.1 (motion tokens from V11 E7, as extended by PL-22, GC-10), components that animate (P2a.2, P2a.4, P2a.5, P5.5, P6.7), P9.8 (reduce-motion setting), P12.1 (**animation checklist and reduced-motion test, PL-23**) | K21, K23 | K21, K23 | Reduce-motion honoured; animation checklist passes (V11 Appendix 3 row 33) |
| 34 | Build and CI tooling | R1, continuous | yes | P0, P12.6 | OD-07, OD-08 | none | `T-CI-01..11`, `T-CI-ENV-01..03` (or recorded fallback), release dry run |

### 17.3 Counts (generated)
| Disposition | Rows | Members |
|---|---|---|
| R1 | 23 | L1, L2, L3, L4, L5, L6, L7, L8, L10, L12, L13, L14, L15, L16, L19, L20, L22, L23, L25, L28, L32, L33, L34 |
| LATER | 8 | L9, L11, L17, L18, L21, L24, L27, L29 |
| DROP? | 3 | L26, L30, L31 |
| **Total** | **34** | Open: 34; closed: 0. L28 also carries DROP? sub-parts |
V11 listed the app icon picker as LATER in §K and DROP? in Appendix 3. This ledger uses Appendix 3 (CF-14). L21 is LATER in V11 Appendix 3 but P11.9 says "DROP proposed" (CF-30); this ledger keeps LATER until the owner answers. L28 carries DROP? sub-parts (Glass studio, skins). No disposition here is approved (LED-02).

## 18. Risk register
Severity/likelihood H, M, L are estimates [I]. "Gate" = latest gate at which the risk must be mitigated or accepted in writing. All mitigations are planned, none verified.

### 18.1 Data integrity
| ID | Risk | S/L | Mitigation | Detect | Gate |
|---|---|---|---|---|---|
| R17 | Database corruption or failed Room migration | H/L | DAT-02, DAT-03, snapshots, pre-migration copy | `T-BAK-A2/A3`, migration tests | SG-BETA |
| R-TRIG | Provenance triggers unavailable or lost on swap/migration | M/L | Repository rule is primary; S-TRIG; LGX-13 | `T-PRV-06`, `T-LGX-06` | SG-BETA |
| R-ROLLBACK | Restore silently rewinds authoritative data | H/L | 7.7 matrix, pre-restore snapshot, journalled swap, loss preview | `T-ATR-05/06`, `T-ATX-10` | SG-BETA |
| R16 / R-TZ | Zone, DST, midnight errors | M/M | Local dates, injected clock, ATC-10, owner review of near-midnight runs | `T-ATR-01`, `T-PRV-09`, `T-STP-U10..U12` | SG-AT |
| R-SPOOL | Run points lost or duplicated (spool, drain, barrier) | H/M | GPS-09–GPS-14, T1, T4 | `T-GPS-02`, `07..11`, S3 | SG-BETA |

### 18.2 Migration and authority
| ID | Risk | S/L | Mitigation | Detect | Gate |
|---|---|---|---|---|---|
| R5 | Silent fidelity loss | H/M | Registers K/UK/M/AL, preview, oracle, RF1 | `T-MIG-02/04/05/09` | SG-AT |
| R-REAL | Real export differs from fixtures | H/M | P3.12 early dry run | S-REAL | SG-AT |
| R-SHAPE | `wtLog`/nudge shape wrong | M/M | Characterisation before ID freeze (**T-MIG-03 sits at P10a but IDs freeze at P3.11; GC-11 moves it to P1.9**) | `T-MIG-03` | P3.11 |
| R-OLD | Older backup version refused | L/L | MIG-10; export from current Legacy | `T-MIG-01` | SG-AT |
| R-ATTR / R-PLAN-REL | Plan-relative logs attributed to wrong programme or imported late | M/M | LGX-08, R-ATTR, `undatable_late`, AT-only reps | `T-LGX-08`, `T-ATR-08` | SG-AT |
| R-CENSUS | Unknown Legacy key or store missed | M/L | AST census job, unknown-key retention | `T-LGX-01` | SG-BETA |
| R-AT-STEP | AT-day steps wrong, partial or mis-labelled | M/**H** | STP-22–STP-26, OD-06; **`armed_at_utc` meaning must be fixed: GC-07 (CF-24)** | `T-STP-U21/U22`, `D18`, `D19` | SG-AT |
| R-LEGACY-SVC | Legacy service keeps running or is revived | M/M | ATX-13–ATX-16, PAT.5, positive control | `T-LEG-D01` | SG-NB |
| R-AT-HUMAN | Owner uses Legacy between export and commit | M/L | Same-day proposal, ATC-12, typed confirmation. Residual: undetectable | attestation | PAT |
| R-AT-PARTIAL | Crash after commit leaves tasks incomplete | H/L | `at_post_commit` resume; `AT_COMPLETE` derived | `T-ATX-05/06` | SG-AT |

### 18.3 GPS and steps
| ID | Risk | S/L | Mitigation | Detect | Gate |
|---|---|---|---|---|---|
| R1 / R22 | OEM kill, gappy run, restart without location | H/M | Foreground service from visible UI, explicit gaps, recovery sheet | S3, `T-GPS-06` | SG-BETA |
| R13 | Android FGS, alarm, targetSdk 36 rules | M/M | No exact alarms; minimal permissions | S3, S5, device | SG-BETA |
| R2 / R21 | Steps wrong or unavailable; no attribution on device | H/M | Health Connect aggregate, one source per day, `no_data` | `T-STP-U01..U23`, `D01..D14` | SG-BETA |
| R-SIDELOAD | Sideloaded build gets no Health Connect grant or no Layer B restore | H/M | Test first (`D01`, `T-BAK-B3`); Layer B never relied on; OD-03 reopens | `D01`, `B3` | SG-BETA / SG-AT |
| R-FIT-DEP | Deprecated Fit API enters through shared artifact | M/L | STP-01–STP-03, CI guard | `T-CI-06`, `T-STP-U17` | SG-PRE |

### 18.4 Backup, privacy, security
| ID | Risk | S/L | Mitigation | Detect | Gate |
|---|---|---|---|---|---|
| R-QUOTA | Auto Backup quota (2 MB vs 25 MB docs) | M/M | Logical payload, shedding, BKX-07 | S-QUOTA, `T-BAK-B6/B7` | SG-AT |
| R-SCHED | Scheduled export silently stops | H/M | Freshness state, catch-up, banner | `T-BAK-A6/A7` | SG-NB |
| R-BKINVALID | Truncated or partial file accepted | H/L | BKX-01 validity contract | `T-BKX-01..05` | SG-BETA |
| R-CLOUDSYNC / R-PRIV | Plaintext health/route export uploaded; routes expose home | H/M | OD-12, G-PRIV, schedule off by default; Legacy export copies are plaintext with GPS (BKX-05) | `T-BKX-06` | SG-AT |
| R-PASS | Encryption passphrase lost with the backup | H/L | Owner custody note; snapshots remain | encrypted round trip | SG-AT |
| R-SINGLE | All copies on one phone (schedule deferred) | H/M | ATC-09 verified complete export; owner stores off-device (attestation) | ATC-04/09 | SG-AT |
| R25 / R6 | Key lost or unstable: no in-place update | H/L | Two offline copies, IDN-13, `ADOPT LINEAGE` path | `T-IDN-02/05` | SG-BETA |
| R-KEYLEAK | Signing key leaks | H/L | Zone 4 or local signing; never in Gradle job | `T-CI-08` | P4.8 |
| R20 / R24 | Untrusted ZIP runs with write or secret; overwrites Legacy oracle | H/M | CI-01–CI-19. **Open today: apply workflow has no branch filter or protected paths [V §3]** | `T-CI-01..11` | SG-PRE |
| R14 | Personal data or key in public repo | H/L | Deny-list, RF1 private | key guard | continuous |

### 18.5 Cutover, delivery, product
| ID | Risk | S/L | Mitigation | Gate |
|---|---|---|---|---|
| R23 / R8 | Feature silently lost; parity creep | H/M | §17 rules, G-USE | SG-AT, SG-R1C |
| R-CUT | Retirement before Native is proven; no way back after AT | H/L | SG-CUT, observation (OD-11), two Legacy archives, fix-forward | SG-RET |
| R-GATE | Dependency cycles or unmeetable gate text stall delivery (CF-02, 03, 05, 06). The cycle check of 12 Dec finds 3 cycles in the text as written and none after GC-01/GC-02 [S, static] | H/H | Approve GC-01–GC-05 (§23.4) before P0 | SG-PRE |
| R-SIGNB | Local-signing fallback (OD-02 B) has no approval gate and no Zone-4 page: a ZIP-derived build could be signed without review | H/L | Path B signing record and BUILD-AFFECTING check (GC-05); owner signs only reviewed artifacts | SG-BETA |
| R-COUNT | Hand-typed counts drift (QA-12 has no owner task today) | M/M | P0.8 count script (GC-12) | SG-PRE |
| R-OWNER | Owner time: S2/S3, G-DISP, G-USE, RF1 | M/H | Start early (§20.3) | SG-AT |
| R7 | No tests or local builds today | H/H | P0 | SG-PRE |
| R15 | One reference device | M/H | Emulators, OD-10 statement | SG-R1C |
| R9 | Stale documents mislead | M/H | P0.6, §23.2 precedence | SG-PRE |
| R3 / R4 / R11 / R18 | Glass cost; type clipping; accessibility; theme contrast | M/M | S1, font-scale tests, P12.1 | SG-R1C |
| R10 / R19 | Design drift; design-first delay | M/M | D16 Compose-first; G01 references | per slice |
| R12 | Toolchain churn (Gradle version conflict CF-08) | M/M | Pin at P0.2 | SG-PRE |
| R-LIC | Exercise image or font licence unresolved | M/L | Owner/licence review | SG-R1C |
