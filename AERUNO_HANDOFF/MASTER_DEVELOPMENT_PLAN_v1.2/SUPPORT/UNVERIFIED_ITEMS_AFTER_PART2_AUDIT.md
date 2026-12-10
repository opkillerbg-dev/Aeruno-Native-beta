# Remaining evidence gaps after the Part 2 audit pass

**Date:** 6 Dec 2026. Every item below is **unverified** [U]. Nothing here is marked passed, and no proposed test was run. Where a source fact was checked, it is in the corrected Part 2 or the disposition matrix as [V], and where I executed anything it is tagged [S] there (static analysis only: Python 3 and Node 22.23.5 on scratch copies of the pinned snapshot; no repository script or workflow, build, device or network).

| ID | What is not verified | How it is settled | Phase or gate it blocks |
|---|---|---|---|
| **Source and provenance** | | | |
| U-SRC-1 | Live GitHub `main` still equals the pinned commit `f96535a…` (no network or GitHub access in this pass; the claim is from file 10 of the handoff pack) | Compare `main` to the commit on GitHub at integration; label any newer evidence separately | Integration; P0 start |
| U-SRC-2 | The pinned archive `Aeruno-Native-beta-f96535…zip` (SHA-256 `6403d22d…e595`) has the same content as the `__12_/__13_` archives (`93c08857…`) cited by Part 1 and V12P | Per-file SHA-256 manifest of all 667 entries on both, or a tree hash from GitHub | Integration |
| U-SRC-3 | Part 1's claim that all 16 Legacy test files pass (author's own run) was not re-run here; Legacy CI runs only `store.test.js` on Node 20 | Run in the `oracle-diff` job on the pinned Node version (CI-18) | P0.11, P10a.2 |
| **Census** | | | |
| U-CEN-1 | `legacy-census-diff` does not exist as a CI job; the census was a prototype script run once on scratch copies | Build `tools/census/legacy_census.mjs` and the job (P0.11, LGX-02) | P1.8, P1.9 |
| U-CEN-2 | Constant resolution is per file: `?KEY2`, `?LK`, `?RK`, `?OLDK`, `?k` were resolved by reading the source, not by the script | Cross-file constant propagation in the real tool, or reviewed allow-list | P0.11 |
| U-CEN-3 | The owner's real export (RF1) may contain keys the source census cannot predict (unknown keys, future versions) | P3.12 parser-only dry run on RF1; unknown keys go to `import_meta` (SET-08) | P10a.1 |
| **Legacy device facts** | | | |
| U-LEG-1 | Application ID actually installed on the owner phone (source says CI default `com.arya.fit3`, overridable) | `adb shell pm list packages` once; non-blocking | Optional ATX-18 only |
| U-LEG-2 | `run-as` works on the installed Legacy APK (likely debuggable because built with `assembleDebug`) and can read SharedPreferences and the WebView LevelDB | S-RECOV on the owner phone, read-only | P10a.4 (RECOVERY options), G-DISP |
| U-LEG-3 | Revoking Physical activity and Notifications plus Force stop stops Legacy's step service, alarms and boot relaunch, and survives a reboot (`T-LEG-D01`); the observation commands detect the service while it runs (positive control) | Owner device protocol, logs in `docs/log/` | P10a.12, SG-AT-12, PAT.5, SG-NB-06 |
| U-LEG-4 | `ApplicationInfo.FLAG_STOPPED` is readable for the Legacy package through `<queries>` and is accurate (`T-LEG-D02`) | Owner device test; optional feature | Nothing blocks |
| U-LEG-5 | Android stopped-state behaviour (no broadcasts to a force-stopped app) holds on the owner's Android version | Part of `T-LEG-D01` | PAT.5 |
| U-LEG-6 | Route and summary pairing tolerances (5 minutes after the last point, duration within 20%) fit real runs | RF1 dry run and fixtures `T-LGX-03` | P10a.1 |
| **Steps** | | | |
| U-STP-01 to U-STP-14 | Health Connect, permission, sensor and Recording API behaviours listed in Part 2 12.2.14 (all [U] in the draft) | `T-STP-D01..D17` on the owner phone, log in `docs/log/` | P7.10, SG-BETA-06 |
| U-STP-15 | Health Connect holds the early-hours steps of the transfer day when the permission was granted before the cutoff (retroactive time-range read) | `T-STP-D18` | SG-AT-07, OD-06 |
| U-STP-16 | The Legacy shutdown procedure holds across reboot | `T-LEG-D01` | SG-AT-12, PAT.5 |
| U-STP-17 | Late arming stores `partial` with the right uncovered interval on the device (`T-STP-D19`) | Owner device | SG-AT-07 |
| **GPS and spool** | | | |
| U-GPS-1 | fsync interval and spool write cost on the owner phone; value of `spool_sync_s` and whether T1 (10 s candidate) holds | S3-core, then `T-GPS-02`, `T-GPS-07` | P3.11, P6.4 |
| U-GPS-2 | `T-GPS-07..T-GPS-11` (barrier kill, torn tail, idempotent replay, active-run block, spool vs DL-10) | Instrumented and unit tests, then device | P6.4, P6.5, SG-BETA-03 |
| **Authority Transfer** | | | |
| U-ATX-1 | `T-ATX-01..T-ATX-11` (state machine, invariants, immutability, rehearsal isolation, post-commit resume, routes loss, rollover abort, active-run block, restore matrix, WAL swap, dry-run preflight) | Unit and instrumented tests | P1.13, P10a.5, SG-BETA-03, SG-AT-02 |
| U-ATX-2 | The app can read automatic time and zone settings (`Settings.Global`) on the target Android versions | Instrumented test at P10a.5 | ATC-10 |
| U-ATX-3 | `SigningInfo.getSigningCertificateHistory()` (lineage) is available and behaves as assumed | Check at P4.8 with a rotated test key | IDN-13, ATX-17 |
| U-ATX-4 | Thresholds: 120-minute dead interval, 24-hour arming lead, 5-second drain; chosen as candidates | Confirm at P1.13 and S3-core | P1.13 |
| U-ATX-5 | Rehearsal store isolation on a production-signed install (`T-ATX-04`) including the SQLite CHECK and insert guard on the primary `authority` table | Device run of the rehearsal at P10a.11 | SG-BETA-05 |
| **Backup and privacy** | | | |
| U-BKX-1 | `T-BKX-01..T-BKX-10` (truncation, provider without rename, retention, cleanup, manual kill, scheduled refusal, deferral, shedding, destructive guard, SQLite probe) | Unit, instrumented (fake `DocumentsProvider`) and device | P3.6, P9.11, P9.12, SG-BETA-03 |
| U-BKX-2 | Behaviour of real SAF providers (local storage, Drive, Samsung or other) for `FLAG_SUPPORTS_RENAME`, returned URIs, and partial-file sync | Owner device with each provider the owner will use | P9.11 |
| U-BKX-3 | `T-BAK-A1..A11` and `T-BAK-B1..B8` (Layer B restore on the real install method, quota, device-to-device, signature dependence) | P10a.9 on the Zone-4-signed build, store without AUTHORITATIVE data | SG-AT-06 |
| U-BKX-4 | S-QUOTA (Auto Backup size budget) and S-VAC (`sqlite_version()` on the phone and emulators; `VACUUM INTO` needs 3.27.0 or later) | Spikes | P3.5, P10a.8, SG-AT-02 |
| U-BKX-5 | If D-ENC chooses encryption: passphrase export round trip and failure behaviour | P9.12 tests | SG-AT-05 (if chosen) |
| **CI and identity** | | | |
| U-CI-1 | Nothing in section 11 exists yet: `T-CI-01..T-CI-11`, `T-CI-ENV-01..03`, the branch restriction, protected paths in both zones, dependency verification, Zone 4 approval page | P0.4, P0.9, P0.10 on a throwaway branch | SG-PRE |
| U-CI-2 | GitHub Environment with required reviewers is available on this repository (`T-CI-ENV-01`) | Owner and engineer, P0.9 | OD-08, P4.8 |
| U-ID-1 | `T-IDN-01..T-IDN-06` (package assertions per build type, certificate check on the production build, allow-list) | CI and device | P4.8, SG-BETA-02 |
| **Everything else** | | | |
| U-ALL | Every test and device check in Part 2, new or old, is proposed and unrun. No Android build, Gradle task, CI run, unit or instrumented test, device check, backup or restore, GPS or step recovery was executed in this pass | Executed by the owner or CI at the phase named | per phase |

**What I did execute [S], for the record:** hashes of the pinned archive and of the handoff manifest; `git hash-object` on six fingerprinted files; row counts of the Part 1 registers; a regex scan and an AST scan (Node's bundled acorn 8.16.0, 74 script sources, 0 parse failures) of the Legacy web code; a Python check of the corrected Part 2 (task table, references, test IDs, phase graph) whose results are in the 6 Dec corrected Part 2 audit-correction appendix (historical check record). Those results show internal consistency of the document only; they say nothing about whether the plan works on a device.
