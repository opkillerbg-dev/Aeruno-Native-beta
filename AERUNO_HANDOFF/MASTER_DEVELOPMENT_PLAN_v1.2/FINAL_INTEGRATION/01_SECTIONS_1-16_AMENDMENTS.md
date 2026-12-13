# Sections 1–16 — approved amendments and authoritative interpretation

**Applies to:** `01_SECTIONS_1-4_INTEGRATED.md`, `02_SECTIONS_5-9_INTEGRATED.md`, and `03_SECTIONS_10-16_CLEAN.md`.  
**Authority:** the 13 December 2026 owner decision record. The amendments below supersede conflicting draft wording; they do not silently decide the items listed as open in Section 19 of this integration pack.

## Section 1–4 — product, architecture and system direction

| Location | Reconciled direction |
|---|---|
| §1 product scope | AERUNO is a private, single-user Android app for personal use. Public release, Play Store distribution, commercial operation and multi-user features are outside the present scope. Android platform requirements, permissions, signing, storage and backup-transport limits still apply. |
| §1 approval rule | No proposal, default or owner-controlled choice is approved by silence. A dated owner decision is required. A-02, A-03 and A-04 are approved; A-01 (whole-plan approval/freeze) remains open. |
| §§1–2 delivery stages | Keep the four stages: Native Beta with Authority Transfer; Release 1 candidate; cutover acceptance; Legacy retirement. Legacy retirement is a distinct final stage after cutover acceptance and two verified archives. The read-only Legacy reference remains available as a golden-test source. |
| §2 architecture | Path A — Kotlin + Jetpack Compose remains the selected architecture. Legacy remains frozen and separate. No dual-writing or continuous Legacy sync is introduced. After a verified Authority Transfer, Native is the sole system of record. |
| §2 owner decisions | Carry forward D11 as decided. D23: Room stores portable settings/data; DataStore stores device-local state. D24: one historical migration/Authority Transfer, no ongoing sync. D25: Legacy retirement is separate. D26: both AERUNO-managed backups and Android Auto Backup are retained. |
| §§2–3 visual direction | Forest identity, the approved font set, Variant C ×1.14 and the session-pill timer face Option 2 remain established decisions. Theme support is not limited to one permanent palette: Old Money Light is the first finished theme, with an extensible foundation for later light and dark themes. |
| §3 source/build baseline | The prototype currently builds with `com.aeruno.nativeprototype`; that ID is temporary. It is not the production ID and the current debug APK is not a real-data build. The exact production ID remains open and must be selected before P4.8 and before any real-data build. |
| §4 plan authority | Updating the documents does not approve the plan or authorise implementation. A-01 must be explicitly approved after review; M0 entry gates must then pass. |

## Section 5 — settings and appearance

1. Keep basic appearance and FX controls in Release 1.
2. Implement Old Money Light first. The theme model/roles must allow later light and dark themes without restructuring every screen.
3. The separate full Glass Studio editor is dropped. Do not interpret this as dropping skins/themes or ordinary FX-level controls.
4. The theme foundation should be token/role based rather than hard-coded to one forever-only palette. New theme names, detailed styling and delivery order after Old Money Light remain future planning work.
5. Portable appearance/theme settings belong in Room and in the AERUNO-managed logical export. Device-local preferences remain in DataStore. Any portable theme setting must be present in the export registry and round-trip tests.
6. Do not silently translate every historical Legacy theme/accent value into a new Native theme. Preserve unmapped values in `import_meta`; only map a value to a Native setting when the mapping is verified and visible in the migration preview. The 70 K/UK/AL field decisions remain open until preview/review.

## Section 6 — data, provenance and repair

- D23 remains in force: Room is the source of truth for portable settings and app data; DataStore is limited to device-local preferences.
- EP-09 is approved: preserve unmapped Legacy values in import metadata; use a validated logical payload for Layer B rather than raw database files; use logical NDJSON as canonical export; use deterministic imported IDs with provenance and tombstones.
- Unknown or unmapped Legacy values must not be silently discarded. A feature drop does not authorise dropping its historical data.
- Repair remains add-only/safeguarded as specified in the detailed section. No Native-created, Native-modified or tombstoned data is overwritten by a routine Legacy supplement import.

## Section 7 — Authority Transfer

