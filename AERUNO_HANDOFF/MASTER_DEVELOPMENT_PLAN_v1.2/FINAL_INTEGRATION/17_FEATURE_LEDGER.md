# AERUNO Native — Section 17: final owner-approved feature ledger

**Status:** dispositions approved 13 December 2026; implementation not started/verified by this ledger.


## 17.1 Rules
| ID | Rule |
|---|---|
| LED-01 | 34 rows, numbers L1–L34 stable. No row is added, merged, renumbered or removed. |
| LED-02 | Dispositions are owner-approved: R1, LATER or DROP. |
| LED-03 | State remains Open until the acceptance criteria and evidence are complete. A disposition is not evidence of implementation. |
| LED-04 | LATER and DROP are recorded by the owner's dated decisions. Silence is not approval. |
| LED-05 | G-USE remains open: if the owner actually uses a feature scheduled later/dropped, review that use explicitly before Authority Transfer. |
| LED-06 | A row closes only on its acceptance criteria plus logged evidence. UI completion alone closes nothing. |
| LED-07 | Dropping a feature never drops its historical data. K, UK and AL dispositions are separate and remain subject to G-DISP/G-RECOV. |
| LED-08 | Counts are generated from this table. The accepted disposition counts are 23 R1, 7 LATER and 4 DROP. |

### 17.2 Owner-approved ledger
“Beta” continues to mean required before SG-BETA under the detailed gate tables. Data identifiers remain as defined in LGX-11. The feature names, task IDs and detailed acceptance criteria below preserve the reviewed ledger; approved amendments are folded into the affected rows.

| L | Feature | Disp. | Beta | Tasks | Depends on | Data | Acceptance criteria |
|---|---|---|---|---|---|---|---|
| 1 | Today dashboard | R1 | yes | P7.7 | L3, L7, L13, L15 | AL20 | Every day state renders; "no data" never shown as 0; view-model test per state; owner phone check |
| 2 | Readiness score | R1 | yes | P9.6 | L3, L15; P1.7 | K01, K29, K36–K38, M16, M17 | Equals oracle on F07 at fixed date (`T-MIG-02`, `T-LGX-07`); override persists |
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
| 14 | Run summary, PRs, route, share, GPX | R1 (share in R1, not Beta) | yes, except share | P6.2, P6.8, P8.4 | L13 | M09–M11, K30 | Oracle parity; GPX equals persisted points; routes flagged `legacy_decimated`; share image rendered from persisted run data; bitmap size/palette checks; privacy note on route depiction; owner phone share test |
| 15 | All-day steps | R1 | yes | P7.1–P7.5, P7.9, P9.9 | OD-03/04/05/06, S2 | K39, K40, K08, AL03 | 12.2.14 criteria 1–9 |
| 16 | Progress, history, analytics | R1 | yes | P8.1, P8.2, P8.5 | L7, L14, L15 | M21, K34, K35 | Integers exact, floats 1e-9; parity sheet equals Legacy |
| 17 | Body map and heat | LATER | if used | P8 (if used) else P11.3 | G-USE | K29, UK02 | Deferral record; or recovery/volume parity |
| 18 | Weekly review card | LATER | if used | P8 (if used) else P11.4 | G-USE | K39 input | Deferral record; or oracle parity and share |
| 19 | Streaks and goals | R1 | yes | P1.3, P8.3 | L3, L15 | K24, K40 | Streak equals Legacy on F04 and on RF1 |
| 20 | Backup export and import | R1 | yes | P1.11, P3.6, P4.7, P9.10–P9.12, P10a.1, P10a.7–P10a.9 | OD-12, G-PRIV | UK01, UK03 | §8.7 and §9.10 acceptance |
| 21 | File sync | DROP | no | none | none | AL06, AL13 | Owner-approved drop: no separate sync; backup/export/restore covers the current private single-user need |
| 22 | Storage safety, migrations | R1 | yes | P3.1–P3.5, P3.9, P3.10, P10a.6 | S-VAC, S-TRIG | AL17, M01 | `T-PRV-01..09`, `T-BAK-A2/A3`; no destructive migration; recovery screen |
| 23 | Notifications and nudges | R1 | yes (reminders) | P7.8, P9.7 | permission | K08, K09, K15, K28 | Fires once; re-armed after boot, time change, restore; nudge goldens |
| 24 | Widgets | LATER | if used | P11.5 | L15 | AL05, K09 | Deferral record; or reads `steps_day` only |
| 25 | Voice cues | R1 | yes | P6.9 | L13 | K10, AL04 | Cue at each km and interval change; audio focus device check |
| 26 | App icon picker | DROP | no | P11.6 | owner | AL07 | Owner-approved drop; no icon picker |
| 27 | Run weather | LATER | if used | P11.7 | network and location (owner) | AL09 | Deferral record; or opt-in forecast |
| 28 | Settings, theme foundation, appearance and FX controls | R1 settings + multi-theme foundation + FX controls; full Glass Studio editor DROP | yes | P2a.1, P2a.3, P9.8 | D13 (approved multi-theme direction) | K13, K14, K16, K18–K23, K25, UK07–UK09, AL12, AL15 | Old Money Light is the first finished theme; theme architecture supports later light/dark themes; basic appearance/FX controls round-trip; full Glass Studio editor is excluded; unverified Legacy theme values remain in import metadata pending mapping approval |
| 29 | Help layer | LATER | if used | P11.8 | P9 | AL10, UK04–UK06 | Deferral record; or contextual help checklist |
| 30 | Loading gate | DROP (platform splash) | no | none (P2a replaces) | owner | none | Owner-approved drop; use the native Android splash screen |
| 31 | Offline / PWA | DROP (native is offline) | no | none | owner | cache only | Owner-approved drop; native Android app provides offline behaviour |
| 32 | Android shell | R1 | yes | P2a.4 (edge-to-edge, insets, predictive back, refresh-rate observation), P12.1, P12.3 | S5 | none | Edge-to-edge, insets, predictive back on phone (refresh-rate request implemented or recorded as not requested with device observation) |
| 33 | Motion | R1 | yes | P2a.1, P12.1 | K21, K23 | K21, K23 | Reduce-motion honoured; motion-token checklist; reduce-motion switches every token to its reduced form |
| 34 | Build and CI tooling | R1, continuous | yes | P0, P12.6 | OD-07, OD-08 | none | `T-CI-01..11`, `T-CI-ENV-01..03` (or recorded fallback), release dry run |

### 17.3 Disposition summary

| Disposition | Count | Rows |
|---|---:|---|
| R1 | 23 | L1–L8, L10, L12–L16, L19, L20, L22, L23, L25, L28, L32–L34 |
| LATER | 7 | L9, L11, L17, L18, L24, L27, L29 |
| DROP | 4 | L21, L26, L30, L31 |
| **Total** | **34** | All rows accounted for |

C-01 through C-06 are now recorded. L21 file sync is DROP (C-03), not LATER. L28 retains normal theme/skin capability and FX controls; only the separate full Glass Studio editor is dropped. L28’s first finished theme is Old Money Light; the architecture must support later light and dark themes. C-02 LATER items may be revisited only through a recorded usage/scope decision. G-USE remains open. Feature drops do not decide the 70 Legacy data-field dispositions.

D12 requires Manage Plan V05.2.1 to be revised to match approved Plan logic and metrics before approval; it is not an additional feature disposition. L14 share-image details are owned by P6.8. L32 shell and L33 motion obligations are assigned to the tasks shown above.
