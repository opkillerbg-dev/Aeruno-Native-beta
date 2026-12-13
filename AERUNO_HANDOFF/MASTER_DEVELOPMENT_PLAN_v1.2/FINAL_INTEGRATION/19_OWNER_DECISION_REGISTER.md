# Section 19 — current owner-decision register

**As of:** 13 December 2026.  
**Authority:** dated owner-decision file `docs/log/2026-12-13_owner-decisions-plan-v1.2.md` and `OWNER_APPROVED_INTEGRATION_2026-12-13.md`.  
**Status:** current decision register. The 12 December `05_SECTION_19_OWNER_DECISIONS.md` is a historical pre-answer draft and must not be used as the current status source.

## 19.1 Governance rules

- **DEC-01:** only a dated owner statement recorded in `docs/log/` changes an OPEN choice to decided.
- **DEC-02:** approving the plan approves no open item and no engineering proposal by silence. No default is adopted by silence.
- **DEC-02a:** where implementation needs safe behaviour before an owner choice, use the safe operating state already specified, but continue to show the owner item as unanswered until recorded.
- **DEC-03:** an unanswered choice blocks its stated deadline/gate. Do not silently substitute a default.
- **A-03:** apply only owner-approved changes and genuinely mechanical corrections.

## 19.2 Confirmed owner decisions [O]

| ID | Current decision |
|---|---|
| A-02 | YES — silence never approves a proposal/default. |
| A-03 | YES — approved changes and mechanical corrections only. |
| A-04 | YES — carried-forward decision register accepted; D11 recorded; D4, D7, D10, D12, D13, D20, D21 and D22 updated as below. |
| O1 | Path A — Kotlin + Jetpack Compose. |
| O2 | Legacy remains untouched/frozen until retirement is approved. |
| O3–O5 | Forest identity and approved font set; Variant C ×1.14; session-pill timer face Option 2. |
| O6 | Tabs: Today, Plan, Train, Progress, Me. |
| O7 / D11 | G01 Task 1 and Task 2/closed-day semantics; floating bottom navigation stays fixed with selective Liquid Glass. |
| D9 | Forest remains the brand identity; theme tokens must be extensible. |
| D14 | Four delivery stages and a 34-row ledger; no silent feature/data drop. |
| D15 (part), D17/D18 principles | Retain the update-ZIP process where safe; read-only preflight and no untrusted code with write/signing rights. |
| D20 | Discarded runs hidden and recoverable for 30 days before removal. |
| D21 | Bridge only the defined short GPS signal gaps, flag bridged distance; never bridge actual interruptions. |
| D22 | Weekly Rhythm uses seven equal, full-width tap regions; no drag-to-scrub. |
| D23 | Room is source of truth for portable data/settings; DataStore is device-local. Portable settings are included in export. |
| D24 | One global Authority Transfer; Legacy is frozen, then retired after acceptance. No continuous sync or dual-writing. |
| D25 | Legacy retirement is a separate final stage after cutover acceptance. |
| D26 | Keep both AERUNO-managed backup and Android Auto Backup layers. |
| D4 | N04 closes only after the owner phone check is recorded (GO/NO-GO or explicit waiver). Replace N05 with the S1 performance comparison. Evidence remains pending. |
| D7 | Optional feature dispositions are now answered row-by-row by C-01 through C-06 and the final ledger in §17. G-USE remains open for real-use review. |
| D10 | YES — design and foundation engineering may proceed in parallel where dependencies permit. |
| D12 | REVISE — Manage Plan V05.2.1 must be corrected to match approved Plan logic/metrics before it is submitted for approval. |
| D13 | Multi-theme capability retained. Old Money Light is first; theme architecture supports later light and dark themes. Names/order of later themes remain to be planned. |
| C-01 | YES — build the approved Release 1 feature set in §17. |
| C-02 | YES — defer the seven optional items listed as LATER in §17. |
| C-03 | DROP — separate file sync; backup/export/restore covers the current single-user need. |
| C-04 | DROP — app icon picker. |
| C-05 | DROP — custom loading gate and separate PWA/offline-web layer; use native Android splash/offline behaviour. |
| C-06 | OVERRIDE — keep theme/skin capability. Old Money Light first; additional light/dark themes later. Full Glass Studio editor remains dropped; ordinary appearance and FX controls remain. |

## 19.3 Owner gates and product decisions

