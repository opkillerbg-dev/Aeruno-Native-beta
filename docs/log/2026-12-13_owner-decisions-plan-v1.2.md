# 2026-12-13 — Owner decisions for AERUNO Native plan v1.2

**Authority:** Explicit owner approvals in the 13 December 2026 conversation. This is the newest dated owner-decision record and supplements the 12 December Part 3 approval checklist. It records individual decisions; it does **not** approve or freeze the complete v1.2 plan.

## 1. Project scope and approval rules

- AERUNO is a private, single-user Android app for the owner's own use. Public release, Play Store distribution, commercial operation and multi-user features are outside the current project scope.
- Android platform rules, app permissions, signing requirements, storage restrictions and backup-transport limits still apply.
- **A-02 — YES.** Silence never approves a proposal or default. Each owner-controlled choice requires an explicit decision.
- **A-03 — YES.** Apply only approved changes and genuinely mechanical corrections at final integration. Do not treat an unapproved proposal as accepted.
- **A-04 — YES.** Accept the carried-forward decision register: D11 is recorded as decided; D4, D7, D10, D12, D13, D20, D21 and D22 remain individually tracked, with the updates recorded below.
- **A-01 — OPEN.** The owner has not approved or frozen the complete v1.2 plan. First reconcile this record into the plan, complete the remaining evidence-dependent work where required, then present the integrated plan for review.

## 2. Application identity, signing and update workflow

