# Change log: integrated sections 1–4 and Part 1 sections 5–9 (7 Dec 2026)

**Scope.** Documentation only. No application code, Legacy, Gradle, CI or GitHub was touched. Sources: the 3 Dec 2026 originals (kept unchanged in `HISTORICAL/`, hashes in `SHA256SUMS.txt`), `PART1_INTEGRATION_NOTES_APPLIED_2026-12-07.md`, and the edits that Part 2 and Part 1's own hand-off block (H5) queued. Part 2 had not been rewritten as of this 7 Dec log entry; its 10 Dec cleanup is recorded in the follow-up below. Evidence tags as in the plan; [S] below means a static check I ran on the documents (Python 3 and `grep`, 7 Dec 2026), not a build or device test.

**Preserved unchanged:** D23 to D26, O1 to O7, Path A, one global Authority Transfer, Legacy frozen then retired (D25 separate stage), both backup layers, Room for portable data and DataStore for device-local state, Release 1 scope, and the 34-row ledger (it lives in V11 Appendix 3 and `AERUNO_HANDOFF/FEATURE_INVENTORY.md`; sections 1 to 9 cite only L1 to L34; the data mapping of all 34 rows is Part 2 LGX-11). Engineering proposals stay [I], decisions [O], open items [OPEN]; no open decision was closed.

## 1. What changed

### Sections 1–4
| Where | Change | Source |
|---|---|---|
| Header | Integrated-edition note; namespace sentence (decision IDs `D`/`O` vs audit `AUD-`) | N-NS-1 |
| 1 diagram, Authority Transfer lines | Same-day, immutable authority, post-commit tasks, rehearsal store; `at_attempt`, `at_post_commit` in `aeruno.db` | AUD-D1 to D5, Part 2 12.3 |
| 1 "blocked on the owner" | G-RECOV as sub-decision; OD-01 to OD-12 and the split of V11 D6 pointed to; none decided | Part 2 front matter |
| 2 | "Frozen" means read-only reference, not a stopped Android service | N-S1, AUD-D6 |
| 3 snapshot paragraph | Pinned commit, pinned archive SHA-256, "equal content" kept as [U] (U-SRC-1, U-SRC-2) | N-NS-2 |
| 3 facts | `Brass` correction; apply-update has no branch filter and no protected paths; delete-files protects Legacy; Environments sources dated; file counts and Legacy tests marked as the author's run (U-SRC-3); secrets and generator [U] now carry methods | N-S3-2, AUD-E4 |
| 3 conflict table | Row 8 widened (AGENTS §3.3 to §3.5, START_HERE, Path A line 81); new rows 13 to 19 (v2 key, streak location, Legacy app ID, quota, option C, Recording API, `rsum.t`) | N-S3-1, AUD-C1, C2, Part 2 |
| 4 | Module and tooling rows: steps rules, AT state machine, spool, privacy gate, arming check, census, fixtures | N-S4, Part 2 |

