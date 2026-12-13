# Section 21 — evidence status addendum, 13 December 2026

This file adds current repository/build observations to the 12 December evidence register. It does not turn proposed tests into passed tests.

## 21.1 Current repository and workflow evidence [S]

| Evidence ID | Check | Result | What it proves / does not prove |
|---|---|---|---|
| EV-13 | Live GitHub `main` inspected on 13 Dec 2026. | Head `5bc619056b6789d5b54dca19c010c14354017428`; commit message `Apply update.zip (14 files changed) [skip ci]`. | Confirms the 13 Dec documentation update package was applied. This is the repository baseline for this reconciliation pass. |
| EV-14 | Apply-update workflow run #30. | Success on 13 Dec 2026. | Confirms update ZIP extraction/commit completed. It does not run Gradle itself or prove app behaviour. |
| EV-15 | Build debug APK workflow run #36 on `5bc619056b6789d5b54dca19c010c14354017428`. | Success on 13 Dec 2026. Build, key/secret guard, APK inspection and artifact upload completed. | Confirms the current debug prototype compiles and passes the workflow's declared checks. The workflow checks `com.aeruno.nativeprototype` and `minSdk 31`; it does not validate the future production ID, production key, device behaviour or product features. |

Links: [commit EV-13](https://github.com/opkillerbg-dev/Aeruno-Native-beta/commit/5bc619056b6789d5b54dca19c010c14354017428) · [Apply update #30](https://github.com/opkillerbg-dev/Aeruno-Native-beta/actions/runs/49096340877) · [Debug build #36](https://github.com/opkillerbg-dev/Aeruno-Native-beta/actions/runs/49096354122).

## 21.2 Stage 1 documentation commit [S]

| Evidence ID | Check | Result | What it proves / does not prove |
|---|---|---|---|
| EV-16 | Stage 1 documentation-only commit applied to `main`. | Commit `6b704005819487670747b336fae38475ca8c833c`, message `docs: consolidate AERUNO v1.2 canonical review plan`; 13 documentation paths changed. | Confirms the canonical draft and aligned documentation were committed. It does not validate dependency/reference checks, a build, phone behaviour or any product feature. Build #36 predates this commit. |

Link: [Stage 1 documentation commit](https://github.com/opkillerbg-dev/Aeruno-Native-beta/commit/6b704005819487670747b336fae38475ca8c833c).




## 21.3 Stage 1 static plan validation [S]

| Evidence ID | Check | Result | What it proves / limitations |
|---|---|---|---|
| EV-17 | Static task graph and cross-reference pass over the detailed v1.2 source plus the approved GC corrections. | 145 task rows parsed. Task-Needs graph: 146 nodes / 202 edges / 0 cycles. As-written gate edges: 148 nodes / 209 edges / 3 cycles (G-AT/SG-AT loop, PAT.0/G-AT loop, P7.9/P10a.5 loop). Applying approved GC-01/02/03/11/15/17 corrections: 149 nodes / 211 edges / 0 cycles. | Confirms the known three source-text cycles are removed by the approved correction set. This is a static graph check, not execution of tasks or gates. |
| EV-17a | Requirement/task/data-key cross-reference pass. | 282 requirement/gate IDs table-defined; 145 task IDs table-defined; no task IDs cited-but-undefined; feature-ledger references to K01–K40, UK01–UK09 and AL01–AL21 have no unmatched IDs. One apparent `BKX-2` match is a regex false positive from the separate unverified-register ID `U-BKX-2`, not a standalone missing requirement. | Confirms the checked references under the recorded parser rules. The test-ID scanner found 143 distinct mentions and 99 explicit table-row definitions; the other mentions occur in prose/ranges or formats not counted by that row matcher, so this is not a full test-catalog audit. |
| EV-17b | Feature ledger disposition count. | 34 rows: 23 R1 / 7 LATER / 4 DROP. L28 is an R1 row whose Glass Studio subfeature is dropped; the subfeature is not counted as a fifth DROP row. | Confirms row-level disposition count only. Permanent deterministic count generator remains P0.8. |

This temporary static validation is recorded to inform review. It does not replace the permanent count-generation tool (P0.8) or an independent plan review.

## 21.4 Prior static review evidence retained

- EV-10: second full read of the 12 Dec §6–§15 text. This was a document review, not a build or device test.
- EV-11: static dependency-graph check on the 12 Dec text found three cycles as written and none under proposed GC-01/GC-02 edges. This is the pre-integration static result, not a rerun on this final amendment set.
- EV-12: static reference check on the 12 Dec plan. It is not a test of updated counts or actual application behaviour.
- 16 Legacy Node tests passed in the earlier reported scratch-copy run (EV-06); this is not the Legacy CI run and not a Native test.

## 21.5 Current open evidence register

| ID / area | Evidence still required | Blocks / informs |
|---|---|---|
| U-ID-1 / OD-01 | Owner selects exact production application ID; confirm it differs from both Legacy IDs and has no `prototype`/`beta`. | P4.8, real-data build |
| U-SIGN-A | T-CI-ENV-01..03 end-to-end proof of the approval-required GitHub Environment, offline key custody and release signing. | P4.8 / production signing |
| U-N04 | Owner phone check for N04; record GO/NO-GO or explicit waiver. | P0.7, SG-PRE |
| U-S1 | S1 performance comparison using the agreed method/device; N05 is replaced by this comparison. | Native UI/performance gate |
| U-QUOTA | Effective Android Auto Backup transport allowance and actual complete Layer B payload on the relevant device/Android path. | S-QUOTA, backup decision/implementation |
| U-STEP | Health Connect availability/read continuity, Android 12/13 behaviour, step deduplication and fallback candidates on the owner phone. | OD-03, OD-10, step source implementation |
| U-ARM | Persistence of DL-16 observed step-access start and separate STAGE probe across process death, reboot, revoke/regrant and restore. | GC-07, SG-AT-07 |
| U-GPS | Durable spool, recovery, backup barrier, signal-gap bridge classification and screen-off phone behaviour. | GPS implementation and acceptance |
| U-BACKUP | Layer A validity/restore; Layer B quota, restore and incompleteness reporting; SAF provider behaviour. | SG-BETA / SG-AT |
| U-MIG | RF1 preview, 70 K/UK/AL dispositions, recovery reads, programme attribution if triggered. | G-DISP/G-RECOV, R-ATTR, SG-AT |
| U-PLAN | Manage Plan V05.2.1 revised to approved Plan semantics and reviewed. | D12, P4.5 |
| U-THEME | Old Money Light implementation/phone review and proof that the theme-role architecture supports later light/dark variants. | P2a / Release 1 |
| U-CI-DELETE | `DELETE.txt` path, protected-path refusal and update-archive tests. | OD-07, P0.4 |
| U-GRAPH / U-COUNTS | Re-run graph/reference checks after the section text is integrated; generate final counts once P0.8 script exists. | SG-PRE and A-01 review |
| U-OBS | 14 consecutive days of Native-only usage after the cutover point. | OD-11, SG-CUT |

## 21.6 Evidence boundaries

- The current debug APK still uses `com.aeruno.nativeprototype` and `minSdk 31`. It is not a production-ID or production-signed build.
- Build #35 does not verify that the owner installed or used the APK on a phone.
- No Android Auto Backup quota/restore, Health Connect, GPS, migration, step continuity, or Authority Transfer test is claimed as passed here.
- No production signing key was created, uploaded or used in this documentation package.
- The 14-day Native-only observation has not happened; it is a future cutover requirement.