- **OD-02 / G-KEY — OPTION A APPROVED.** Generate the production signing key offline; retain two independent encrypted copies; use a GitHub Environment with required approval for signing, provided its required tests pass. Option B (local signing on the owner's computer) is the fallback only if Option A fails its tests or the owner later explicitly changes the choice. Options C and D remain rejected.
- **OD-01 / G-ID — DIRECTION APPROVED, EXACT VALUE OPEN.** Use a stable reverse-DNS application ID controlled by the owner. It must differ from both Legacy IDs and must not contain `prototype` or `beta`. The exact string must be chosen before P4.8 and before any real-data build.
- **OD-07 — YES.** Support `DELETE.txt` in update ZIPs, restricted to ordinary file deletion and never allowing protected paths to be removed.
- **OD-08 — YES, CONDITIONAL.** The owner is the required reviewer for production signing if the GitHub Environment approval tests pass. If they do not, record and use the approved fallback path.
- Never place signing keys, keystores, passphrases, tokens or personal backup files in the repository or in ZIP updates.

## 3. Privacy, backups and storage capacity

The owner accepts the proposed per-channel GPS route policy:

| Backup channel | Approved behaviour |
|---|---|
| A1 — Private on-device snapshots | Include GPS routes. |
| A2 — Manual exports | Ask the owner each time whether routes are included. |
| A3 — Scheduled exports | Stay disabled until the owner records the route and export policy. |
| B — Android Auto Backup/cloud payload | Exclude raw GPS route coordinates. |
| Device-to-device payload | Exclude raw GPS route coordinates for now. |
| Transfer receipts, audit records and logs | Never contain GPS coordinates. |

- **OD-09 — YES.** Daily step totals may be included in the logical Android Auto Backup payload, with the planned privacy disclosure. Device-local step baselines and Health Connect permission state remain excluded.
- **OD-12 / D-ENC.** Scheduled export remains off until its policy is recorded. Use encryption for an export that may be stored in a cloud-synced folder. A local-only plaintext option may be used only if explicitly selected in the settings decision; plaintext must never be described as inherently safe.
- **EP-04 — YES.** Implement backup-file validity checks, durable GPS point storage during runs, and resumable post-transfer tasks. An incomplete or damaged backup must never be accepted as valid.
- **Backup-capacity override.** The owner does not want artificial low storage caps to reduce backup completeness. Give AERUNO-managed local snapshots and backups generous capacity, retain verified restore points, and do not use the proposed 200 MB value as a hard product ceiling. Retention may start with 7 daily and 4 weekly snapshots, but available device storage and recovery safety take priority over a fixed small quota.
- **Payload-size override.** The proposed 1 MB target / 2 MB hard limit is not approved as a fixed AERUNO-wide backup limit. Build the Android Auto Backup payload to be as complete as possible within the actual Android transport allowance. The app cannot increase Android's platform quota. The plan records conflicting Android documentation (25 MB in the general Auto Backup guide and 2 MB for cloud backup on Android 12+ in the testing guide); settle the effective limit with S-QUOTA and real-device testing. If the complete payload cannot fit, do not silently shed important history and label it complete. Clearly report that Android Auto Backup is incomplete and direct the owner to a verified AERUNO-managed local or manual export. Larger complete backups remain available through AERUNO-managed storage and manual exports.

## 4. Authority Transfer, steps and GPS

- **B-01 / EP-01 — YES.** Approve the same-local-calendar-day cutoff: the final Legacy export and Native authority commit must occur on the same date in the transfer time zone, within the proposed 120-minute maximum interval. If the date changes or the interval is exceeded, abort and start again with a fresh export.
- **EP-02 — YES.** Allow Native entries dated before the cutoff only through an explicitly labelled late-entry action, recorded in the audit trail.
- **B-03 / GC-07 — YES.** Record the start of the current unbroken period in which the app has observed working step permission/read access, separately from the transfer-time probe.
- **OD-03 — LATER.** Health Connect is the preferred step source. Test it on the owner's phone first; choose a fallback only after S2/S2h evidence.
- **OD-04 — YES.** Show the source of step totals on Today and in history.
- **OD-05 — NO, INITIALLY.** Do not request Health Connect background-read permission in the first implementation. Start with foreground refresh and revisit only if needed.
- **OD-06 — YES.** On the transfer day, count a full day from the Native source only when step tracking was already armed before the cutoff. Otherwise mark that day partial. Do not combine Legacy and Native portions into a single day's total.
- **EP-03 — R-A APPROVED.** Rehearse the real transfer wizard against a separate rehearsal database, using the production-ID, production-signed build. Rehearsal must never write to the real authority record. Do not use R-B or R-C unless the owner later changes this decision.
- **EP-06 — YES.** Use `auto` as the initial step-source preference.
- **D-20 — YES.** Keep discarded runs hidden and recoverable for 30 days before removal.
- **D-21 — YES.** Preserve Legacy-parity bridging only for the defined short GPS signal-gap case, and flag the bridged distance. Never bridge actual run interruptions.
- **D-4 — DIRECTION ACCEPTED; EVIDENCE PENDING.** Close N04 only after the owner completes the phone check. Replace N05 with the S1 performance comparison. Record the actual phone-check result before closing the gate.
- **D-22 — YES.** Weekly Rhythm uses seven equal, full-width hit regions. Do not implement drag-to-scrub.

## 5. Feature scope and theme direction

- **C-01 — YES.** Build the proposed Release 1 features: Today dashboard; readiness; Plan and day view; plan generator and onboarding; plan builder; Smart Week; workout sessions; timers; exercise library; exercise swapping; GPS runs; run summary, personal records, routes and GPX; all-day steps; Progress/history/analytics; streaks/goals; backup export/import; storage safety and migrations; notifications/nudges; voice cues; settings and FX controls; Android shell; motion; build and CI tooling.
- **C-02 — YES.** Defer the hands-free player, online library, body map, weekly review card, widgets, run weather and help layer until after Release 1 unless real usage gives a reason to bring an item forward.
- **C-03 — DROP.** Drop the separate file-sync feature for the current single-user scope. Backup/export/restore covers the agreed need.
- **C-04 — DROP.** Drop the app icon picker.
- **C-05 — YES.** Drop the custom loading-gate feature and the separate PWA/offline-web feature. Use the native Android splash screen and native offline behaviour.
- **C-06 — OVERRIDE TO KEEP THEME/SKIN CAPABILITY.** Do not drop theme/skin support. Complete **Old Money Light** first as the initial finished theme. Build the theme foundation so additional light and dark themes can be created without redesigning the app architecture. Further themes follow after the Old Money Light baseline; their exact names and delivery order remain to be planned. The separate full Glass Studio editor remains dropped under the earlier recommendation; basic appearance and FX controls remain in Release 1.
- **D-13 — REVISED DIRECTION.** Theme architecture must support multiple light and dark themes. Old Money Light is first, not the only permanent theme. Do not treat this as approval to skip or replace the Old Money Light baseline.
- **G-USE remains open.** Actual usage will be reviewed as features become available.

## 6. Previous design and sequencing decisions

- **D-10 — YES.** Design work and foundation engineering may proceed in parallel where dependencies permit.
- **D-12 — REVISE.** Revise Manage Plan V05.2.1 to match the approved Plan logic and metrics before presenting it for approval. Do not approve the current version unchanged.
- **OD-10 — LATER DEVICE EVIDENCE.** Target Android 12/13 support as "supported, device-unverified" unless a lower-version device test changes the evidence.
- **OD-11 — YES TO THE RECOMMENDATION.** Require at least 14 consecutive days of Native-only observation before cutover acceptance.

## 7. Engineering proposals and plan corrections

- **EP-05 — ACCEPT AS STARTING TARGETS, WITH THE BACKUP OVERRIDES ABOVE.** Boot read 150 ms; import 60 seconds; backup barrier 5 seconds; pre-restore copy retained at least 7 days; transfer dead interval 120 minutes; step-arming lead 24 hours; GPS spool sync target 2 seconds; GPS write target 10 seconds; route-pairing tolerance 5 minutes / 20%. These are starting targets to be checked by tests, not immutable guarantees. The 200 MB local snapshot cap and fixed 1 MB / 2 MB product-wide payload caps are explicitly overridden in section 3.
- **EP-09 — YES.** Preserve unmapped Legacy values in import metadata; use a validated logical payload rather than raw database files for Layer B; use logical NDJSON as the canonical export format; use deterministic imported IDs with provenance and tombstones.
- **EP-07 — YES TO THE FEATURE DISPOSITIONS ABOVE.** The 70 individual K/UK/AL data-field dispositions remain open until the migration preview is shown and reviewed. Do not infer permission to discard those data fields from feature drops.
- **GC-01 — YES.** Run the transfer preflight before the final transfer approval; G-AT is recorded last.
- **GC-02 — YES.** Move transfer-specific step rehearsal checks to the transfer rehearsal phase.
- **GC-03 — MECHANICAL CORRECTION APPROVED.** Add the missing task dependency already required by the gate.
- **GC-04 — YES.** Permit the scheduled-export refusal gate to close while scheduling stays off; enabling and encryption wait for OD-12.
- **GC-05 — NOT NEEDED FOR OPTION A.** No local-signing fallback patch is needed while OD-02 Option A remains selected. Revisit only if the owner changes to Option B.
- **GC-06 — MECHANICAL CORRECTION APPROVED.** Clarify that the observation-period length is OD-11, not a silent fixed default.
- **GC-07 — YES.** Apply with B-03.
- **GC-08 — YES.** Align the step rehearsal test with the approved same-day cutoff.
- **GC-09 — NOT YET APPROVED.** It depends on A-01; keep the full plan as a draft until the owner approves it after integration and review.
- **GC-10 — MECHANICAL CORRECTION APPROVED.** Assign the existing feature obligations to the correct tasks.
- **GC-11 — YES.** Move Legacy data-shape characterisation earlier, before the importer identity freeze.
- **GC-12 — YES.** Add the count-generation task and script.
- **GC-13 — YES THROUGH A-02.** Remove approval-by-silence wording.
- **GC-14 — YES.** Record items waiting for another feature as "awaiting feature", not "not needed".
- **GC-15 — YES.** Require the P11 optional-feature decisions before Release 1 closeout.
- **GC-16 — YES THROUGH THE FEATURE DECISIONS IN SECTION 5.** Align Release 1 scope and generated counts with the approved ledger.
- **GC-17 — YES.** Include the N04 phone-check result or a recorded owner waiver in the pre-build gate.
- Apply mechanical PL-01–PL-11, PL-16, PL-19–PL-23 and PL-34 as specified in the existing patch list. Do not apply any patch that conflicts with this dated owner record.

## 8. Items deliberately left open

- Exact production application ID string (OD-01).
- Actual Android Auto Backup quota and payload size after S-QUOTA/device testing.
- Step fallback choice (OD-03), after S2 evidence.
- Final scheduled-export destination and recorded channel settings (OD-12).
- Actual usage decisions (G-USE).
- The 70 K/UK/AL data dispositions and field-specific read-only recovery choices (G-DISP/G-RECOV), after migration preview.
- Actual Authority Transfer date and final approval (G-AT).
- Legacy retirement (G-RET), only after cutover acceptance and two verified archives.
- Conditional programme attribution (R-ATTR), only if the real-data preview raises it.
- A dedicated full device-to-device payload (D-D2D), unless the owner later needs it.
- Full master-plan approval and freeze (A-01).

**Status:** Individual decisions above are owner-approved as recorded. Master plan v1.2 remains a draft and is not frozen. This record does not modify application code, Gradle, workflows or the Legacy app.
