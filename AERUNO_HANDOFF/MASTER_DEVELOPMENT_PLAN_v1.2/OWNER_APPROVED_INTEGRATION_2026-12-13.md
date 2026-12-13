# AERUNO Native — Owner-approved integration record

**Date:** 13 December 2026  
**Plan:** Master Development Plan v1.2  
**Repository baseline checked:** `d53db87d0c6c9617334b47b1f1f7531869ceab06` (`main`)  
**Authority:** Explicit owner decisions recorded on 13 December 2026. This document is the controlling integration layer for v1.2 until the decisions below are merged into their individual canonical sections.

## 1. Current approval state

Individual decisions listed in this record are approved to the extent stated. **The complete v1.2 plan is still a draft: A-01 (whole-plan approval and freeze) remains OPEN.** Approval of one decision does not approve any other open proposal or freeze the plan.

Apply the newest dated owner decision record together with this integration record. Where an older plan section, checklist, handoff note or historical document says that one of these decisions is OPEN, unapproved, adopted by silence, or has a conflicting value, this 13 December record controls. Historical documents remain useful evidence but are not the current decision register.

## 2. Project scope and authority

- AERUNO is a private, single-user Android app for personal use. Public release, Play Store distribution, commercial operation and multi-user features are outside the present scope.
- Android platform rules, permissions, signing requirements, storage restrictions and backup-transport limits still apply.
- A-02: **YES** — silence never approves a proposal or default.
- A-03: **YES** — apply only approved changes and genuinely mechanical corrections.
- A-04: **YES** — accept the carried-forward decision register, with the individual statuses updated in this record.
- A-01: **OPEN** — complete the reconciliation and review of v1.2 before asking for whole-plan approval.
- No application code, Gradle files, workflows or Legacy app files are authorised by this documentation record.

## 3. Identity and signing

