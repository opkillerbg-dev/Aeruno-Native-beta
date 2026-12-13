# Owner approval status addendum — 2026-12-13

This addendum is the current status companion to `SUPPORT/PART3_APPROVALS_REQUIRED.md` (12 Dec 2026). The 12 Dec checklist is retained as the historical list of questions before the owner's answers. Where it says "Nothing below is approved", that statement describes the position on 12 Dec and is superseded by the newest dated owner-decision record:

`docs/log/2026-12-13_owner-decisions-plan-v1.2.md`

Read that decision record together with this addendum. This addendum does not approve or freeze the whole plan.

## Answered

| ID | Status on 13 Dec 2026 |
|---|---|
| A-02 | YES — no approval by silence. |
| A-03 | YES — apply only approved changes and mechanical corrections. |
| A-04 | YES — accept the carried-forward register; D11 is decided, other carried items retain their stated status unless updated in the dated record. |
| B-01 / EP-01 | YES — same-local-day transfer cutoff. |
| B-02 / OD-02 | Option A — offline key, two encrypted copies, approval-controlled GitHub Environment signing, subject to tests. |
| B-03 / GC-07 | YES — separate persistent arming-start record and transfer-time probe. |
| GC-01 | YES. |
| GC-02 | YES. |
| GC-03 | Mechanical correction approved. |
| GC-04 | YES. |
| GC-05 | Not needed under Option A; reconsider only if Option B is selected later. |
| GC-06 | Mechanical correction approved. |
| GC-07 | YES. |
| GC-08 | YES, dependent on B-01. |
| GC-09 | Not yet approved; depends on A-01. |
| GC-10 | Mechanical correction approved. |
| GC-11 | YES. |
| GC-12 | YES. |
| GC-13 | YES through A-02. |
| GC-14 | YES. |
| GC-15 | YES. |
| GC-16 | YES, aligned with the feature decisions in the owner record. |
| GC-17 | YES. |
| C-01 | YES — proposed Release 1 feature set. |
| C-02 | YES — defer the listed optional features. |
| C-03 | DROP — separate file sync. |
| C-04 | DROP — app icon picker. |
| C-05 | DROP — custom loading gate and separate PWA/offline-web layer. |
| C-06 | OVERRIDE — keep multi-theme/skin capability; Old Money Light first, additional light and dark themes later. Full Glass Studio editor remains dropped. |
| EP-03 | R-A — separate rehearsal database. |
| EP-04 | YES — backup validation, durable GPS storage, resumable post-commit tasks. |
| EP-05 | Accept starting targets with storage/payload overrides in the owner record. |
| EP-06 | YES — `auto`. |
| EP-07 | YES — feature dispositions, with the C-06 theme override; data-field dispositions remain open. |
| EP-09 | YES — logical backup/export and stable import identity proposals. |

## Open or evidence-dependent

| ID | Current status |
|---|---|
| A-01 | Whole-plan approval/freeze — OPEN. |
| OD-01 / G-ID | Exact production application ID string — OPEN. Direction is approved. |
| OD-03 | Step fallback — decide after S2/S2h phone evidence. |
| OD-12 | Scheduled-export destination and encryption details — remain off until recorded. |
| G-USE | Actual feature usage — decide from real use. |
| G-DISP / G-RECOV | Review 70 old-data fields and recovery reads after migration preview. |
| G-AT | Actual transfer date and final transfer approval — later gate. |
| G-RET | Legacy retirement — only after cutover acceptance and two verified archives. |
| D4 | N04 phone check still needs to be performed and recorded. |
| D12 | Manage Plan V05.2.1 needs revision before approval. |
| D13 | Revised multi-theme direction recorded; additional theme designs and schedule remain to be planned. |
| OD-09 | Approved to include daily step totals in the logical Auto Backup payload; actual platform transport test remains pending. |
| OD-10 | Android 12/13 support remains device-unverified. |
| OD-11 | 14-day Native-only observation accepted as the target before cutover. |
| D-D2D | Full device-to-device payload — defer unless needed. |
| R-ATTR | Conditional; only decide if the real-data preview shows multiple active programmes. |

## Integration cautions

1. The exact production ID, real backup quota and migration data dispositions must not be invented to close the checklist.
2. The owner's storage-capacity direction overrides the proposed fixed 200 MB snapshot ceiling and fixed 1 MB / 2 MB product-wide payload limits. Android's platform Auto Backup allowance remains externally constrained and must be tested.
3. Multi-theme support is retained. Old Money Light is the first theme, not the only theme.
4. No code, Gradle, workflow or Legacy changes are included in this documentation addendum.
5. Do not mark v1.2 frozen until the approved decisions are integrated into the canonical sections and the owner reviews the complete final plan.
