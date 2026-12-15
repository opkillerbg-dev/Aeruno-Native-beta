# Engineering decision log

This log records engineering choices and evidence under the owner-frozen v1.2 plan. It does not replace owner decisions or close OPEN items. Every change must retain its task/gate ID, evidence and untested items.

## 13 December 2026 — M0 start

- **A-01:** Owner explicitly approved and froze the complete v1.2 plan. See `docs/log/2026-12-13_A01-owner-approval.md`. M0 is authorized; SG-PRE remains the gate before P1.
- **P0.1:** Live main HEAD and baseline comparison are recorded in `docs/CURRENT_STATE.md`. The repository is public; default branch is main; secret scanning and push protection are enabled; repository secret list is empty and `ARYA_PAT` is absent as a repository secret.
- **D23:** Room is the source of truth for portable app data and portable settings; DataStore is limited to device-local preferences/state. Portable settings belong in the AERUNO-managed export/round-trip path.
- **D24:** After verified Authority Transfer, Native is the sole system of record. Legacy remains frozen and read-only; no dual-writing or routine re-imports.
- **D25:** Legacy retirement is a distinct later stage after cutover acceptance, two verified archives, field dispositions, restore checks and owner approval.
- **D26:** Retain both AERUNO-managed backups and Android Auto Backup, with their distinct coverage, privacy and completeness constraints.
- **OD-02 / signing:** Option A remains selected: offline permanent key, two independent encrypted copies, owner-approved GitHub Environment. No key or signing secret is created in this M0 work.

## 15 December 2026 — live M0 checkpoint

- **Main baseline:** last reviewed main HEAD before the P0.6 work branch is `30ad7db159ef05b13cf45f2e241e582d863ba02e`.
- **Build debug APK #57:** all four configured jobs passed. Unit job logs show 16 CI/security/isolation tests, 18 updater adversarial tests, five count-generator tests, plan count check and Gradle app/domain test tasks all green. Build job produced debug, spike, release-placeholder and step-writer APKs; package/permission/isolation checks passed. Deprecated API guard and parse-only Legacy census passed.
- **P0.4:** the two-zone preflight/apply workflow and bytes-only apply script are present; 18 adversarial tests pass. The full workflow-level preflight-to-apply path has not yet been exercised, so P0.4 end-to-end evidence remains open.
- **P0.5:** diagnostic APKs build and isolation passes. Owner phone checks remain untested.
- **P0.6:** T-LGX-10 and the complete Build debug APK suite pass on review branch `31cd4833a402a1d2dbeab652d90b110c3baf168a` (run #61). The branch is ready for review; keep main's P0.6 status pending until merge.
- **P0.7:** N04 owner phone GO/NO-GO or a dated waiver is required. S1 remains a later phone performance comparison.
- **P0.8:** deterministic count generator and five tests pass; the current count check runs in CI. Run #57 printed 34 feature rows (23 R1 / 7 LATER / 4 DROP), 145 tasks, 260 table-defined requirement IDs, 116 test IDs and 96 open U items. The generated report files were written on the runner and were not committed or uploaded by run #57.
- **P0.9:** Environment secret-isolation test passed. The required-reviewer/public-repository job is still waiting for owner approval; Option A is not yet validated end-to-end.
- **P0.10 / P0.11:** workflow permission/deprecated API guards and the static Legacy census pass in run #57.
- **P0.6 branch verification (run #61):** all four jobs passed. The unit job reports 21 CI guard tests (including the five T-LGX-10 cases), 18 updater adversarial tests, five count-generator tests, the count consistency check, and successful `:app:testDebugUnitTest` / `:domain:test`. Debug APK job built all variants, passed package/permission/spike-isolation inspection, and uploaded debug and P0.5 APK artifacts. Deprecated-fit guard and parse-only Legacy census passed.
- **Gate:** SG-PRE has not passed. P1 remains blocked. This checkpoint does not close any owner-controlled or device-only item.

## Open owner/evidence items retained

OD-01 production application ID; OD-03 fallback step-source decision after phone evidence; OD-12 scheduled-export policy (scheduled export stays off); G-USE; G-DISP/G-RECOV; G-AT; G-RET; R-ATTR if triggered; D-D2D if needed; P0.7 N04 phone result/dated waiver; P0.9 Environment approval tests; phone-only steps/GPS/backup/performance tests. This log does not resolve them.