- EP-01 is approved: the final Legacy export and Native authority commit must occur on the same local calendar date in the transfer time zone, within a maximum 120-minute interval. If the date changes or the interval is exceeded, abort and restart with a fresh export.
- EP-02 is approved: a Native entry dated before the cutoff is possible only through an explicitly labelled late-entry action, with an audit record.
- EP-03 is approved as rehearsal option R-A: run the real transfer wizard against a separate rehearsal database using the production-ID, production-signed build. Rehearsal must never write to the real authority record.
- G-AT remains the owner's later explicit approval of the actual transfer and date. Approval of the rule is not approval to perform the transfer.
- The step baseline captures the beginning of the current unbroken observed step-access period separately from the transfer-time probe. For Health Connect, this is the start of the period in which this installation observed the permission granted with a successful aggregate read; if a fallback source is chosen later, its valid source-specific baseline must be defined and tested. A separate `probe_at_utc`/probe result records the STAGE check. The arming instant is not the STAGE check time itself.

## Section 8 — migration and Legacy data

- The Legacy source stays frozen/read-only. There is one controlled historical migration, not continuing synchronisation.
- Preserve unmapped Legacy values and import provenance. Use the approved deterministic-ID and NDJSON direction from EP-09.
- The approved R-A rehearsal uses a separate database and cannot change the primary authority record.
- The same-day/120-minute cutoff and late-entry action apply as described in §7.
- The 70 individual K/UK/AL dispositions and field-specific read-only recovery choices remain open until the migration preview has been produced and reviewed. Neither feature dispositions nor this document closes them.

## Section 9 — backups and restore

### Two approved backup layers

| Layer | Purpose and approved treatment |
|---|---|
| Layer A — AERUNO-managed | Private rolling local snapshots, manual full export, restore/validation and optional scheduled export. This is the dependable full-history route. Local capacity must be generous and recovery-safe; no fixed 200 MB product ceiling. |
| Layer B — Android Auto Backup | Supplementary system/cloud transport. Include the approved logical data and daily step totals with the privacy disclosure. Exclude raw GPS route coordinates, device-local step baselines and Health Connect permission state. The app cannot enlarge Android's transport quota. |

### GPS privacy by channel

| Channel | Route policy |
|---|---|
| Private on-device snapshots | Include routes. |
| Manual exports | Ask each time whether routes are included. |
| Scheduled exports | Disabled until destination, route and encryption policy are explicitly recorded. |
| Android Auto Backup/cloud payload | Exclude raw GPS route coordinates. |
| Device-to-device payload | Exclude raw GPS route coordinates for now. |
| Transfer receipts, audit events and logs | Never contain GPS coordinates. |

### Capacity, completeness and scheduled exports

- Do not impose the proposed 200 MB hard ceiling on AERUNO-managed local snapshots/backups. The 7-daily + 4-weekly retention schedule may be a starting point, not an artificial quota and never a reason to delete the only verified recovery copy.
- The proposed 1 MB target / 2 MB hard limit is not an AERUNO-wide product cap. Build Layer B as complete as the real Android transport allowance permits. Documentation cited by the original plan conflicts (25 MB in the general Auto Backup guide and 2 MB for cloud backup in the Android 12+ testing guide); S-QUOTA and real-device testing must settle the effective route-specific limit.
- Never silently truncate important history and describe the resulting backup as complete. Where the platform transport cannot carry the full payload, report Layer B as incomplete and direct the owner to a verified AERUNO-managed local or manual export. Do not claim a larger cloud quota than Android provides.
- Scheduled export stays off until OD-12 is explicitly configured. An export that may enter a cloud-synced folder must be encrypted. Local-only plaintext is allowed only if the owner explicitly selects it; plaintext must never be described as inherently safe.
- EP-04 is approved: backup validity checks, durable GPS point storage during runs and resumable post-transfer tasks are required. A damaged/incomplete backup must not be accepted as valid.

## Section 10 — identity and signing

