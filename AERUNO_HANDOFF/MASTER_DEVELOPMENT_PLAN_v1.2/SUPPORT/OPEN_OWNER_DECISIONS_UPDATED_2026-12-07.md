# Open owner decisions: updated 7 Dec 2026 (after integration of sections 1–9)

**Status.** Supersedes `CLAUDE2_OPEN_OWNER_DECISIONS_AFTER_PART2_AUDIT.md`. **No decision was made by the integration**; nothing was added or removed from the list of genuine decisions. What changed: each item now points to where it appears in the integrated text, A5 (Legacy ID) is shown as resolved at source level (not an owner question), and two lists were added (defaults, and items that are not owner decisions). The recommendations are engineering proposals [I].

**Where each decision lives.** Sections 1–4: "What is genuinely blocked on the owner". Part 1: gates G-PRIV (9.3), G-DISP and G-RECOV (8.3, H3), R-ATTR (7.3, 8.2), D-ENC (9.9), OD-06 (7.3), OD-12 (NS-08, SET-12, ATC-09, 9.9). Part 2: front-matter OD table and section 16 gates. Section 19 (Part 3, not started) will hold the final decision table.

**Date:** 6 Dec 2026. These are the decisions only the owner can make. **None was made in this pass.** Recommendations are engineering proposals [I] and are marked as such; the latest safe point is the phase or gate that cannot close without the answer. Questions that evidence or engineering can settle (the Legacy application ID, rehearsal design, ordering of the transfer, SAF file validity, SQLite version, route pairing, key census) are **not** listed here; they are in `UNVERIFIED_ITEMS_AFTER_PART2_AUDIT.md` or already resolved in the corrected Part 2.

Unchanged owner decisions that stand: D23 to D26, Path A (Kotlin and Jetpack Compose), one global Authority Transfer, Legacy frozen and read-only until retirement, both backup layers, Room as the portable store and DataStore for device-local preferences, the 34-row feature inventory, and Release 1 scope.

## A. Identity and signing