### Part 1
| Section | Change | Source |
|---|---|---|
| Header, evidence basis, conventions | Names, pinned archive, registers UK01–UK09 and AL01–AL21, new ID families ATX/BKX/LGX, namespace rule; A5 resolved at source; A8, A9 added | N-NS-1, N-NS-2, AUD-C2 |
| 5.1, 5.3 to 5.7 | SET-12; `setting(id, key UNIQUE)` with deterministic ID; `import_meta` as infrastructure; K31, K32, K39 corrected; UK06 corrected, UK07 to UK09 added; census statement; NS-02 gate, NS-07, NS-08; DL-06, DL-10 reworded; DL-13 to DL-15; ranges NS-01 to NS-08, DL-01 to DL-15 | P1-REG-5, P1-SCH, P1-REG, AUD-C4, C7 |
| 5.9, 5.11 | Infrastructure tables classified; T-SET-08 covers UK01–UK09 | AUD-C7 |
| 6.1 to 6.3 | New tables and stores; DAT-06, DAT-07; PRV-03 exception; plan-key rule (`p0` fact, hash fallback); IDs for run, rep_history, weight_log, setting, import_meta; PRV-14 | P1-ID, P1-SCH, AUD-C5, C6 |
| 6.4, 6.5, 6.8 | Route re-attach not repair; `undatable_late` class; REHEARSAL importer mode distinguished; T-PRV-01, T-PRV-05 reworded | P1-6.4, P1-6.5 |
| 7.1 to 7.4 | ATR-04 "empty" defined; ATR-12 to ATR-14; `authority` immutable, `transfer_id` at STAGE, `step_baseline` frozen before commit; `at_attempt`, `at_post_commit`; run, steps, logs and cutoff rules (same-day, zone, rows before C); ATC-04, 09, 10, 11, 12, 13 reworded, ATC-14 added | P1-AT, AUD-D1 to D5 |
| 7.5 | Procedure replaced by the Part 2 ATX-08 sequence (preflight, same-day, STAGE, VERIFY, COMMIT, post-commit tasks, Legacy shutdown); no capture after the commit | AUD-D1 to D3, D5, D6 |
| 7.6 to 7.9 | `undatable_late` row; three restore-matrix rows and the verifies-versus-attests table; container and swap steps (validity, certificate, WAL and SHM); 7.8 wording by phase; rehearsal replaced by a REHEARSAL-mode transfer into a separate store; acceptance and risks | P1-LATE, P1-RST, P1-RH, AUD-D2, D6, D7 |
| 8.1 to 8.7 | MIG-03, MIG-04, MIG-12; M07 to M13, M18, M20, M22, M24, M26; ledger pointer; AL01, AL03, AL07, AL12, AL14, AL16, AL17 revised, AL19 to AL21 added; readiness and weekly inputs and a fixed oracle date; P10b catalogue; F05, F13; S-RECOV scope; S-REAL; T-MIG-04, T-MIG-07; acceptance count generated | P1-REG, P1-RTE, P1-PAR, P1-LED, P1-MISC, AUD-C3 to C10 |
| 9.1 to 9.10 | BAK-05 validity contract, BAK-11; spool replaces memory buffer; manifest fields and `COMPLETE.json`; manual and scheduled write protocols, policy gate, cleanup; shedding dependency on Layer A; step-total privacy; destructive-test rule; D-ENC timing; acceptance | P1-GPS, P1-BAK, P1-PRIV, P1-LB, AUD-D4, E1 to E5, F5, F6 |
| Hand-off block | Replaced by a short "Integration status" block (applied edits, what Part 3 carries, owner items, counts); marked temporary | Part 1 H1 to H6 |

## 2. Judgement calls to review
1. **Same-day cutoff replaces the former default "the day after the export"** (7.3, ATR-14). It follows Part 2 ATX-06 and is an engineering proposal [I]; a cross-midnight transfer is not offered and would reopen OD-06 option (c).
2. **ATC-12 split in two**: before the commit only "no run, no data entry after export"; "background tracking stopped" moves to PAT.5 after the commit, so an aborted attempt leaves Legacy usable (Part 2 ATX-13).
3. **Plan-relative logs** become `undatable_late` in every later import; only the AT baseline imports them (ATX-10). This is stricter than the old "classified by programme date" wording.
4. **DL-13 and DL-14** carry only the names Part 2 gave them (`device.steps.source_state`, `device.steps.last_aggregate_at`); their exact content belongs to Part 2 12.2.
5. The Part 1 hand-off block was **rewritten, not deleted**; delete it at final integration.

## 3. Part 2 follow-ups (Part 2 not modified)
- Its "queued P1 edit" markers (GPS-11, ATX-02, ATX-06a, BKX-05, LGX-xx and others) were satisfied by this integration; the markers were removed from the clean Part 2 on 10 Dec 2026.
- Its temporary completion-report appendix still lists "NS-01 to NS-07" and "DL-01 to DL-14"; the integrated Part 1 has NS-01 to NS-08 and DL-01 to DL-15. Deleting the appendix resolves it.
- No other contradiction with Part 2 was found by the checks below.