- OD-01 direction is approved: choose a stable owner-controlled reverse-DNS application ID, different from both Legacy IDs and containing neither `prototype` nor `beta`. The exact value is still open and must be chosen before P4.8 and any real-data build.
- OD-02 Option A is selected: generate the permanent production signing key offline; keep two independent encrypted copies; use a GitHub Environment requiring owner approval for production signing, subject to T-CI-ENV-01..03 passing.
- Option B (local signing on the owner's computer) is contingency only if Option A fails its tests or the owner changes the decision. Options C (CI-generated key) and D (reusing the Legacy key) remain rejected.
- OD-08: the owner is the required reviewer for production signing when the Environment approval tests pass. Do not add an active Option B procedure as though it were the chosen path.
- Never commit keys, keystores, passphrases, personal backups, API keys or tokens. The repository is public.

## Section 11 — security, CI and update ZIP

- Retain the update-ZIP workflow where safe. Files inside a ZIP are data only; `.github/` workflow files are skipped and must be added/changed by the owner separately.
- OD-07 is approved: support `DELETE.txt` for ordinary file deletions, with a strict protected-path list. It must never remove `.github/`, `AERUNO_HANDOFF/legacy-reference/`, signing/configuration secrets or other protected paths. This is an approved future requirement, **not a statement that the current workflow already implements deletion**.
- Continue to keep all credentials, key material and personal backup data out of the public repository and every update ZIP.
- Use a preflight and owner review for changes affecting build, signing, storage or data safety. Never let an untrusted ZIP acquire signing secrets or modify workflows.

## Section 12 — GPS and steps

- Health Connect is the preferred step source. OD-03 fallback choice remains open until S2/S2h evidence is reviewed on the owner's phone.
- OD-04: show the step source on Today and in history.
- OD-05: do not request Health Connect background-read permission initially; begin with foreground refresh.
- OD-06: on the transfer day, a full Native-source day is credited only if step tracking was armed before the cutoff. Otherwise mark the day partial. Never combine Legacy and Native portions into one daily total.
- EP-06: `steps.source_preference` starts at `auto`.
- B-03/GC-07: persist the start of the current unbroken period of observed working step access separately from the transfer-time probe. Revocation/unavailable states break the observed period; a later observation is conservative and cannot claim earlier coverage.
- D-20: discarded runs remain hidden and recoverable for 30 days before removal.
- D-21: bridge only the defined short GPS signal-gap case and flag the bridged distance. Never bridge an actual run interruption.

## Section 13 — quality, motion and phone checks

- D-4: N04 is not closed by a CI result alone. Record the owner's phone check (GO/NO-GO or a dated waiver) before closing the N04 gate. N05 is replaced by the S1 performance comparison; do not keep the old N05 card as an independent required milestone.
- D-22: Weekly Rhythm has seven equal, full-width tap regions. Do not implement drag-to-scrub. Each target must be measured and tested as a touch region.
- PL-20: P6.8 owns the run-share image (`RunShareCard.kt`, 1080×1350 PNG from persisted run data, Forest tokens, Android share sheet). Whether the route is drawn on the image remains a privacy/design detail to settle in the P6.8 design note; include an explicit privacy sentence. Add bitmap-size/palette checks and a phone share test.
- PL-21: P2a.4 owns FloatingNav and Android shell behaviours: edge-to-edge, insets, predictive back, and the decision/observation about requesting high refresh rate.
- PL-22: P2a.1 owns theme roles, palettes and motion tokens; reduce-motion settings switch every animation token to its reduced form.
- PL-23: P12.1 owns the accessibility and motion checklist, including the reduced-motion test.
- EP-05 figures are starting targets to validate, not immutable guarantees. Backup-capacity limits in the original proposal are expressly overridden above.

## Section 14 — dependency graph and critical path

Apply the approved GC dependency corrections before coding: GC-01/PL-14 separates PAT.0 dry-run preflight from the final G-AT decision; GC-02/PL-15 moves transfer-specific D17–D19 evidence to the P10a.11 rehearsal; GC-03/PL-16 adds P10a.12 to the SG-AT phase list. The corrected graph must be re-run after the actual section text is integrated. The 12 December static report found three cycles in the pre-correction prose and none under the proposed GC-01/GC-02 edges; that historical result is not a fresh post-integration pass.

Other accepted sequencing corrections: GC-11 characterises `weight_log`/nudge shapes in P1.9 before the P3.11 identity freeze; GC-12 assigns the deterministic count-generation script to P0.8; GC-14 labels feature-dependent work “awaiting feature”; GC-15 makes P12.7 wait for P11 decisions; GC-16 scopes Release 1 by the approved ledger; GC-17 makes P0.7 (N04 result or owner waiver) explicit in the pre-build gate. The temporary H1–H5 integration notes embedded in the older §02 draft are historical reconciliation notes, not plan requirements, and are superseded by the final amendments here; they are preserved in the source file for audit history. The V11 passages specifically cited by PL-11 remain normative by reference to `SUPPORT/MASTER_PLAN_v1.1_REFERENCE.md`; other historical V11 material is reference context only.

## Section 15 — task changes to carry into the task tables

| Patch | Required task-table effect |
|---|---|
| PL-06 | Add `legacy-census-diff` to CI-15/P0.11. |
| PL-08 | Effort estimates belong to §20; §20 contains no approved effort estimate. |
| PL-14 / GC-01 | PAT.0 needs P10a.5 and a non-binding candidate date, not G-AT. PAT.1–PAT.5 run only after SG-AT and recorded G-AT. G-AT is recorded last. |
| PL-15 / GC-02 | P7.9 closes on unit tests; D17–D19 rehearsal evidence is recorded at P10a.11/SG-AT-07. P7.10 device log covers D01–D14. |
| PL-17 / GC-04 | Scheduled export remains refused/off until OD-12 is recorded. The refusal gate can close without enabling scheduled export; encryption/enablement waits for an explicit policy. |
| PL-20 | P6.8 owns the run-share card; do not assign it to P8.4 (PR screens). |
| PL-21 | P2a.4 owns edge-to-edge, insets, predictive back and refresh-rate observation. |
| PL-22 | P2a.1 owns theme roles and motion tokens. |
| PL-23 | P12.1 owns the accessibility/motion acceptance checklist. |
| PL-24 / GC-11 | P1.9 depends on P1.7 and characterises `AxLoads.cleanLog`/`AxNudge.clean` with T-MIG-03 before P3.11. Re-run in P10a. |
| PL-25 / GC-12 | P0.8 owns `tools/plan/generate_counts.py`, outputs `docs/log/COUNTS_<date>.md` and `COUNTS_LATEST.json`, with AC1–AC6. |
| PL-26 / GC-14 | SG-NB-07 records work awaiting a later feature as “awaiting feature”, not “not needed”. |
| PL-27 / GC-15 | P12.7 also needs the P11 decisions. |
| PL-28 / GC-16 | SG-R1C-01 scope is the R1 rows in the owner-approved §17 ledger; SG-R1C-04 governs closure. |
| PL-30 / GC-17 | SG-PRE-01 includes P0.7 GO/NO-GO or a recorded owner waiver. |
| PL-31 / GC-07 | `armed_at_utc` means the start of the current observed step-access period; STAGE records `probe_at_utc`/probe status separately. Add device-local DL-16 and tests for revoke/regrant, restore and conservative late observation. |
| PL-32 / GC-08 | T-STP-D17 rehearses under same-day cutoff invariants and requires at least 24 h of prior arming; no “next midnight” cutoff. |

PL-01–PL-11, PL-16, PL-19–PL-23 and PL-34 are approved mechanical corrections. PL-09 is addressed by superseding the old temporary H1–H5 notes and status wording through this integration layer; those old notes are retained in the source file for audit history, not physically deleted. PL-12 is approved through A-02. PL-13, PL-14, PL-15, PL-17, PL-24–PL-28, PL-30–PL-32 are approved with the corresponding owner-approved GC/EP decisions. PL-18 is not applied while Option A remains selected. PL-29’s proposal to leave file sync LATER is overridden by C-03: L21 is DROP. PL-33 remains open with A-01.

## Section 16 — stages and gates

- M0/SG-PRE cannot start until A-01 is approved and the M0 entry conditions are met. P0.7 must contain the N04 phone result or a recorded owner waiver. Option A requires the Environment approval path tests before the production signing path is used.
- SG-AT includes P10a.12. Its final G-AT decision is recorded last, after the other required checks; PAT.0 is a read-only preflight that runs before SG-AT closes.
- SG-AT rehearsal uses R-A and the production-ID/production-signed build, but a separate rehearsal store. It never writes the production authority record.
- SG-NB records deferred feature-dependent work as “awaiting feature”.
- SG-R1C uses the final R1 feature ledger and also requires the P11 decisions before closure.
- SG-CUT requires at least 14 consecutive days of Native-only observation (OD-11), followed by the owner’s acceptance. This is an accepted requirement, not evidence already completed.
- SG-RET is separate and later: cutover acceptance, two verified archives, field dispositions, and owner retirement approval must all be complete.

---

## Change-control boundary

These amendments reconcile the approved decisions. They do not close the open owner/evidence items in `REMAINING_OWNER_APPROVALS.md`, approve A-01, authorise production identity/signing, or authorise app implementation. The detailed source sections remain the source for all unaffected requirements and test definitions.