- OD-01 / G-ID: **direction approved, exact value OPEN.** Use a stable owner-controlled reverse-DNS application ID. It must differ from both Legacy IDs and must not contain `prototype` or `beta`. Select the exact string before P4.8 and before any real-data build.
- OD-02 / G-KEY: **Option A APPROVED.** Generate the permanent signing key offline; keep two independent encrypted copies; use a GitHub Environment with required owner approval for signing, subject to the prescribed end-to-end tests. Option B (local signing on the owner's computer) is the fallback only if Option A fails its tests or the owner later changes the decision. Options C and D remain rejected.
- OD-08: the owner is the required reviewer for production signing if the Environment approval tests pass. If they fail, use the approved Option B fallback and record why.
- Never put signing keys, keystores, passphrases, tokens or personal backup files in this public repository or in update ZIPs.

## 4. Privacy, backup and storage

| Channel | Approved direction |
|---|---|
| AERUNO-managed private on-device snapshots | Include GPS routes. |
| Manual exports | Ask the owner each time whether routes are included. |
| Scheduled exports | Remain disabled until the destination, route policy and encryption settings are explicitly recorded. |
| Android Auto Backup / cloud payload | Exclude raw GPS route coordinates. |
| Device-to-device payload | Exclude raw GPS route coordinates for now. |
| Transfer receipts, audit records and logs | Never contain GPS coordinates. |

- OD-09: **YES** — daily step totals may be included in the logical Android Auto Backup payload with the planned privacy disclosure. Device-local step baselines and Health Connect permission state remain excluded.
- OD-12: scheduled export stays off until its policy is recorded. Any export that may be stored in a cloud-synced folder must be encrypted. A local-only plaintext option is allowed only if explicitly selected; plaintext must not be described as inherently safe.
- EP-04: **YES** — implement backup-file validity checks, durable GPS point storage during runs, and resumable post-transfer tasks. Damaged or incomplete backups must never be accepted as valid.
- Local capacity override: do not impose the proposed 200 MB hard product ceiling on AERUNO-managed snapshots/backups. Give local backups generous capacity, preserve verified restore points, and prioritise recovery safety and available device storage over an arbitrary small quota. The proposed 7 daily + 4 weekly retention may be a starting policy, not a reason to truncate or discard the only valid recovery copy.
- Auto Backup payload override: the proposed 1 MB target / 2 MB hard ceiling is not an AERUNO-wide product limit. Make the cloud payload as complete as possible within the actual Android transport allowance. Android controls that allowance; the app cannot enlarge it. Android documentation cited by the plan conflicts (25 MB in the general guide versus 2 MB in a testing guide for Android 12+), so S-QUOTA and real-device testing must establish the effective limit. Never silently shed important history and call the result complete. Clearly label an incomplete cloud backup and direct the owner to a verified AERUNO-managed or manual export.

## 5. Authority Transfer, steps and GPS

- B-01 / EP-01: **YES** — final Legacy export and Native authority commit must occur on the same local calendar day in the transfer time zone, within the proposed maximum 120-minute interval. If the date changes or the interval is exceeded, abort and restart with a fresh export.
- EP-02: **YES** — pre-cutoff Native entries are permitted only through an explicitly labelled late-entry action recorded in the audit trail.
- B-03 / GC-07: **YES** — persist the start of the current unbroken period in which the app has observed working step permission/read access, separately from the transfer-time probe.
- OD-03: Health Connect is preferred. The step fallback remains **OPEN until S2/S2h phone evidence** is reviewed.
- OD-04: **YES** — show the source of step totals on Today and in history.
- OD-05: **NO, initially** — do not request Health Connect background-read permission in the first implementation. Begin with foreground refresh.
- OD-06: **YES** — on transfer day, count a full day from the Native source only if tracking was already armed before the cutoff; otherwise mark it partial. Never combine Legacy and Native portions into one day's total.
- EP-03: **R-A APPROVED** — rehearse the real transfer wizard against a separate rehearsal database, using the production-ID and production-signed build. Rehearsal must never write to the real authority record.
- EP-06: **YES** — initial `steps.source_preference` is `auto`.
- D-20: **YES** — discarded runs stay hidden and recoverable for 30 days before removal.
- D-21: **YES** — bridge only the defined short GPS signal gaps and flag bridged distance; never bridge actual run interruptions.
- D-22: **YES** — Weekly Rhythm uses seven equal, full-width hit regions; no drag-to-scrub.
- D-4: **direction accepted, evidence pending** — close N04 only after the owner phone check is completed and recorded. Replace N05 with the S1 performance comparison. Do not mark the phone gate passed without evidence.

## 6. Release 1 scope and design direction

- C-01: **YES** — build the proposed Release 1 feature set listed in the 13 December owner-decision log.
- C-02: **YES** — defer the listed optional features until after Release 1 unless real use justifies bringing one forward.
- C-03: **DROP** — separate file-sync feature; backup/export/restore covers the current single-user requirement.
- C-04: **DROP** — app icon picker.
- C-05: **DROP** — custom loading gate and separate PWA/offline-web layer; use the native Android splash screen and native offline behaviour.
- C-06: **OVERRIDE — KEEP THEME/SKIN CAPABILITY.** Finish **Old Money Light** first. Build the theme foundation so additional light and dark themes can be added without redesigning the app architecture. Old Money Light is the first finished theme, not the only permanent theme. The separate full Glass Studio editor remains dropped; normal appearance and FX controls remain in Release 1.
- D-13: revised direction — support multiple light and dark themes, with Old Money Light first. Names and delivery order for later themes remain to be planned.
- The 70 individual K/UK/AL data-field dispositions are **not** decided by feature drops. Keep them open for the migration preview and owner review.

## 7. Other accepted plan decisions

- D-10: **YES** — design and foundation engineering may proceed in parallel where dependencies allow.
- D-12: **REVISE** — Manage Plan V05.2.1 must be revised to match approved Plan logic and metrics before it is presented for approval; do not approve the current version unchanged.
- OD-10: Android 12/13 support is described as **supported, device-unverified** unless device evidence changes that status.
- OD-11: **YES** — require at least 14 consecutive days of Native-only observation before cutover acceptance.
- EP-05: accept the listed performance/timing figures as starting targets to be validated, not immutable guarantees. The local 200 MB hard cap and the fixed 1 MB / 2 MB product-wide payload caps are explicitly overridden by Section 4 above.
- EP-09: **YES** — preserve unmapped Legacy values in import metadata; use a validated logical payload rather than raw database files for Layer B; use logical NDJSON as the canonical export format; use deterministic imported IDs with provenance and tombstones.
- EP-07: **YES to the feature dispositions** in Section 6. The 70 K/UK/AL data-field dispositions and field-specific recovery choices remain open until migration preview.

## 8. Gate and patch disposition

| Item | Current disposition |
|---|---|
| GC-01, GC-02 | Approved. |
| GC-03 | Mechanical correction approved. |
| GC-04 | Approved; scheduled-export refusal gate may close while scheduling remains disabled. |
| GC-05 | Not needed while Option A remains selected; reconsider only if the owner changes to Option B. |
| GC-06 | Mechanical correction approved. |
| GC-07 | Approved with B-03. |
| GC-08 | Approved with B-01; align the step rehearsal with the same-day cutoff. |
| GC-09 | **OPEN** — depends on A-01; the whole plan remains a draft. |
| GC-10 | Mechanical correction approved. |
| GC-11, GC-12 | Approved. |
| GC-13 | Approved through A-02; remove approval-by-silence wording. |
| GC-14, GC-15, GC-16, GC-17 | Approved. |
| PL-01–PL-11, PL-16, PL-19–PL-23, PL-34 | Mechanical corrections approved as specified in the existing patch list. |

## 9. Decisions deliberately left open

1. Exact production application ID (OD-01).
2. Effective Android Auto Backup quota and actual payload size after S-QUOTA and device testing.
3. Step fallback after Health Connect testing (OD-03).
4. Scheduled-export destination and final channel settings (OD-12); scheduling remains off.
5. Actual feature-use decisions (G-USE).
6. The 70 K/UK/AL data dispositions and field-specific recovery choices (G-DISP/G-RECOV) after migration preview.
7. Actual Authority Transfer date and final approval (G-AT).
8. Legacy retirement (G-RET), only after cutover acceptance and two verified archives.
9. Conditional programme attribution (R-ATTR), only if the migration preview requires it.
10. A dedicated full device-to-device payload (D-D2D), unless a real need is identified.
11. Whole-plan v1.2 approval and freeze (A-01).
12. N04 phone-check result and S1 performance comparison.

## 10. Work sequence after this update

1. Merge this controlling decision layer into the relevant canonical sections and feature ledger; remove superseded status wording without deleting historical evidence.
2. Regenerate the combined plan and check section references, requirements, task/test IDs, gate dependencies and generated counts.
3. Perform one independent consistency review and present the complete reconciled v1.2 plan for A-01.
4. Only after explicit A-01 approval and the M0 entry gates pass, begin product implementation. No implementation work is authorised by this document alone.

**Status:** individually recorded approvals are current; the master plan is not approved/frozen; no application or Legacy changes are authorised.
