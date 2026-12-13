# AERUNO Native — Master Development Plan v1.2 — PART 3, section 21
## 21. Evidence register and unverified register (updated 12 Dec 2026; independent-review changes preserved, second-read additions marked)
Supersedes, once reviewed, `SUPPORT/UNVERIFIED_ITEMS_AFTER_PART2_AUDIT.md` and the change log's [U] table (kept as history).

### 21.1 Executed checks and independently verified evidence [S]
| EV | What | Result |
|---|---|---|
| EV-01 | `unzip -z` on the **full-repository baseline archive** used for the source inspection (not the incremental Part 3 `update.zip`) | Comment `11d0327e3b9743de2c1ec1767a4772034864b1d8` (reported by the Part 3 author) |
| EV-02 | `sha256sum` of that **full-repository baseline archive** | `23e4b0338559ff39439a258b46b5bf6742c937f3e23262dc0ca2df9939171769`; 599 files, 691 entries (reported by the Part 3 author) |
| EV-03 | `sha256sum -c` of `UPDATE_SHA256SUMS.txt` and the plan checksum list | no mismatch |
| EV-04 | Source facts re-read | 10 Kotlin files, 1,153 lines; Kotlin 2.3.0, AGP 8.13.2, BOM 2026.05.00, Haze 1.7.2; CI Gradle **8.13**; `allowBackup="false"`; no wrapper; no `FEATURE_LEDGER.md` or decision log |
| EV-05 | Legacy counts | 69 web JS, 15 Java, 16 `*.test.js` |
| EV-06 | `node tests/*.test.js` on a scratch copy of `legacy-reference`, Node v22.23.5 | **16 pass, 0 fail.** Not CI; not Legacy's Node 20 |
| EV-07 | Python/grep checks on the plan documents | see consistency report §C |
| EV-08 | Independent live GitHub verification on 12 Dec 2026: read `main` branch and compare `f96535a1d9c10e1f6a95aa979db76d7d0804e8bf` to `11d0327e3b9743de2c1ec1767a4772034864b1d8` | `main` points to `11d0327e3b9743de2c1ec1767a4772034864b1d8`; compare is `ahead` by 2, `behind` by 0; 26 changed paths, all `.md` or `.txt`. No application source or workflow path changed. [S; GitHub branch and compare API: https://github.com/opkillerbg-dev/Aeruno-Native-beta/compare/f96535a1d9c10e1f6a95aa979db76d7d0804e8bf...11d0327e3b9743de2c1ec1767a4772034864b1d8] |
| EV-09 | Inspect the incremental Part 3 ZIP uploaded for this review (`update (1).zip`) | SHA-256 `cec18a19fef708a8e5eb0433496f93e84035179926386a8486d834503314f68f`; 15 ZIP entries (10 files), no corrupt member, duplicate path or symlink; ZIP comment is empty. This is not the full-repository baseline archive in EV-01/02. [S; local ZIP inspection] |
| EV-10 | **Second full read (12 Dec 2026, Claude):** `02_SECTIONS_5-9_INTEGRATED.md` lines 1–56 (front matter, ambiguities), 189–234 (5.7, 5.8) and 271–1013 (§6–§9 and the temporary blocks); `03_SECTIONS_10-16_CLEAN.md` lines 1–1386 (§10–§16), every table cell read in full, no truncation, at the commit of EV-01/EV-08. §1–4: targeted lines only (3, 9, 53, 73–79). §5 outside 5.7/5.8 not re-read | Report: `SUPPORT/PART3_SECOND_READ_REPORT_S6-15.md`. A reading, not a test [S: reading logged; results are findings, not proof of absence] |
| EV-11 | `SUPPORT/PART3_GRAPH_CHECK_SCRIPT.txt` run on file 03 (Python 3, sandbox) | Task-Needs graph: 145 tasks, 0 cycles (confirms the 14.2 claim at task level). With the cross-references of §14–16 as written: **3 cycles** (G-AT↔SG-AT; PAT.0→G-AT→SG-AT→PAT.0; P7.9↔P10a.5). With GC-01/GC-02 applied: 0 cycles. The extra edges are the author's reading of the text |
| EV-12 | `ref_check` over §1–16 (Python 3, sandbox) | 145 tasks defined, none cited-but-undefined; no K/M/AL/UK ID beyond its range; stale phrase "six UK keys" found once (F09); `BKX-2` hit is `U-BKX-2` |

**Not executed:** Android or Gradle build, CI workflow, instrumented test, device protocol, Health Connect, GPS, migration, backup/restore, SAF provider, Python UI tests, Legacy census, or any `T-*` test of this plan. EV-10 to EV-12 read and check documents; they run no test of the plan. GitHub was queried only for the live `main` ref and the commit comparison recorded in EV-08; no build or runtime evidence was obtained.

### 21.2 Evidence from earlier passes (not repeated unless listed above)
[D] here means reported by an earlier author: 6 Dec AST census and graph script; 29 Nov G01 QA hashes and visual-pack hashes; Android and GitHub documentation fetched 3–5 Dec (re-check at the phase that depends on it).

### 21.3 Unverified register
All remaining open items below are [U]. U-SRC-1 and U-SRC-4 are retained as closed historical IDs for traceability to Appendix E; their closure evidence is EV-08. Evidence for remaining items goes to `docs/log/` (QA-10).

**Source, CI, identity, tooling**
| ID | Unverified | Method (specific) | Blocks |
|---|---|---|---|
| U-SRC-1 | **CLOSED — EV-08:** live `main` was verified at `11d0327…` on 12 Dec 2026 | GitHub branch lookup and commit comparison; repeat at P0.1 only if `main` moves before work starts | none (recheck at P0.1 if branch has moved) |
| U-SRC-2 | Historic: two `f96535a` archives identical | Per-file hash manifest; or retire as superseded by new baseline | nothing |
| U-SRC-3 | Legacy tests pass in CI (local pass: EV-06) | `oracle-diff` on pinned Node (CI-18) | P0.11 |
| U-SRC-4 | **CLOSED — EV-08:** the GitHub comparison from `f96535a…` to `11d0327…` lists 26 changed paths, all `.md` or `.txt`; no application source or workflow path changed | GitHub compare result, checked 12 Dec 2026; P0.1 should still record its own fresh baseline diff | none for this historical comparison |
| U-CEN-1 | Census CI job absent | Build tool and `legacy-census-diff`; `T-LGX-01` | P1.8, P1.9 |
| U-CEN-2 | Cross-file constants resolved by hand | Constant propagation or reviewed allow-list | P0.11 |
| U-CEN-3 | Real export has unpredicted keys | P3.12 on RF1 | P10a.1 |
| U-CI-1 | Section 11 controls do not exist | `T-CI-01..11` on a throwaway branch | SG-PRE |
| U-CI-2 | Environment with reviewers works; repo public | `T-CI-ENV-01..03` | OD-08, P4.8 |
| U-CI-3 | Newer stable connect-client | Check releases page; pin | P0.2 |
| U-CI-4 | Secret scanning / push protection available | Owner reads repository security settings | P0.1 |
| U-CI-5 | `ARYA_PAT` present | Owner reads secret names only | P0.9 |
| U-CI-6 | Owner's ZIP generator behaviour | Apply a test ZIP through preflight, or owner supplies it | P0.4 |
| U-ID-1 | Package and certificate assertions | `T-IDN-01..06` | SG-BETA-02 |
| U-ID-2 | `namespace` independent of `applicationId` | First build with new ID | P0.4 |
| U-ID-3 | Owner has a computer for keys | Owner answer | P4.8 |
| U-QA-1 | Emulator infrastructure, including Health Connect flow | S4: run `connected` job once | P0.2, P3 |
| U-QA-2 | Need for Turbine, Robolectric, Konsist | S4 decision record | P0.2 |
| U-QA-3 | Screenshot-test tool | Choose or record manual | P2a |

**Legacy device and data meaning**
| ID | Unverified | Method | Blocks |
|---|---|---|---|
| U-LEG-1 | Installed Legacy ID | `adb shell pm list packages` | optional ATX-18 |
| U-LEG-2 | `run-as` can read both stores | S-RECOV, read-only | P10a.4 |
| U-LEG-3 | Revoke + force stop survives reboot; commands detect service | `T-LEG-D01` with positive control | SG-AT-12, PAT.5 |
| U-LEG-4 | `FLAG_STOPPED` readable and accurate | `T-LEG-D02` | nothing |
| U-LEG-5 | Stopped app receives no broadcasts on this Android | part of `T-LEG-D01` | PAT.5 |
| U-LEG-6 | Route/summary pairing tolerances | RF1 + `T-LGX-03` | P10a.1 |
| U-MIG-1 | Meaning of `brain` s/e/o | Read readiness source; `T-MIG-02` | P10a.2 |
| U-MIG-2 | Meaning of `ncp` | Trace widget payload; read RF1 | P10a.2 |
| U-MIG-3 | `nud` object shape | Read `AxNudge.clean`; `T-MIG-03` | P1.9, P3.7 |
| U-MIG-4 | `wtLog` cleaning rules | `T-MIG-03` | P3.11 (CF-21) |
| U-MIG-5 | Meaning of `h<n>` | Characterise `cnt()` in `plan-ui.js` | P10a.2 |
| U-MIG-6 | `axLite` relation to `v2Fx` | Source trace; loss preview; owner | P10a.4 |
| U-MIG-7 | PR-list engine location | Source trace; `T-MIG-02` | P8.4 |
| U-DAT-1 | Architecture-test tool | Decide when writing `T-PRV-05` | P3 |
| U-DAT-2 | SQLite provenance triggers | S-TRIG; `T-LGX-06` | P3.9 |
| U-APP-1 | Timers need a service under Doze | Screen-off device test | P5.4 |
| U-APP-2 | Alarm kind for reminders | Device lateness test | P9.7 |

**Steps** (device protocols §13.3)
| ID | Unverified | Method | Blocks |
|---|---|---|---|
| U-STP-01–03 | SDK extension ≥20; on-device steps appear; sideloaded grant | `D01`, `D02` | SG-BETA-06 |
| U-STP-04 | Deduplication and priority order | `D09` | SG-BETA-06 |
| U-STP-05 | Bucket/range semantics, DST | `D11` | SG-BETA-06 |
| U-STP-06 | Background read | S2h, only if OD-05 yes | P7.3 |
| U-STP-07 | Health Connect vs raw sensor | `D02` shadow | OD-03 |
| U-STP-08 | Sensor counts with no listener | S2-02 (`D04`) | OD-03 |
| U-STP-09 | Android 12/13 behaviour; unavailable state | `D08`, `D16` on device, else API 33 emulator and "not testable" | OD-10 |
| U-STP-10 | Recording API on mobile | `D15` (S2r), if allowed | OD-03 |
| U-STP-11 | Battery per path | `D13` | OD-03 |
| U-STP-12 | Cleared Health Connect data | `D12` | SG-BETA-06 |
| U-STP-13 | Continuity across reboot, Doze | `D05`, `D06` | SG-BETA-06 |
| U-STP-14 | connect-client with this toolchain | P0.2 compile | P7.2 |
| U-STP-15 | Early-hours retroactive read on AT day | `D18` | SG-AT-07, OD-06 |
| U-STP-16 | Legacy shutdown holds across reboot | `T-LEG-D01` | PAT.5 |
| U-STP-17 | Late arming stores `partial` | `D19` | SG-AT-07 |
| U-STP-18 | Fallback FGS/OEM rules and permissions | Verify docs + device when OD-03 chooses | P7.5 |
| U-STP-19 | Re-prompt after repeated denial | `D07` | P7.3 |
| U-STP-20 | Process killed on revocation | `D07` | P7.4 |
| U-STP-21 | Platform timestamps near midnight | `D11`, `D14` | SG-BETA-06 |

**Added by the second read (12 Dec 2026)**
| ID | Unverified | Method | Blocks |
|---|---|---|---|
| U-STP-22 | The app can persist the first observed continuous `READ_STEPS` grant (`device.steps.armed_since_utc`, GC-07) and it survives process death, reboot and revocation/re-grant as specified | `T-STP-U21/U22` extended; `T-STP-D18`, `T-STP-D19` on the production build | SG-AT-07 |
| U-SIGN-1 | Signing path B works end to end on the owner's computer (pinned `apksigner`, digest check, signing record) | `T-CI-07B` dry run with a throwaway key; needs U-ID-3 answered | P4.8 if OD-02 = B |
| U-SHELL-1 | Preferred-refresh-rate request: effect on the owner phone and whether to request it (V11 row 32 [U]) | P2a.4 device observation, recorded | SG-R1C |
| U-SHARE-1 | Run share image: content (route drawn or not), privacy statement, bitmap size | P6.8 design note and owner device check | SG-R1C |
| U-CNT-1 | The count-generation script is deterministic and fails on a seeded mismatch | P0.8 acceptance AC1–AC6 (§23.8) | SG-PRE |
| U-GATE-1 | Approved gate corrections remove the cycles from the integrated text | Re-run the graph check on the integrated plan; log the result | final integration |

**GPS, authority, backup**
| ID | Unverified | Method | Blocks |
|---|---|---|---|
| U-GPS-1 | fsync cost; `spool_sync_s`; T1 | S3-core, `T-GPS-02/07` | P3.11, P6.4 |
| U-GPS-2 | Spool recovery behaviour | `T-GPS-07..11` | SG-BETA-03 |
| U-GPS-3 | Restarted service reads location | S3 | P6.5 |
| U-ATX-1 | State machine and recovery | `T-ATX-01..11` | SG-BETA-03 |
| U-ATX-2 | Read automatic time/zone settings | Instrumented at P10a.5 | ATC-10 |
| U-ATX-3 | Certificate lineage; rotation | Rotated test key at P4.8 | ATX-17 |
| U-ATX-4 | 120 min, 24 h, 5 s thresholds | P1.13, S3-core | P1.13 |
| U-ATX-5 | Rehearsal isolation on production build | `T-ATX-04` on device | SG-BETA-05 |
| U-BKX-1 | Validity and gate behaviour | `T-BKX-01..10` | SG-BETA-03 |
| U-BKX-2 | Real SAF providers (rename, partial sync) | Owner device per provider used | P9.11 |
| U-BKX-3 | Layer B restore on hand install; signature dependence; quota behaviour | `T-BAK-B1..B8` | SG-AT-06 |
| U-BKX-4 | SQLite version; cloud quota | S-VAC, S-QUOTA | P3.5, SG-AT-02 |
| U-BKX-5 | Encrypted export, if chosen | round-trip and wrong-passphrase tests | SG-AT-05 |
| U-BKX-6 | Lint on missing `fullBackupContent` | First CI lint | P10a.8 |
| U-BKX-7 | Nothing transfers cross-platform (Android 16 QPR2) | QPR2 device check, else record "not testable" | SG-R1C-06 |
| U-ALL | Every proposed test and device check | Run at its phase | per phase |

**V11 Appendix 4 items that sections 1–16 do not register**
| ID | Unverified | Method | Blocks |
|---|---|---|---|
| U-V11-1 | Haze blur compiles, renders, performs | CI build, N04, S1 | P2a |
| U-V11-2 | Variant C clipping at font 1.3/2.0 | Compose layout test, phone | P2a |
| U-V11-3 | Rhythm tiles ≥48 dp, mis-tap ≤2%, gesture zones | bounds test, 70-tap protocol, both nav modes | P2b, D22 |
| U-V11-4 | Room + KSP + Robolectric on Kotlin 2.3 / API 36 | S4 CI build | P0.2, P3.1 |
| U-V11-5 | Navigation versions, predictive back | S5 | P2a.4 |
| U-V11-6 | Swipe-from-recents, `ApplicationExitInfo`, battery-saver fixes, FGS start rules | S3 | P6 |
| U-V11-7 | Wrapper jar can be produced | P0.9 | P0.9 |
| U-V11-8 | Licences: exercise images, display-font scaling | Owner or licence review | P4.1, SG-R1C |
| U-V11-9 | Older-device users exist | Owner answer | OD-10 |