**OD-01 Production application ID (G-ID).** *Question:* which reverse-DNS application ID will Native use for the life of the product? *Options:* an ID the owner controls (a domain or a stable personal namespace). Not a Legacy ID (`com.arya.fit3` is Legacy's CI default, `com.arya.fit` its code namespace [V]); not `com.aeruno.nativeprototype`. *Recommendation [I]:* choose a stable ID the owner controls and avoid the word prototype. *Consequence:* the first build that holds real data cannot change the ID without losing installed data; a later ID change is the key-loss contingency path (ATX-17). *Latest safe point:* before P4.8.

**OD-02 Signing-key custody (G-KEY).** *Question:* where is the production key generated and kept? *Options:* (A) generated offline, two encrypted offline copies, signing only in an approval-gated GitHub Environment; (B) a fallback if the environment cannot be used (Part 2 10.3). *Recommendation [I]:* A. *Consequence:* lost key means a new application ID and a restore from a Layer A export; a leaked key means anyone can ship updates the phone accepts. *Latest safe point:* before P4.8, and before any production-ID rehearsal (IDN-12).

**OD-08 Approval-gated signing environment.** *Question:* will the owner act as the required reviewer of a GitHub Environment for signing? *Recommendation [I]:* yes, once `T-CI-ENV-01` passes on this repository. The owner cannot review code, so the approval page prints the commit, build-affecting paths and the unsigned APK hash (CI-19); the owner approves what that page shows. *Latest safe point:* P0.9.

**OD-07 `DELETE.txt` in update ZIPs.** *Question:* may a ZIP delete files, within the protected-path list (which includes `AERUNO_HANDOFF/legacy-reference/**`)? *Recommendation [I]:* yes, bytes-only, never for protected paths. *Latest safe point:* P0.4.

## B. Steps

**OD-03 Step fallback source (Android 13 and lower, or Health Connect unavailable).** *Options:* none (Health Connect only); the hardware step sensor; the Recording API (needs Google Play services). *Recommendation [I]:* build Health Connect first; decide after the S2 spikes on the owner phone. *Consequence:* a sensor fallback brings back the boot-relative baseline problem for the transfer day (STP-24). *Latest safe point:* after S2.

**OD-04 How steps are labelled.** *Question:* how to label totals that include other apps and devices. *Recommendation [I]:* show the source on Today and in history detail ("phone and connected apps"). *Latest safe point:* P7.7.

**OD-05 Health Connect background read.** *Question:* request background read so the goal alert can fire while the app is closed? *Recommendation [I]:* no at first (least privilege); revisit after P7. *Latest safe point:* P7.3.

**OD-06 AT-day step policy (reframed by this pass).** *Plain question:* on the day of the Authority Transfer, how should the step total be counted? *Options:* (a) the day is a **full day** read from the Native source from midnight (Health Connect can be read back over a time range), Legacy's partial value for that date ignored; (b) the day is **partial**, counted only from the moment Native was armed, and labelled so; (c) a **composite** day (Legacy's part plus Native's part), which breaks the rule that each day has exactly one source (STP-05) and is not designed. *Recommendation [I]:* (a) when the step permission was granted before the transfer day began, otherwise (b); the wizard computes and shows which applies, and the owner can correct a day by hand later. *Consequence:* under (a) no planned gap; under (b) the steps before arming on that day are not counted and the uncovered interval is shown; whether the early-hours steps really exist is [U] until `T-STP-D18`. *Latest safe point:* before SG-AT. A related default needs no decision but the owner may veto it: a Native row dated before the cutoff can be added only through an explicit "late entry" action that is flagged (ATX-06a).

## C. Backup and privacy

**OD-09 Daily step totals in the automatic (Layer B) backup.** *Recommendation [I]:* allow, with the privacy note of 12.2.9. *Latest safe point:* before SG-AT.

**OD-12 Scheduled-export privacy policy (new).** *Plain question:* automatic exports write a file into a folder you choose. Do you want those files encrypted, and are you comfortable with the folder being one that a cloud app may upload? *Options:* (1) plaintext files, folder you state is local; (2) plaintext files into a synced folder, accepted knowingly (the file contains health data, and route data if routes are included); (3) a passphrase-encrypted export (built in P9.12; the passphrase is the owner's to keep); (4) defer: automatic export stays off and the app relies on private snapshots plus manual exports. Also: route points in scheduled exports (default excluded) and in manual exports (asked each time). *Recommendation [I]:* option 3 if any export may reach a synced folder; otherwise 1; never describe plaintext as safe. *Consequence:* until a choice is recorded the app does not write scheduled exports; the Authority Transfer still proceeds with automatic export off. *Latest safe point:* before the first scheduled export (P9.12) and before SG-AT-05.

## D. Migration and cutover (Part 1 gates carried by Part 2)

**G-DISP Disposition of absent, lossy and preference items.** *Question:* for each of the K, UK and AL rows (70 at the 6 Dec census, generated from the registry), accept the stated disposition (carried, kept raw, re-entered, or dropped). Items found by this pass that need a first look: Smart Week state `coach` (AL19), appearance keys `v2Liquid`, `v2LiquidP`, `v2Rst` (UK07 to UK09), and Legacy routes being decimated (about 501 points, irreversible). *Recommendation [I]:* accept the proposed dispositions row by row after reading the loss preview. *Latest safe point:* SG-AT.

**G-USE Usage inventory.** *Question:* which Legacy features does the owner actually use (for example swaps, Smart Week, hands-free player)? Determines whether swap data (M22) is imported or re-entered. *Recommendation [I]:* answer from real use during the pre-transfer period. *Latest safe point:* P10a.10.

**R-ATTR Attribution of plan-relative logs (conditional).** Raised only if the RF1 dry run (P3.12) shows more than one programme with activity. *Question:* which programme owns the global set, rep and readiness logs. *Recommendation [I]:* decide with the counts the dry run prints. *Latest safe point:* before P10a.1 completes.

**G-AT Authority Transfer decision and day.** *Question:* approve the transfer and its day. Under the same-day rule (ATX-06) the cutoff day is the day of the final export and the commit, a morning with no Legacy activity. A cross-midnight transfer is not offered; wanting one reopens OD-06 option (c). *Latest safe point:* SG-AT, then the day itself.

**OD-11 Observation period before cutover acceptance.** *Recommendation [I]:* at least 14 consecutive days of Native-only use, a period and not a quota of workouts. *Latest safe point:* SG-CUT.

**OD-10 Support level for Android 12 and 13.** *Recommendation [I]:* "supported, device-unverified" unless a device of that version is available. *Latest safe point:* P12.

**G-RET Legacy retirement.** *Question:* approve retiring Legacy after cutover acceptance with verified exports and backups (D25). Until then Legacy stays installed with its background activity shut down by the procedure in ATX-13 (repeated after system updates). *Latest safe point:* SG-RET.


## E. Defaults adopted when v1.2 is approved unless the owner objects (not blocking)
Each is an engineering proposal [I] with a deadline before it takes effect; approving v1.2 is not approving an alternative.
- **Route privacy channel defaults** of 9.3 (G-PRIV); they do not enable scheduled export (SET-12, OD-12).
- **Same-day cutoff** (7.3, ATR-14): the transfer day is the day of the final export and the commit; a flagged "late entry" action for rows dated before it (7.3).
- **Rehearsal in a separate store** on the production build (7.9); alternatives R-B and R-C in Part 2 ATX-04a.
- **Backup validity contract**, spool, post-commit task machine, and the proposal thresholds listed in Part 1 H3 (150 ms, 60 s, 1 MB and 2 MB, snapshot counts, 5 s barrier, 7-day `*.pre_restore`, 120-minute dead interval, `spool_sync_s`, pairing tolerances).
- **`steps.source_preference` default `auto`** (NS-07), until OD-03 decides the fallback.

## F. Not owner decisions (settled by evidence or engineering)
Legacy application ID (A5, resolved at source; phone confirmation is evidence, not a decision); route and summary pairing; ID design; SAF file validity; rehearsal mechanics; post-commit recovery; SQLite version; census; Part 1 and Part 2 ID harmonisation. They are in the change log's [U] register where evidence is still missing.