| ID | Status | Current rule / remaining action | Latest safe point |
|---|---|---|---|
| A-01 | **OPEN** | Owner reviews the complete reconciled v1.2 draft and explicitly approves/freezes it. No implementation authorisation before this. | Before M0 |
| G-ID / OD-01 | Direction approved; exact value **OPEN** | Choose stable owner-controlled reverse-DNS ID, different from both Legacy IDs and containing neither `prototype` nor `beta`. | Before P4.8 and any real-data build |
| G-KEY / OD-02 | **Option A selected; test pending** | Offline permanent key, two encrypted independent copies, GitHub Environment requiring owner approval. Option B only as contingency if tests fail or owner changes the choice. | Before P4.8 / production signing |
| G-PRIV | **Approved by channel** | Snapshots include routes; manual exports ask; scheduled export off until policy; Android cloud excludes raw GPS; transfer/audit/logs contain no coordinates. | Before any export channel is enabled |
| G-USE | **OPEN** | Review actual use; owner-used features cannot be silently deferred/dropped. | Before Authority Transfer |
| G-DISP / G-RECOV | **OPEN** | Review the 70 K/UK/AL data fields and read-only recovery choices after migration preview. Feature drops do not close this. | Before Authority Transfer |
| G-AT | **OPEN / future approval** | Owner approves the real transfer date and exact run only after all SG-AT conditions pass. | At actual transfer; recorded last |
| G-RET | **OPEN / future approval** | Retire installed Legacy only after SG-CUT, two verified archives, field dispositions, restore verification and owner approval. | SG-RET |
| OD-03 | **OPEN / evidence-dependent** | Health Connect preferred; choose fallback only after S2/S2h evidence on owner phone. | After S2/S2h |
| OD-04 | YES | Show step source on Today and history. | P7.7 |
| OD-05 | NO initially | No Health Connect background-read permission in first implementation; foreground refresh. | P7.3 |
| OD-06 | YES | Full transfer-day Native count only if tracking was armed before cutoff; otherwise partial; never combine sources. | Before transfer |
| OD-07 | YES / implementation pending | Support `DELETE.txt` for ordinary files with protected-path refusal. Current workflow has not yet implemented it. | P0.4 |
| OD-08 | YES, conditional | Owner must approve production signing via Option A Environment if its approval tests pass. | P0.9 / P4.8 |
| OD-09 | YES | Include daily step totals in logical Android Auto Backup payload with privacy disclosure; exclude device-local baselines and permission state. | Before SG-AT |
| OD-10 | Direction accepted; device evidence open | Android 12/13 described as “supported, device-unverified” until a relevant device test changes status. | P12 |
| OD-11 | YES | At least 14 consecutive days of Native-only observation before cutover acceptance. | SG-CUT |
| OD-12 | **OPEN / scheduled export stays off** | Choose destination, route policy and encryption; any cloud-synced export must be encrypted. Local plaintext only by explicit choice, never described as inherently safe. | Before first scheduled export; at latest SG-AT-05 or recorded deferral |
| R-ATTR | Conditional | Decide programme attribution only if migration preview shows multiple active programmes. | P10a.1 if triggered |
| D-D2D | Deferred / conditional | No separate full device-to-device payload unless a real need is identified; route coordinates remain excluded for now. | Only if needed |

## 19.4 Approved engineering proposals

| ID | Current disposition |
|---|---|
| EP-01 | YES — same-local-day Authority Transfer cutoff with maximum 120-minute export-to-commit interval; abort/restart on date change or interval expiry. |
| EP-02 | YES — pre-cutoff Native rows only through labelled, audited late-entry action. |
| EP-03 | YES — R-A separate rehearsal database using production-ID/production-signed build; never writes to production authority. |
| EP-04 | YES — backup validity checks, durable GPS point storage and resumable post-transfer tasks. |
| EP-05 | ACCEPTED AS STARTING TARGETS, not guarantees. Preserve the 150 ms boot-read, 60 s import, 5 s backup barrier, 7-day pre-restore, 120 min dead interval, 24 h arming lead, 2 s GPS spool sync, 10 s T1 and 5 min/20% route-pairing targets for validation. 7 daily + 4 weekly snapshot retention may be a starting policy. The proposed 200 MB or 3× local hard cap and fixed 1 MB/2 MB product-wide payload limits are overridden. |
| EP-06 | YES — initial `steps.source_preference` is `auto`. |
| EP-07 | YES — apply owner-approved feature dispositions. The 70 K/UK/AL field dispositions remain open. |
| EP-08 | YES — apply approved GC-01–GC-17 corrections with GC-09 open as tied to A-01. |
| EP-09 | YES — preserve unmapped values in import metadata; validated logical Layer B payload; NDJSON canonical export; deterministic imported IDs with provenance/tombstones. |

## 19.5 Decisions deliberately not closed by this register

- Exact production application ID.
- Actual Android Auto Backup quota and complete payload feasibility after S-QUOTA/device testing.
- Step fallback after Health Connect tests.
- Scheduled-export destination, final route policy and encryption setting; scheduling remains off until recorded.
- Actual feature usage (G-USE).
- 70 K/UK/AL field dispositions and field-specific recovery reads.
- Actual Authority Transfer date/final approval (G-AT).
- Legacy retirement approval (G-RET) after acceptance/two verified archives.
- Conditional R-ATTR and optional D-D2D need.
- N04 owner phone-check result and S1 performance comparison.
- Revised Manage Plan V05.2.1 review.
- Names/design/delivery order for themes after Old Money Light.
- A-01 whole-plan approval/freeze.