## 4. Verification [S] (document consistency only; no build, CI or device test)
- Section references: **0 unresolved** in sections 1–4 and in Part 1 (every `section N`, `P1 N.N` and `(N.N)` resolves to a heading in sections 1–16). References to sections 17 to 23 (3 in Part 1, 5 in sections 1–4) point to Part 3, which is not started. Part 2's two hits on "3.3" are the file `AGENTS.md` section, not a plan section.
- Identifiers: K 40, UK 9, M 26, AL 21 rows defined; every `SET`, `DAT`, `PRV`, `REP`, `ATR`, `ATC`, `MIG`, `BAK`, `NS`, `DL`, `K`, `UK`, `AL`, `M`, `F` and `S-` ID referenced in sections 1–16 is defined (two notation hits reviewed by hand: the combined row `DL-04, DL-05`, and register ID `U-BKX-2`); every Part 2 task, gate, OD and requirement ID cited in sections 1–9 exists in Part 2; every test ID referenced is defined.
- Contracts that agree across sections 1–16 (checked by script or by side-by-side reading): the seven post-commit tasks (Part 1 7.2, 7.5 and Part 2 ATX-02b are the same set); the nine infrastructure tables (6.1, T-PRV-05 and Part 2 LGX-09); NS-01 to NS-08 and DL-01 to DL-15 (5.4, 5.7, Part 2 P1.8); `authority` immutability (ATR-12, 7.2, STP-22); rehearsal isolation (ATR-13, 7.9, ATX-03); scheduled export gate (SET-12, NS-02, NS-08, BAK-11, ATC-09, 7.5 step 8, BKX-05); spool (DAT-07, DL-10, 9.2, T-BAK-A11, GPS-09 to GPS-14); validity contract (BAK-05, 9.4, BKX-01 to BKX-04); register size 70 (5.6, 8.3, 8.7, H3, SG-AT-03).
- Stale-phrase scan over sections 1–16: remaining hits are intentional (a negation such as "no 'exactly 520 points' detector", the importer's REHEARSAL mode, history-explaining sentences in Part 2 and its queued-edit markers). Phrases such as "created at commit", "append-only after commit", "memory buffer", "no writer found", "complete rehearsal of steps", "day after the export", "UK01–UK06" and "AL01–AL18" survive only inside Part 2's explanations of what was replaced.
- Every `[U]` in sections 1–9 now names the test, spike or owner action that settles it (four lines lacked one and were fixed); the register is below.

## 5. Remaining [U] and how each is settled
| ID | Not verified | Method | Blocks |
|---|---|---|---|
| U-SRC-1 | Live `main` still equals commit `f96535a…` | Diff on GitHub at P0.1 | P0.1 |
| U-SRC-2 | `__13_` archive content equals the pinned archive | Per-file SHA-256 manifest of 667 entries on both | Integration |
| U-SRC-3 | Legacy tests 16 of 16 pass | CI `oracle-diff` on the pinned Node version (Part 2 CI-18) | P10a.2 |
| U-BKX-2 | Real SAF providers' rename behaviour | `T-BKX-02` and the owner's providers | P9.11 |
| Phone ID | Installed Legacy application ID | `adb shell pm list packages` (S-RECOV, non-blocking) | none |
| Secrets, generator | Whether `ARYA_PAT` exists in the native repo; the owner's ZIP generator | Owner reads the secrets list (P0.9); P0.4 removes the dependency | none |
| Environments | Repo public; environment pauses a job | `T-CI-ENV-01` to `03` | P0.9, OD-08 |
| K09, AL12, `brain` s/e/o, `h<n>`, nudges shape | Meaning of keys not traced | Code reading and `T-MIG-02`, `T-MIG-03`, `T-MIG-04`, P10a.2 to P10a.4 | SG-AT-02 |
| `cleanLog` rules, PR list engine location | Clamp rules, where PR lists live | `T-MIG-03`, `T-MIG-02` | P10a.2 |
| S-TRIG | Triggers on device, survive migration and restore swap | Spike S-TRIG and `T-LGX-06` | P3, SG-BETA-03 |
| S-VAC, S-QUOTA | SQLite version on the phone; Auto Backup quota | Spikes (`SELECT sqlite_version()`; size test) | P3.5, P10a.8 |
| Layer B | Restore without Play, certificate dependence, device-to-device | `T-BAK-B1` to `B8` on the Zone-4-signed build | SG-AT-06 |
| Test infrastructure | Emulator or CI instrumented runs | Spike S4 | P3 |
| Lint | Missing `fullBackupContent` behaviour | First CI lint run | P0 |
| Konsist or scan | Architecture test tool choice | Decided when `T-PRV-05` is written | P3 |
| Steps, GPS, Legacy services, privacy, signing | All device and CI items of Part 2 | `UNVERIFIED_ITEMS_AFTER_PART2_AUDIT.md` | per phase |
| Whole plan | No Android build, CI run, test or device check has been executed for any of it | Executed at the phase named | per phase |


## Follow-up cleanup — 10 Dec 2026

The audit-corrected Part 2 was cleaned for integration without changing its owner decisions or substantive requirements. The obsolete resume record, temporary completion report and temporary Appendix AC were removed from the clean Part 2 file; the audit disposition matrix, original audit findings, test/evidence gap register and Legacy census report remain as separate SUPPORT records. Its pre-audit explanation of the former AT baseline/rehearsal contradictions was rewritten to describe the corrected contract now shared with integrated Part 1. Remaining use of “queued” in Part 2 refers only to genuine future work (for example route re-attachment in P10b.3), not an unapplied Part 1 edit.

The Part 1 H1–H5 block remains as a clearly labelled temporary integration-status record until Part 3 and final integration are complete. References to Part 2 edits in that block now say “integration amendments applied”, not “queued edits”. The combined sections 1–16 reading copy was regenerated from the cleaned part files.

No application code, Legacy reference, Gradle file, Android manifest, CI workflow or GitHub repository content was changed by this documentation package. No Android build, CI workflow, app test or owner-device test was run.
