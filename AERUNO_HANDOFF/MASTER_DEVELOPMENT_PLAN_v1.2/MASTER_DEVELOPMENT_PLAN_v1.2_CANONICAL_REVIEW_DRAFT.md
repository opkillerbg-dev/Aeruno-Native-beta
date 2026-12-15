# AERUNO Native — Master Development Plan v1.2
## Canonical consolidated review draft

**Document state:** owner-approved and frozen v1.2 baseline as of 13 December 2026 (A-01).  
**Decision baseline:** 13 December 2026.  
**Repository source baseline:** `5bc619056b6789d5b54dca19c010c14354017428` (`main`, before Stage 1 documentation consolidation).  
**Architecture:** Path A — Kotlin + Jetpack Compose.  
**Product scope:** private, single-user Android app for personal use.

---

## Authority and reading rules

This is the **single consolidated review copy** for AERUNO v1.2. It brings the detailed §1–§16 plan, dated owner decisions, authoritative amendments, current §§17–23, open approvals and supporting appendices into one document. Separate source files remain in the repository for audit history; this is the one current review document.

**Precedence:** (1) dated owner-decision record below; (2) Part II amendments; (3) current §§17–23 in Parts III–V; (4) Part I baseline for requirements/tasks not superseded; (5) Part VI appendices subject to Parts I–V. Where Part I conflicts with Parts II–V, the later and more specific resolution controls. Historical text retained for traceability is not an active requirement where superseded. No OPEN item may be settled by assumption or silence.

**Approval boundary:** A-01 (approval/freezing of the complete v1.2 plan) was explicitly approved by the owner on 13 December 2026. The v1.2 baseline is frozen; M0 is authorised to establish the engineering baseline. The freeze does not authorise changes to still-open owner decisions, production identity/signing, real-data builds, Authority Transfer, cutover or Legacy retirement. P1 and later implementation remain blocked until SG-PRE passes.

## Navigation

- **Part I:** detailed requirements and tasks, sections 1–16.
- **Part II:** authoritative amendments to sections 1–16.
- **Part III:** feature ledger (§17) and risk amendments (§18).
- **Part IV:** owner-decision register (§19) and milestones/gates (§20).
- **Part V:** evidence (§21), traceability/governance (§§22–23), remaining approvals.
- **Part VI:** supporting appendices.

## Status vocabulary

- `[O]` explicit owner decision; `[I]` engineering proposal; `[OPEN]` unresolved choice; `[U]` unverified evidence; `[S]` executed check with named evidence.
- A successful CI build proves only the checks declared in that workflow, not phone behaviour, production signing, Health Connect, GPS, migration or backup restore.
- Silence never approves a proposal or default.

---

# Owner decision source record — 13 December 2026

# AERUNO Native — Owner-approved integration record

**Date:** 13 December 2026  
**Plan:** Master Development Plan v1.2  
**Repository baseline checked:** `d53db87d0c6c9617334b47b1f1f7531869ceab06` (`main`)  
**Authority:** Explicit owner decisions recorded on 13 December 2026. This document is the controlling integration layer for v1.2 until the decisions below are merged into their individual canonical sections.

## 1. Current approval state

Individual decisions listed in this record are approved to the extent stated. **A-01 was subsequently approved by the owner on 13 December 2026; the complete v1.2 plan is now frozen as the baseline for M0.** This approval does not approve any other open proposal or close any evidence gate.

Apply the newest dated owner decision record together with this integration record. Where an older plan section, checklist, handoff note or historical document says that one of these decisions is OPEN, unapproved, adopted by silence, or has a conflicting value, this 13 December record controls. Historical documents remain useful evidence but are not the current decision register.

## 2. Project scope and authority

- AERUNO is a private, single-user Android app for personal use. Public release, Play Store distribution, commercial operation and multi-user features are outside the present scope.
- Android platform rules, permissions, signing requirements, storage restrictions and backup-transport limits still apply.
- A-02: **YES** — silence never approves a proposal or default.
- A-03: **YES** — apply only approved changes and genuinely mechanical corrections.
- A-04: **YES** — accept the carried-forward decision register, with the individual statuses updated in this record.
- A-01: **APPROVED / FROZEN (13 December 2026)** — owner explicitly approved the complete reconciled v1.2 plan in chat. Material changes require a dated owner-controlled amendment.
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
| GC-09 | **CLOSED by A-01 (13 December 2026)** — the owner approved and froze the complete v1.2 plan. |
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
11. Whole-plan v1.2 approval and freeze (A-01) — **completed 13 December 2026**.
12. N04 phone-check result and S1 performance comparison.

## 10. Work sequence after this update

1. Merge this controlling decision layer into the relevant canonical sections and feature ledger; remove superseded status wording without deleting historical evidence.
2. Regenerate the combined plan and check section references, requirements, task/test IDs, gate dependencies and generated counts.
3. The owner reviewed and explicitly approved/froze the complete reconciled v1.2 plan (A-01) on 13 December 2026; independent technical consistency checks remain in the M0 evidence work.
4. A-01 is approved. Complete the M0 work and SG-PRE evidence before beginning P1 product implementation.

**Status:** individually recorded approvals are current; the master plan is not approved/frozen; no application or Legacy changes are authorised.


---

# Part I — Detailed requirements and task baseline (sections 1–16)

# Detailed requirements and task baseline — sections 1–16

**Status:** Integrated working draft. Part 3 (sections 17–23), final integration, independent full-plan review and owner approval remain pending. Not frozen.

---

# AERUNO Native — Master Development Plan v1.2

**Status:** INTEGRATED WORKING DRAFT (sections 1–4). Not final and not frozen; Part 3, full-plan review and owner approval remain pending. **Integrated edition (7 Dec 2026):** sections 1–4 with the audit-correction amendments and the Part 1 H5 and Part 2 integration amendments applied. The 3 Dec 2026 text is kept unchanged as a historical original.
**Date:** 3 Dec 2026; integrated 7 Dec 2026. **Supersedes:** v1.1 (Claude doc, rev 16, 30 Nov 2026), which stays unchanged as historical evidence.
**Proposed repo path:** `AERUNO_HANDOFF/MASTER_DEVELOPMENT_PLAN_v1.2/README.md`. Nothing in the repo was modified, built, zipped or committed to produce this file. **Namespaces.** `D1…D26` and `O1…O7` are decision-register IDs; the independent audit's findings are `AUD-C1…AUD-F6`. Never match one set to the other by number.

**Evidence tags.** [V] verified from source or file, path named · [S] actually run, with what was run · [D] documented by an authoritative source, link and date checked · [O] explicit owner decision · [I] recommendation or inference · [U] unknown or untested, with the test that settles it. A test that exists but has not run is never [S].

**Change control (freeze rule).** After approval this plan is frozen. New findings go to `docs/ENGINEERING_DECISION_LOG.md` (proposed path). A plan revision is justified only when a finding materially changes (1) architecture, (2) data safety or integrity, (3) the authority model, or (4) the critical path. Everything else is an engineering-log entry.

---

## 1. Executive summary and final architecture

**Objective.** One reliable, polished, offline-first native Android fitness app that completely replaces the Legacy app, safely migrates its useful history once, and becomes the only maintained product.

**Final architecture in one view.**

```
Legacy (frozen, read-only reference)
   | official export (backup v2 JSON, one-time)
   v
Importer rules (:domain, pure Kotlin) --> provenance + deterministic IDs
   v
Room  (source of truth for ALL portable data and settings)
   |-- aeruno.db         programmes, progress, logs, runs, steps,
   |                     settings, import_meta, authority, import_job,
   |                     at_attempt, at_post_commit
   '-- aeruno_routes.db  route points only (privacy + size isolation)
DataStore / small files : device-local state only (never authoritative
                          for portable data)
Bootstrap mirror        : non-authoritative cache of boot-critical
                          portable settings (first frame)

Backup layer A (AERUNO-managed): rolling app-private snapshots,
   manual export, scheduled SAF export, restore with preview
Backup layer B (Android Auto Backup): supplement only
Authority Transfer (AT): one explicit, audited, persisted gate
   (same-day, immutable authority record, idempotent post-commit tasks,
   rehearsal in a separate store: sections 7 and 12.3)
Identity: final production app ID + stable production key from the
   first build that holds real data; debug/spike builds disposable
```

**Four product stages.**
1. **Native Beta with Authority Transfer.** Pre-AT builds use disposable data. AT happens only after every gate passes. After AT, Native owns all new data.
2. **Release 1 candidate.** Required features complete, remaining migration and feature work accounted for, hardening and real-device validation done.
3. **Cutover acceptance.** Native-only operation verified; integrity, parity, backup and restore acceptance complete; explicit owner approval.
4. **Legacy retirement.** Final legacy export archived twice; every absent-field disposition recorded; observation period complete; owner authorises uninstall. The Legacy reference source stays in the repo permanently as the golden-test oracle.

**What changed in the plan, in one paragraph.** v1.2 adds a global Authority Transfer with a persisted audit record, provenance-based add-only imports, Room as the home of portable settings (D23), two complementary backup layers (D26), a production-identity first real-data build, a security-split update pipeline, a P10a/P10b split with all history-dependent derived values verified before AT, and two stages after Release 1 (cutover acceptance, retirement). Details: section 23.

**What is genuinely blocked on the owner.** Seven gates, all with a recommendation and a deadline (section 19): package name (G-ID), signing-key custody (G-KEY), route-data backup policy (G-PRIV, default adopted unless objected), usage inventory (G-USE), absent-field dispositions (G-DISP), AT approval and cutoff day (G-AT), retirement approval (G-RET). G-RECOV is a sub-decision of G-DISP (one disposition method per field), so the count stays seven. Part 2 adds product decisions that are not gates: OD-01 to OD-12 (among them OD-06, how the AT day's steps are counted, and OD-12, the scheduled-export privacy and encryption policy), and D6 is split into a primary direction (Health Connect preferred, directed by the owner's requirement [OR]) and an evidence-gated fallback ([OPEN], OD-03). Open decisions are listed with their deadlines in section 19; none is resolved by this plan. **Nothing blocks starting P0 except approving this plan.**

---

## 2. Decisions already made by the owner [O]

| ID | Decision | Source |
|---|---|---|
| O1 | Path A: native Kotlin and Jetpack Compose | `AERUNO_HANDOFF/OWNER_ARCHITECTURE_DECISION_2026-11-23.md` |
| O2 | Legacy stays untouched and available until retirement is approved | same; owner instruction |
| O3 | Forest palette; Big Shoulders Display Black, Instrument Serif Italic, Inter | `AERUNO_HANDOFF/CURRENT_DESIGN_STATE.md` |
| O4 | Variant C ×1.14 for designated hero uses | same |
| O5 | Session-pill timer: Big Shoulders Display Option 2 | `AERUNO_HANDOFF/TIMER_FONT_DECISION_2026-11-21.md` |
| O6 | Five tabs: Today, Plan, Train, Progress, Me | same |
| O7 | G01 Task 1 and Task 2 approved; closed-day semantics per section 15 (E12). Settles v1.1 D5 | `design/plan-screen/G01_V06.1C_TASK_1_2_APPROVED_STATUS_2026-11-29.md` |
| D9 | Forest is the production identity; tokens are theme-ready. Second palette is test-only | owner review |
| D14 | Four stages; 34-row feature ledger; no feature silently dropped | owner review and instruction |
| D15 (part) | Update-ZIP workflow preserved where it remains safe | owner instruction |
| D16 | Compose-first; HTML by exception; Task 3 is spec, tested month grid, Compose | owner review |
| D23 | Room is the source of truth for portable data and settings. DataStore only for device-local state. Native export must include Room settings | owner decision |
| D24 | One global Authority Transfer. Legacy frozen then retired. One historical migration. No continuous sync | owner decision |
| D25 | Legacy retirement is a separate final stage | owner decision |
| D26 | Both backup layers: AERUNO-managed and Android Auto Backup (supplement) | owner decision |
| D1/D19 (reframed) | First real-data build uses the final production application ID and a stable production signing key. No `.beta` ID for the authoritative build. Package name is an owner gate | owner instruction |
| D17/D18 (principles) | Read-only preflight separated from privileged apply; no untrusted code with write or signing privileges; `.github/workflows/` outside normal zips by default | owner instruction |

Everything else in section 19 is either a default adopted when this plan is approved (revocable before its deadline) or a genuine owner gate. **Approving v1.2 is not the same as approving a default's alternatives**: each default states its deadline. **"Frozen" (O2, D24)** means a read-only reference in the repository and a golden-test oracle; it does not stop Legacy's installed Android services (step counting, reminders, widgets), which are shut down by an operating-system procedure after the transfer (Part 2 ATX-13 to ATX-16).

---

## 3. Current verified repository state (re-audit, 3 Dec 2026)

**Did anything change since the v1.1 audit?** The uploaded ZIP `Aeruno-Native-beta-main__12_.zip` is the only upload, dated 29 Nov 2026, SHA-256 `93c08857c188a76d3404a3be0b41331ee834306df5326335b6c626ffb6f31018`, 667 entries [V]. It is the same file audited for v1.0 and v1.1, so all [V] source facts below still hold for that snapshot. The GitHub archive comment records commit `f96535a1d9c10e1f6a95aa979db76d7d0804e8bf` [V, `unzip -z`]; the later `__13_` ZIP has the same SHA-256 according to Part 1's author. **Pinned-archive re-check (6 Dec 2026).** The independent audit examined `Aeruno-Native-beta-f96535a1d9c10e1f6a95aa979db76d7d0804e8bf.zip` (SHA-256 `6403d22d4259dd794b1e2c6dc25f972c50e8d5d9e3632718b1e3e26f5d50e595`, 667 entries, comment equal to the commit); the git blob SHAs of the six fingerprinted files matched [S, `git hash-object` on a scratch copy]. The two archives are different bytes, so that their contents are identical is [U] (U-SRC-2: a per-file SHA-256 manifest of all 667 entries on both). **Whether the GitHub repository moved on after 29 Nov is [U]** (U-SRC-1); P0.1 starts by diffing the live default branch against commit `f96535a…`.

**Native source and build [V].**
- 10 Kotlin files, 1,153 lines under `app/src/main/java/com/aeruno/nativeprototype/`: theme (`ui/theme/`), Haze glass (`ui/glass/`), three test screens (`ui/topblur/` N04, `ui/cardtest/` N03, `ui/specimen/` N02). Only `TopBlurTestScreen` is wired in `MainActivity.kt`. No product logic.
- No tests, no Gradle wrapper, no ViewModel, navigation, Room, DataStore, WorkManager, serialization or test libraries (`gradle/libs.versions.toml`, `app/build.gradle.kts`).
- Baseline kept: Kotlin 2.3.0, AGP 8.13.2, Compose BOM 2026.05.00, activity-compose 1.13.0, Haze 1.7.2, compileSdk and targetSdk 36, minSdk 31, JVM 17, Gradle 8.13 installed by CI.
- Manifest: no permissions, no services or receivers, no launcher icon, `allowBackup="false"`, no `dataExtractionRules`.
- Locked but unimplemented: Variant C scaling, timer face (Inter Bold in code), theme roles (flat constants in `Color.kt`). `Brass` is used by no screen but is referenced as the Material `tertiary` colour in `ui/theme/Theme.kt:15` [V, audit 6 Dec 2026].

**Workflows [V, re-read 3 Dec 2026].**
- `.github/workflows/apply-update.yml`: push touching `update.zip` (`on: push: paths: ['update.zip']`, **no `branches` filter**) → one job with `contents: write` and `actions: write`; Python extracts files (rejects `..`, absolute paths, backslashes, `.git`, key-like names; skips `.github/` with a warning), commits with `[skip ci]`, removes `update.zip`, then runs `gh workflow run build.yml` up to 3 times. It runs **no Gradle and no zip-supplied code**: the privileged job copies bytes only. No deletion support. No secrets. **It has no protected-path list**, so a ZIP can overwrite `AERUNO_HANDOFF/legacy-reference/**` [V, audit 6 Dec 2026; Part 2 CI-17].
- `.github/workflows/build.yml`: push to `main` (ignores `**.md`, `docs/**`, `update.zip`) and manual; `contents: read`; key-file guard on tracked files; `assembleDebug`; asserts package `com.aeruno.nativeprototype` and minSdk 31 with `aapt2`; fresh debug key every build; artifact `aeruno-native-debug-apk`. No tests, no lint.
- `.github/workflows/delete-files.yml`: manual, dry run by default, confirmation phrase, `permissions: {}` at top, `contents: read` preview job and a separate write job; refuses protected paths including `app/`, `gradle/`, `.github/` and `AERUNO_HANDOFF/legacy-reference` [V]. Legacy is therefore protected against deletion but not against overwrite by the apply workflow.
- No script that generates `update.zip` exists in the repo [V search]. The owner's generator was not supplied [U]; P0.4 makes the preflight independent of how the ZIP was made, so nothing blocks on it.
- The Legacy copy at `AERUNO_HANDOFF/legacy-reference/.github/workflows/apply-update.yml` additionally supports `DELETE.txt` and token-based `.github/workflows/*.yml` updates through the secret `ARYA_PAT` [V]. Whether that secret exists in the native repo is [U]; settled in P0.9 by the owner reading the repository's Actions secrets list (names only) [O]. The native `apply-update.yml` uses no secret [V].
- `build.yml` and the apply message say the repo is public [V]; GitHub Environments with required reviewers are available for public repositories on all current plans [D, fetched 4 Dec 2026, section 11.6 with URLs]; whether this repository is public today and whether an Environment pauses a job are [U] (T-CI-ENV-01 to 03).

**Legacy reference [V, S].** 69 JS files under `web/` and 15 Java files under `native/java/` (counted 3 Dec 2026 and again 6 Dec 2026 [S]; the earlier counting rule was not recorded); backup v2 format and import rules in `AERUNO_HANDOFF/legacy-reference/web/js/core/data-io.js`; storage in `core/store.js`; 16 of 16 legacy Node test files pass [S by the plan's author, 29 Nov and again 3 Dec 2026, Node v22.23.5, scratch copy; not re-run in the 6 Dec audit, U-SRC-3]; Python UI tests not run.

**Contradictions between the repository, v1.1 and the owner decisions, and their resolution.**

| # | Conflict | Resolution in v1.2 |
|---|---|---|
| 1 | v1.1 H3b and D19: Beta used `<ID>.beta`; owner: real-data build uses the production ID | Section 10: production ID and key from the first real-data build; `.debug` and `.spike` only for disposable builds |
| 2 | Manifest `allowBackup="false"` [V] and v1.1 D3 (no cloud restore) vs D26 | Section 9: `allowBackup="true"` plus `dataExtractionRules`; Auto Backup is a supplement |
| 3 | v1.1 F5: settings in DataStore vs D23 | Section 5: Room authoritative; DataStore device-local only |
| 4 | v1.1 H6: reading legacy storage 'not allowed [O]' over-read the owner's rule | Section 8: reading legacy storage is a separate owner-approved recovery method (G-RECOV), not forbidden, not automatic |
| 5 | v1.1 K stages (Beta, Release 1, cutover) vs four stages with AT and retirement | Section 16 |
| 6 | v1.1 P10 single phase after M5 | P10a (before AT) and P10b (after AT); history-dependent work moved before AT |
| 7 | v1.1 D17: run tests inside the privileged apply job; D18: token-based `.github/` by zip | Section 11: read-only preflight job, bytes-only apply job, workflows outside zips by default |
| 8 | `AGENTS.md` Part 2 still contained prototype-era restrictions on credentials, mock-only scope and one-card sequencing; `START_HERE.md` carried outdated prototype-identity wording; the Path A companion and architecture notes had to be aligned with D23 and the wider product scope [V] | P0.6 records the active rules: no credentials in source or update ZIPs; only the designated signing job may receive an Environment secret after owner approval; v1.2 governs product scope and task order; Room owns portable data/settings and DataStore is device-local (D23) |
| 9 | `build.yml` hard-codes `com.aeruno.nativeprototype` | Per-build-type ID assertions (P0.4) |
| 10 | v1.1 R1 scope counts not derived from the ledger | Section 17: counts derived by rule |
| 11 | v1.1 GPS T2 mixed with T1 and depended on speed | Section 12: four independent measures T1 to T4 |
| 12 | Stale doc items listed in v1.1 B9 still present in the snapshot | P0.6 |
| 13 | V11 H6 lists `v2` as a preference Legacy already drops | `restorePrefs` whitelists `v2` (0 or 1) [V]; source wins (Part 1 K14) |
| 14 | V11 H1: streak definition location unknown | Found: `LEG/web/js/core/plan-ui.js` `stats()` and a duplicate `streakNow()` in `LEG/web/js/features/readiness.js` [V] (Part 1 8.4) |
| 15 | Legacy application ID: `com.arya.fit3` in the handoff, `com.arya.fit` in `LEG/capacitor.config.json` | Both are right in their place: Legacy CI defaults `APP_ID` to `com.arya.fit3` and patches it over the Capacitor `appId` `com.arya.fit`, which is the code namespace [V `LEG/.github/workflows/build.yml`]. The ID installed on the owner phone is confirmed once with `adb` [U, non-blocking] (AUD-C2) |
| 16 | Cloud-backup quota: Auto Backup page says 25 MB, backup-testing page says 2 MB from Android 12 | Two current official pages disagree [D]; Layer B is designed to the stricter bound; S-QUOTA settles it (Part 1 A6, 9.5) |
| 17 | V11 option C ("snapshots, no service") assumed the step counter keeps counting while no app listens | Current Android documentation says the sensor should count only while a listener is registered [D, Part 2 12.2.3]; option C is unverified and not pre-selected |
| 18 | "Recording API" is used for two things | The Android Recording API on mobile (needs Google Play services; an allowed fallback candidate, OD-03) is distinct from the deprecated Google Fit APIs, which the owner excluded [OR] (Part 2 R-FIT-DEP) |
| 19 | Part 1 treated `rsum.t` as a run's start; v1.1 and the handoff say nothing | `rsum.t` is the run's end (commit) time: `core/timers-run.js:121` passes `t: Date.now()` when saving [V, audit 6 Dec 2026] (Part 1 7.3) |

---

## 4. Architecture and module responsibilities

**Modules.** `:app` (Android) and `:domain` (pure Kotlin/JVM, no Android imports). The design system remains a package inside `:app` until a second consumer exists. [I, unchanged from v1.1]

| Area | Lives in | Responsibility |
|---|---|---|
| Day model, progress, calendar, `MonthGrid` | `:domain` | Canonical rules (section 15, task P1.2) |
| Settings registry definitions | `:domain` (`settings/`) | Keys, types, defaults, validation, class (portable or device-local), legacy mapping |
| Provenance, deterministic IDs, import rules, repair rules | `:domain` (`importer/`) | Pure functions; the most tested code in the project |
| Authority rules (cutoff, classification, anti-rollback, AT state machine and invariants) | `:domain` (`authority/`) | Pure; zone-aware (Part 2 ATX-01 to ATX-12, P1.13) |
| Steps rules (day ranges, source policy, finalisation, arming, AT-day policy) | `:domain` (`steps/`) | Pure; injected `Clock` (Part 2 12.2, STP-22 to STP-26) |
| Export format and registry | `:domain` (`exportfmt/`) | Manifest, per-table DTOs, completeness registry |
| Legacy engines (plangen, levelcalc, retest, coachcalc, runcalc, gpx, loads, exdb, nudges, readiness, progression, prs) | `:domain` | Ported with golden tests |
| Room databases, DAOs, repositories | `:app` (`data/`) | Persistence, transactions, provenance write paths |
| DataStore, bootstrap mirror | `:app` (`data/device/`) | Device-local state only |
| Backup managers (snapshot, export, restore, validity contract, privacy gate) | `:app` (`backup/`, `backup/privacy/`) | Layer A (Part 2 BKX-01 to BKX-06) |
| Layer B payload writer, extraction rules, optional BackupAgent | `:app` (`backup/auto/`, `res/xml/`) | Layer B |
| RunService, run spool and drainer, StepSource, arming check, notifier, alarms, voice | `:app` (`platform/`, `platform/steps/`, `data/spool/`) | Android services behind interfaces (Part 2 GPS-09 to GPS-14) |
| UI, navigation, theme | `:app` (`ui/`) | Compose, UDF |
| Spike code | `:app` (`src/spike/`) | `spike` build type only |
| Tooling outside the app | `tools/` | `tools/update/`, `tools/ci/` (Part 2 section 11), `tools/oracle/` (golden generation), `tools/redact/` (RF1), `tools/fixtures/` (F01 to F13), `tools/census/` (Legacy census, Part 2 LGX-02). Never part of the APK |

**Rules.** The only mutation path to Room rows that carry provenance is the repository layer (tests enforce it, section 6). No repository or DAO leaks to UI. `:domain` has zero Android imports, enforced by the build. Time uses `java.time` with an injected `Clock`.

---

# AERUNO Native — Master Development Plan v1.2 — PART 1 (sections 5–9)

**Status:** PART 1 OF 3. CLEAN INTEGRATED WORKING DRAFT (sections 5–9). Not final and not frozen; Part 3, full-plan review and owner approval remain pending. **Integrated edition (7 Dec 2026):** Part 1 with the audit-correction amendments (`AERUNO_HANDOFF/MASTER_DEVELOPMENT_PLAN_v1.2/SUPPORT/PART1_INTEGRATION_NOTES_APPLIED_2026-12-07.md`) and Part 2's integration amendments applied, and identifiers harmonised with the audit-corrected Part 2. The 3 Dec 2026 text is preserved separately as a historical original. No owner decision was made or changed; engineering proposals stay [I], open decisions stay [OPEN].
**Date:** 3 Dec 2026; integrated 7 Dec 2026. **Continues:** sections 1–4 (`AERUNO_HANDOFF/MASTER_DEVELOPMENT_PLAN_v1.2/01_SECTIONS_1-4_INTEGRATED.md`). **Covers:** 5 Settings · 6 Room, DataStore, provenance, repair and undo · 7 Authority Transfer · 8 Migration · 9 Backup and restore (both layers).
**Planning only.** Nothing in the repository was modified, built, zipped or committed to produce this file. **Part 2 is normative** for the Authority Transfer execution contract (Part 2 12.3, ATX), backup validity and privacy timing (12.4, BKX) and the Legacy migration contracts of 12.5 (LGX); this part states them in summary and cites the Part 2 ID.

---

## Part 1 conventions (moves to Appendix A at integration)

**Evidence tags** are those defined in the v1.2 header: [V] verified in a named file · [S] actually run, with what was run · [D] documented by an authoritative source, URL and date checked · [O] explicit owner decision · [I] recommendation or inference · [U] unknown or untested, with the test that settles it. A test that exists but has not run is never [S].

**Evidence basis for Part 1 (3 Dec 2026).**
- Repository snapshot [V]: uploaded `Aeruno-Native-beta-main__13_.zip`, SHA-256 `93c08857c188a76d3404a3be0b41331ee834306df5326335b6c626ffb6f31018`, 667 entries, file dates 2026-11-29, no `.git` directory. This SHA-256 is **identical** to the `__12_` ZIP audited in section 3, so the snapshot is unchanged [V by this part's author]. The ZIP comment (GitHub archive) records commit `f96535a1d9c10e1f6a95aa979db76d7d0804e8bf` [V, `unzip -z`]. Whether the live default branch has moved since is [U] (U-SRC-1); P0.1 settles it. **Pinned-archive re-check (6 Dec 2026, independent audit):** `Aeruno-Native-beta-f96535a1d9c10e1f6a95aa979db76d7d0804e8bf.zip`, SHA-256 `6403d22d4259dd794b1e2c6dc25f972c50e8d5d9e3632718b1e3e26f5d50e595`, 667 entries; the six fingerprinted blobs matched [S, `git hash-object`]. The two archives are different bytes, so content equality is [U] (U-SRC-2: a per-file SHA-256 manifest of all 667 entries on both).
- Legacy engines [S]: 16 of 16 `LEG/tests/*.test.js` files pass, Node v22.23.5, scratch copy, 3 Dec 2026. Python UI tests were not run. The run is the author's; it was not repeated in the 6 Dec audit (U-SRC-3; CI repeats it, Part 2 CI-18).
- Android documentation [D, fetched 3 Dec 2026]: Auto Backup `https://developer.android.com/identity/data/autobackup.md.txt`; backup testing `https://developer.android.com/guide/topics/data/testingbackup` (canonical `/identity/data/testingbackup`, page dated 2026-02-26); `PeriodicWorkRequest` `https://developer.android.com/reference/androidx/work/PeriodicWorkRequest.html`; persistable URI grants (AOSP text, mirrored) `https://learn.microsoft.com/en-us/dotnet/api/android.content.contentresolver.takepersistableuripermission?view=net-android-37.0`.

**Path abbreviations.** `LEG` = `AERUNO_HANDOFF/legacy-reference/`. `DIO` = `LEG/web/js/core/data-io.js`. `V11` = the v1.1 master plan (`HISTORY/MASTER_PLAN_v1.1.md` in the handoff pack), unchanged. `V12P` = v1.2 sections 1–4.

**Identifier families used in Part 1 (all stable; Parts 2 and 3 cite them).**

| Family | Meaning | Range |
|---|---|---|
| SET, DAT, PRV, REP, ATR, MIG, BAK | Normative requirements (MUST, SHOULD) for settings, data, provenance, repair, authority, migration, backup | numbered per section |
| K01–K40 | The 40 whitelisted legacy preference keys | section 5.5 |
| UK01–UK09 | Known legacy preference keys outside the whitelist | section 5.6 |
| NS-n, DL-n | Native-only portable settings; device-local keys | section 5.7 |
| M01–M26 | Legacy entity rows of the migration matrix | section 8.2 |
| AL01–AL21 | Known Absent, Lossy or Dropped legacy fields | section 8.3 |
| T-xxx-nn | Proposed tests. All are proposed; none has run | per section |
| SG-PRE, SG-BETA, SG-AT, SG-NB, SG-R1C, SG-CUT, SG-RET | Stage gates (defined in section 16, Part 2): disposable pre-AT builds, Beta readiness, Authority Transfer, post-AT Native-only Beta, Release 1 candidate, cutover acceptance, Legacy retirement | section 16 |
| G-ID, G-KEY, G-PRIV, G-USE, G-DISP, G-AT, G-RET | Owner decision gates from V12P section 1 (defined in section 19, Part 3) | section 19 |
| ATX, BKX, LGX (and T-ATX, T-BKX, T-LGX, T-LEG-D) | Authority Transfer execution contract, backup validity and privacy timing, Legacy source facts and migration contracts. Defined in Part 2 sections 12.3 to 12.5; all engineering proposals [I] | Part 2 |
| IDN, CI, GPS, STP, QA, OD-nn, P-tasks | Identity, CI, GPS, steps, QA requirements, open owner decisions and phase tasks | Part 2 |

Stage gates (SG-) and owner gates (G-) are different objects. A stage gate is a set of measurable conditions. An owner gate is a decision only the owner can make.

**Two namespaces that must never be matched by number.** Decision-register IDs (`D1…D26`, `O1…O7`) are the owner-decision and recommendation IDs of V11 and V12P. Audit-finding IDs are `AUD-C1…AUD-C10`, `AUD-D1…AUD-D7`, `AUD-E1…AUD-E5`, `AUD-F1…AUD-F6` (the independent audit of 6 Dec 2026). `AUD-D1` (step baseline) is unrelated to V11's `D1` (production ID).

**Ledger references.** "L7" means feature-ledger row 7 of the 34 rows (V11 Appendix 3; the v1.2 ledger is section 17).

## Ambiguities found in the inputs and how Part 1 resolves them

| # | Ambiguity or conflict | Resolution used here |
|---|---|---|
| A1 | The prompt lists Part 1 topics as "settings, data model/provenance, migration, AT, both backup layers". V12P cross-references fix section 5 = settings, 6 = provenance, 8 = migration and legacy-storage recovery, 9 = backup. Section 7 is therefore Authority Transfer | 5 Settings · 6 Data model and provenance · 7 Authority Transfer · 8 Migration · 9 Backup. V12P sections 1–4 cannot change, so their cross-references win over the prompt's list order |
| A2 | V12P section 1 says "seven" owner gates; V12P conflict 4 names an eighth, G-RECOV | G-RECOV is a sub-decision of G-DISP (one disposition method per field). The count stays seven. Integration should add this one sentence to section 1 |
| A3 | V11 H6 lists `v2` as an unwhitelisted pref that Legacy already drops | `DIO restorePrefs` whitelists `v2` (0 or 1) [V]. Source wins (K14) |
| A4 | V11 H1 says streak definition location is unknown | Found: `LEG/web/js/core/plan-ui.js` `stats()` and a duplicate `streakNow()` in `LEG/web/js/features/readiness.js` [V] (section 8.4) |
| A5 | V11 H3 and the handoff give the Legacy app ID as `com.arya.fit3`; `LEG/capacitor.config.json` says `com.arya.fit` | **Resolved at source level [V]:** Legacy CI defaults `APP_ID` to `com.arya.fit3` and patches it over the Capacitor `appId` `com.arya.fit`, which is the code namespace (`LEG/.github/workflows/build.yml`; `AERUNO_HANDOFF/DATA_AND_MIGRATION.md` section 4). The workflow accepts an `app_id` input, so the ID installed on the owner phone is confirmed once with `adb shell pm list packages` [U, non-blocking; S-RECOV]. It matters only for recovery and the optional stopped-state check (Part 2 ATX-18) |
| A6 | Cloud-backup quota: the Auto Backup page says 25 MB per app; the backup-testing page says "2 MB for cloud backup" in Android 12 and higher | Two current official pages disagree [D]. Layer B is designed to the stricter bound (section 9.5) and a quota spike settles it (S-QUOTA) |
| A7 | Legacy day-to-date mapping | `START` is set per plan from `plan.start` (`YYYY-MM-DD`); day index i is `start + i` calendar days [V `LEG/web/js/core/state.js` `setPlan`, `todayIdx`] |
| A8 | The audit's data-integrity findings and the V11 decisions both carry the labels D1 to D6 | Audit findings are written `AUD-xx` everywhere; decision-register IDs keep their numbers |
| A9 | Part 1 (3 Dec) read `rsum.t` as a run's start instant and listed six outside keys | Re-read in the pinned source on 6 Dec: `rsum.t` is the run's **end** time; `reps` pairs are `[dayIdx, reps]`; `born` has a writer; nine outside keys (UK01 to UK09) and 21 AL rows exist (Part 2 LGX-03, LGX-05 to LGX-07) |
---

## 5. Settings: registry, classification and legacy mapping (D23)

**Objective.** One registry decides, for every setting, where it lives, whether it travels in backups, how it is validated, what it defaults to and which legacy key feeds it. **Why.** D23 makes Room the source of truth for portable data and settings, and DataStore device-local only. Without a registry the two stores drift and backups silently miss settings. **Unblocks.** The export format (9.3), the importer (section 8), the restore protocol (7.7) and the settings UI. **Needed by.** SG-PRE for the registry code; SG-BETA for the completeness guard; SG-AT for every K row imported and approved.

### 5.1 Requirements

| ID | Requirement |
|---|---|
| SET-01 | MUST: the Room table `setting` (database `aeruno.db`) is the only authority for portable settings. No code path reads a portable setting from DataStore as its truth |
| SET-02 | MUST: the registry is code in `:domain` (`settings/`). UI, importer, export, restore and tests all read it. Keys are `area.name` in snake case. A rename needs a registry entry `renamedFrom` |
| SET-03 | MUST: every key has exactly one class: PORTABLE (Room, exported, restored), DEVICE_LOCAL (DataStore, never exported) or DERIVED (read from the OS each time, never stored as truth) |
| SET-04 | MUST: every key has a type and a validator. An invalid imported value becomes the default and appears in the import report. Nothing is silently coerced and nothing crashes |
| SET-05 | MUST: defaults live in registry code. An absent row means "default". Rows exist only for a user choice or an imported value. A later change of default therefore reaches users who never chose |
| SET-06 | MUST: `setting` rows carry the provenance block (6.2). After AT a standard import cannot overwrite a natively set value |
| SET-07 | MUST: the export-completeness guard (5.9) fails the build when a PORTABLE key or a Room table is missing from the export registry |
| SET-08 | MUST: legacy preference values with no typed destination are kept verbatim in `import_meta` (cap 64 KB per value, 1 MB total [I]). Unknown keys are listed in the import preview and report. They never block an import and are never silently dropped |
| SET-09 | MUST: restore and import run the post-restore effects in 5.8 (permissions, reminders, schedules, step baseline) |
| SET-10 | MUST: a bootstrap mirror, if used, is non-authoritative and is reconciled from Room (5.10) |
| SET-11 | MUST: a setting that names a device resource (URI grant, file path, alarm ID, notification channel state, step counter value, permission state) is DEVICE_LOCAL or DERIVED, never PORTABLE |
| SET-12 | MUST: `backup.schedule.frequency` accepts only `off` until NS-08 `backup.privacy.recorded` is true. The registry validator and the repository both refuse it (Part 2 BKX-05; test `T-BKX-06`) |

### 5.2 Classification rule (apply to any new setting)

| Question | If yes |
|---|---|
| Would the owner expect it on a new phone after restore? | PORTABLE |
| Does its value only make sense on this device or this boot (URI grant, step counter, alarm registration)? | DEVICE_LOCAL |
| Can the OS tell us the truth at any time (permission granted, notification enabled)? | DERIVED |
| Is it a cache of a PORTABLE value? | Not a setting. A non-authoritative mirror (5.10) |

### 5.3 Registry entry shape [I]

```kotlin
// :domain  settings/SettingDef.kt   (proposed path)
data class SettingDef<T>(
  val key: String,                   // "run.auto_pause"
  val type: SettingType<T>,          // Bool, IntRange(a,b), DoubleRange, Enum, TimeOfDay, TriState, JsonBlob
  val default: T?,                   // null = unset
  val cls: SettingClass,             // PORTABLE | DEVICE_LOCAL | DERIVED
  val legacy: List<LegacyMap>,       // legacy key, transform, rule version
  val restoreEffect: RestoreEffect?, // REARM_REMINDER, RECHECK_PERMISSION, PAUSE_UNTIL_REPICK ...
  val sinceSchema: Int,
  val renamedFrom: List<String> = emptyList(),
)
```

Room table [I; reconciled with 6.2 and 6.3, Part 2 LGX-09]: `setting(id TEXT PRIMARY KEY, key TEXT NOT NULL UNIQUE, value_json TEXT NOT NULL, type TEXT NOT NULL, + provenance block)`. `id = UUIDv5(setting ␟ nativeKey)` for **every** origin (the key is unique, so one row per key and no duplicate between a Native-set and an imported value). Raw legacy values: `import_meta(id TEXT PRIMARY KEY, import_job_id TEXT, kind TEXT, legacy_key TEXT, value_json TEXT, size_bytes INTEGER, reported_at INTEGER)` with `kind` in `raw_pref`, `unknown_pref`, `unknown_field`, `lossy_note`. `import_meta` is an infrastructure table: append-only, no provenance block, `id = UUIDv5(import_meta ␟ importJobId ␟ legacyKey)` (6.1, 6.3).

### 5.4 What is portable and what is not (summary)

| Class | Store | Contents | Exported |
|---|---|---|---|
| PORTABLE | Room `setting` | the 16 typed keys fed by K rows, plus NS-01 to NS-08 | yes |
| PORTABLE data (not settings) | Room tables | the 14 data keys (K01, K26, K27, K29 to K39) | yes |
| Raw legacy | Room `import_meta` | the 10 raw-only keys, UK rows, unknown keys | yes |
| DEVICE_LOCAL | DataStore | DL-01 to DL-15 | no |
| DERIVED | OS | permission and channel state | no |

### 5.5 Legacy preference key register K01–K40 (complete)

Source for every rule: `DIO restorePrefs` and `syncPrefs` [V]. Defaults come from `syncPrefs` (toggle defaults), `sgoal()`, `PR.spm||160` and the store initialiser [V]. Labels come from `LEG/web/index.html` [V]. Legacy caps (for example "newest 400") are Legacy's own import limits. The Native importer validates ranges and shape and enforces only safety bounds (100,000 entries per collection [I]); it does not truncate to Legacy caps.

**Disposition codes.** OFFICIAL = travels in the official Legacy export (`prefs` is the whole `PR` object, `pack()` [V DIO]) and imports typed. DEFER-Ln = raw copy kept now, typed mapping when ledger row n ships (approved defer). LOSS = no Native consumer; functional loss accepted; raw copy kept in `import_meta`. Every disposition is a proposal [I] until the owner records it under G-DISP. **Phase.** All 40 rows import in P10a, typed or raw. None is silently dropped.

| ID | Legacy key | Meaning, legacy rule, legacy default | Native home (class) | Disposition · ledger |
|---|---|---|---|---|
| K01 | `brain` | Daily check-in: `YYYY-MM-DD` to `{s,e,o}`, each integer 0–2, newest 400 dates. Labels of s, e, o not traced [U]; settled by reading the readiness code and the `T-MIG-03` characterisation at P10a.2 | `daily_checkin` (data) | OFFICIAL · L2 |
| K02 | `snd` | Sound effects (timer chime). 0 or 1. Default on | `audio.sound_effects` | OFFICIAL · L8 |
| K03 | `auto` | Auto rest timer (starts 60 s rest on a strength tick). 0 or 1. Default off | `workout.auto_rest_timer` | OFFICIAL · L7, L8 |
| K04 | `gps` | Run GPS tracking. 0 or 1. Default on | `run.gps_enabled` | OFFICIAL · L13 |
| K05 | `hap` | Haptics. 0 or 1. Default on | `feedback.haptics` | OFFICIAL · L28, L33 |
| K06 | `exi` | Exercise pictures. 0 or 1. Default on | `workout.exercise_pictures` | OFFICIAL · L10 |
| K07 | `exAnim` | 0 or 1. No consumer in current source: found only in the whitelist and `LEG/docs/archive/HANDOFF_through_v150.md` [V grep] | `import_meta` raw | LOSS (dead key) · L28 |
| K08 | `nga` | Goal-reached alert for the step goal. 0 or 1. Default on | `steps.goal_alert` | OFFICIAL · L15, L23 |
| K09 | `ncp` | 0 or 1. Only consumer is the widget payload; no UI toggle. Meaning not traced [U]; settled by tracing the widget payload code (`WidgetKit`) in P10a.2 and reading its value on RF1 (T-MIG-04) | `import_meta` raw | DEFER-L24 |
| K10 | `voi` | Voice cues (says Jog, Walk, each km). 0 or 1. Default on | `audio.voice_cues` | OFFICIAL · L25 |
| K11 | `ap` | Auto-pause (pauses the run timer when still). 0 or 1. Default off | `run.auto_pause` | OFFICIAL · L13 |
| K12 | `met` | Cadence beat (beeps while jogging). 0 or 1. Default off | `run.cadence_beat` | OFFICIAL · L13 |
| K13 | `amo` | Black theme (pure black in dark mode). 0 or 1. Default off | `import_meta` raw | DEFER-L28 (Native is light only today; revisit with D13) |
| K14 | `v2` | 0 or 1. Intro-sheet guard flag. V11 H6 wrongly lists it as unwhitelisted (A3) | `import_meta` raw | LOSS · L28 |
| K15 | `nud` | Nudge configuration object, cleaned by `AxNudge.clean`. Shape lives in `LEG/web/js/features/nudges.js`, not enumerated here [U]; settled by reading `AxNudge.clean` in P1.9 and a fixture in P3.7 (T-MIG-01) | `reminder.nudges` (JsonBlob). Raw until typed | OFFICIAL, typed when L23 ships · L23 |
| K16 | `gls` | Glass look. Boolean. Default true (store initialiser sets true when not boolean) [V] | `import_meta` raw | LOSS, subsumed by `appearance.fx_level` · L28 |
| K17 | `spm` | Cadence-beat target. Integer 100–220. Default 160 | `run.cadence_bpm` | OFFICIAL · L13 |
| K18 | `acc` | Custom accent colour `#rrggbb` | `import_meta` raw | LOSS (single production palette, D9) · L28 |
| K19 | `v2Accent` | blue, ruby, teal, orange or gold. Absent means green | `import_meta` raw | LOSS (D9) · L28 |
| K20 | `v2Theme` | dark, light or system. Default dark | `import_meta` raw | DEFER-L28 |
| K21 | `v2ReduceMotion` | 0 or 1 | `accessibility.reduce_motion` (TriState: absent to system, 1 to on, 0 to off) | OFFICIAL · L33 |
| K22 | `v2Intro` | 0 or 1. Intro shown | `import_meta` raw | LOSS · L28 |
| K23 | `v2Fx` | full, lite or solid. Absent means auto | `appearance.fx_level` (auto, full, lite, solid) | OFFICIAL · L28, L33 |
| K24 | `goal` | Run goal in km, 0.5–42. Absent means plan-driven | `run.goal_km` (nullable) | OFFICIAL · L13, L14 |
| K25 | `skin` | classic, oldmoney, modern, professional, midnight or sunset. Default oldmoney | `oldmoney` maps to Forest (nothing stored). The other five go to `import_meta` raw | OFFICIAL for oldmoney; LOSS for the rest (D9) · L28 |
| K26 | `lvl` | Run level, integer 0–11. Drops one step after 7 idle days; cleared when a plan is generated [V `LEG/web/js` run and plan code] | `run_level_state` (data) | OFFICIAL · L13, L14 |
| K27 | `lrd` | Day number of the last level-affecting run, 0–400 | `run_level_state` | OFFICIAL · L13, L14 |
| K28 | `rmt` | Reminder time `HH:MM`. Absent means no reminder | `reminder.time` (TimeOfDay, nullable) | OFFICIAL · L23 |
| K29 | `sore` | Soreness per muscle id (keys from Legacy `MU`), finite numbers | `soreness` (data) | OFFICIAL · L2, L17 |
| K30 | `routes` | Older route store: day to up to 10 runs to first 520 numeric triples, at least 2 points per run, up to 400 days | `run` and `run_point`, used only when plan routes are missing | OFFICIAL · L14 |
| K31 | `reps` | Manual rep log, predecessor of `setLog`: exercise (name up to 40 chars) to last 400 pairs `[key, reps]`. The `key` is the plan-relative day index: the pair is `[Dn(), reps]` [V `LEG/web/js/core/sheets-views.js:182`, `LEG/web/js/features/progression.js:17`] | `rep_history` (data) | OFFICIAL · L7 |
| K32 | `setLog` | exercise (up to 60 exercises, each name cut to 40 characters) to day (1–3 digits, last 300) to up to 10 integers 0–500 | `set_log` (data) | OFFICIAL · L7, L16 |
| K33 | `wtLog` | Load log, cleaned by `AxLoads.cleanLog` (`LEG/web/js/features/loads.js`) | `weight_log` (data) | OFFICIAL · L7 |
| K34 | `body` | Last 400 entries `[epochMs, weight, waist]` [V source] | `body_log` (data) | OFFICIAL · L16 |
| K35 | `fit` | Last 100 entries `[epochMs, 1 km time, push-ups, score]` [V source] | `fitness_test` (data) | OFFICIAL · L16 |
| K36 | `rd` | Readiness per day: day to `{s,e}`, each 0, 1 or 2 | `readiness_day` (data) | OFFICIAL · L2 |
| K37 | `rdAp` | Applied readiness adjustments: `<planId up to 40 chars>:<day>` to light or rest | `readiness_applied` (data) | OFFICIAL · L2 |
| K38 | `rdOv` | Overrides: ISO date to full, light or rest (last 60) | `readiness_override` (data) | OFFICIAL · L2 |
| K39 | `ds` | Daily steps: ISO date to integer 0–200,000 (Legacy prunes its own store to about 400 days: `LEG/web/js/features/steps-progress.js` `stepsPrune`; its import slice of 500 cannot bind on a Legacy-written store [V]) | `steps_day` (data) | OFFICIAL · L15, L16, L19 |
| K40 | `sg` | Daily step goal 1,000–50,000. Default 8,000 (`sgoal()`) | `steps.daily_goal` | OFFICIAL · L15, L19 |

**Counts [V by construction].** 16 typed settings (K02–K06, K08, K10–K12, K15, K17, K21, K23, K24, K28, K40) · 14 data keys (K01, K26, K27, K29–K39) · 10 raw-only keys (K07, K09, K13, K14, K16, K18, K19, K20, K22, K25). 16 + 14 + 10 = 40. Native defaults equal Legacy defaults for every typed key; the only structural change is the tri-state `accessibility.reduce_motion`.

**Known fidelity risks in the register.**
- `setLog`, `reps`, `rd`, `lvl` and `lrd` live in the global `PR` object but are keyed by plan-relative day index [V]. A backup cannot say which plan an entry belongs to. Rule: import with `programme_id` NULL and the original day index, and attribute to the active plan only if the owner approves (R-ATTR, section 8.7).
- `lvl` and `lrd` are cleared when a plan is generated and restored on undo (pre-image `pre`) [V]. Native must reproduce the same ordering; golden test T-MIG-06.
- Meaning of `brain` s/e/o is [U] (settled at P10a.2 by reading the readiness code); the `reps` pair is `[dayIdx, reps]` [V]. Importing verbatim as numbers loses nothing; interpretation waits for characterisation tests against the Legacy engines.

### 5.6 Known legacy keys outside the whitelist (UK01–UK09)

Legacy writes these into `PR` but `restorePrefs` drops them on a Legacy import [V; found by an AST census of `LEG/web/js` that follows aliases of `PR`, 6 Dec 2026 [S], Part 2 LGX-02 and LGX-03; a plain `PR.<key>=` grep sees only 33 keys and misses the alias writers]. A Native import reads the whole `prefs` object, so it can keep them.

| ID | Key | Meaning [V] | Native home | Disposition |
|---|---|---|---|---|
| UK01 | `bkz` | Snooze-until time (epoch ms) of the "back up" nag | `import_meta` raw | LOSS (UI nag state) |
| UK02 | `bmode` | Body-map mode, `"vol"` or 0 | `import_meta` raw | DEFER-L17 |
| UK03 | `lbk` | Time of the last Legacy backup (epoch ms) | `import_meta` raw. Shown once in the AT wizard as information | LOSS (Native keeps its own `backup_record`) |
| UK04 | `mvHint` | "Plan tools moved" hint dismissed | `import_meta` raw | LOSS |
| UK05 | `obz` | Snooze-until time of the onboarding nag | `import_meta` raw | LOSS |
| UK06 | `born` | **Written once on a brand-new install** (`LEG/web/js/core/sheets-views.js:266`, `pr.born = Date.now()`, epoch ms). Consumers: `axQuiet()` (`:218`), `LEG/web/js/ui/help.js:18`, `LEG/web/js/ui/settings.js:119` [V] | `import_meta` raw | LOSS (first-install time) |
| UK07 | `v2Liquid` | Liquid-glass switch: 0 = off, deleted when on (`LEG/web/js/ui/v2-liquid.js:244`, written through the local `pref()` alias) [V] | `import_meta` raw | LOSS (D9) · L28 |
| UK08 | `v2LiquidP` | Liquid-glass parameter object (`v2-liquid.js:166`) [V] | `import_meta` raw | LOSS · L28 |
| UK09 | `v2Rst` | Flag set when the new interface defaults are applied (`LEG/web/js/ui/v2-core.js:25`, `core/sheets-views.js:266`) [V] | `import_meta` raw | LOSS |

**Unknown-key policy.** Any other key in `prefs` goes to `import_meta` as `unknown_pref`, with its size and a SHA-256 of its JSON, and is counted in the preview. The AST census of the snapshot found no other `PR` keys written [S, 6 Dec 2026: 43 real keys, of which the 40 whitelist keys, UK01 to UK09 and the older-location fallbacks `schedMap` and `workoutEdits` account for all; the census is a prototype, Part 2 LGX-02 and `AERUNO_HANDOFF/MASTER_DEVELOPMENT_PLAN_v1.2/SUPPORT/LEGACY_AST_CENSUS_RESULTS.md`]. The real export may still hold keys from older Legacy builds; the redacted real-data fixture (8.6, parser-only dry run P3.12) proves it. The census becomes a CI check (`legacy-census-diff`, Part 2 P0.11).

### 5.7 Native-only settings and device-local keys

**Native-only PORTABLE settings.**

| ID | Key | Type and default | Note |
|---|---|---|---|
| NS-01 | `onboarding.completed` | Bool, false | Set when onboarding finishes. Restores on a new phone, so onboarding is not repeated |
| NS-02 | `backup.schedule.frequency` | off, daily, weekly. Default off. Accepts only `off` until NS-08 is true (SET-12). The AT post-commit task `SCHEDULE_SWITCH` sets `daily` only if NS-08 is true and a folder is chosen, otherwise leaves `off` (Part 2 ATX-02b, BKX-05) | Intent only. The folder is device-local (DL-03) |
| NS-03 | `backup.schedule.keep_count` | Int 3–60, default 14 | Retention of scheduled files in the chosen folder (9.4) |
| NS-04 | `backup.routes.manual` | ask, include, exclude. Default ask | Route points in a manual export; G-PRIV (9.3) |
| NS-05 | `backup.routes.scheduled` | unset, include, exclude. Default unset | Scheduling stays blocked until the owner picks (G-PRIV) |
| NS-06 | `backup.snapshot.daily_enabled` | Bool, true | Rolling private snapshots (9.2) |
| NS-07 | `steps.source_preference` | `auto`, `health_connect`, `sensor`. Default `auto` | Step source (Part 2 12.2; OD-03 decides whether `sensor` is ever built) |
| NS-08 | `backup.privacy.recorded` | Bool, false | True once the owner recorded the scheduled-export privacy policy (D-ENC, G-PRIV per channel, cloud-folder acceptance; Part 2 OD-12, BKX-05) |

**DEVICE_LOCAL keys (DataStore).**

| ID | Key | Why device-local |
|---|---|---|
| DL-01 | `device.install_id` | Random per installation; diagnostics only |
| DL-02 | `device.restore.last_job_id` | Marks that this install was restored, and by which job (9.6) |
| DL-03 | `device.backup.folder_uri` | SAF tree URI; the grant does not move between devices [I]; persisted grants survive reboots [D] |
| DL-04, DL-05 | `device.backup.last_success_at`, `device.backup.last_error` | Local run history |
| DL-06 | `device.steps.baseline` | Raw step counter, boot marker, elapsed time and instant; meaningless on another device or boot. **Never Authority Transfer evidence** (Part 2 STP-26) |
| DL-07 | `device.reminder.armed` | What is registered with the OS right now |
| DL-08 | `device.permissions.asked` | Rationale-shown flags |
| DL-09 | `device.ui.last_tab` | Convenience |
| DL-10 | `device.run.active_session` | Pointer for crash recovery. The run's points are spooled durably (Part 2 GPS-09) and drained into Room; if the pointer and the spool disagree the spool wins (GPS-12) |
| DL-11 | `device.app.last_version_code` | Detects upgrade and restore |
| DL-12 | `device.boot.mirror_version` | Version of the bootstrap mirror (5.10) |
| DL-13 | `device.steps.source_state` | State of the step source on this device (Part 2 12.2) |
| DL-14 | `device.steps.last_aggregate_at` | Instant of the last aggregate read (Part 2 12.2) |
| DL-15 | `device.backup.pending_documents` | URIs of export documents being written, for cleanup after a crash (Part 2 BKX-02); never exported |

### 5.8 Post-restore and post-import effects

| Effect | Rule |
|---|---|
| Re-check permissions | Precise location, activity recognition, notifications (and exact alarms only if the reminder design uses them). State is read from the OS, never from a backup. A missing grant disables the dependent feature with a visible, actionable status |
| Re-arm reminders | Cancel everything the app registered, then register again from `reminder.time` and `reminder.nudges`. Legacy did the same after an import (`syncPrefs` calls `remind(1)` and `AxNudge.plan()`) [V DIO] |
| Reset step baseline | DL-06 is cleared and a fresh baseline is captured. Never carry a raw counter between devices or boots |
| Re-arm scheduled backup | Schedule stays paused until a folder is chosen again (DL-03), with a visible status |
| Rewrite bootstrap mirror | From Room, after the DB opens |
| Reconcile routes | Any `run` without points gets `route_state = 'unavailable'` (DAT-04, 9.6) |
| Audit | One `audit_event` listing which effects ran and which were blocked |

### 5.9 Export-completeness guard

1. **Unit, `:domain`:** every PORTABLE registry key has an export field, and every export field maps to a registry key (`T-SET-01`).
2. **Schema, `:app`:** a test reads the exported Room schema JSON and the export registry. Each table is exactly one of EXPORTED, DERIVED (rebuildable, with the rebuild rule named) or EXCLUDED (reason named). An unlisted table or column fails (`T-SET-02`). `run_point` in `aeruno_routes.db` is EXPORTED as a separate, optional file (9.3). Infrastructure tables are classified the same way: `import_meta`, `authority`, `at_attempt`, `at_post_commit`, `audit_event` and `backup_record` are EXPORTED (audit trail, no coordinates); `import_job`, `repair_job` and `repair_row_log` are EXPORTED as audit; the rehearsal store (7.9) is EXCLUDED (reason: disposable).
3. **DataStore:** a test lists every DataStore key declared in code and fails if one is not registered as DEVICE_LOCAL (`T-SET-03`).
4. **Runtime:** an export writes `manifest.completeness` with the registry version, table list, settings count and a `missing` list. A non-empty `missing` makes the export fail loudly. A restore compares counts to the manifest.
5. **CI:** a proposed job `export-completeness` runs 1–3 on every push. A new portable key or table without an export entry cannot merge.

### 5.10 Bootstrap mirror (optional, non-authoritative)

- Default design: hold the first frame behind the platform splash for one batched Room read of the boot-critical keys (`appearance.fx_level`, `accessibility.reduce_motion`; theme mode if a dark theme ships).
- A mirror is allowed only if device measurement shows that read costs more than 150 ms at the 95th percentile of cold starts on the owner's phone [I threshold; U measurement, spike S-BOOT in P3].
- If used: a small file in `noBackupFilesDir` (never backed up), written after every Room commit of those keys. Read only for the first frame. When Room opens, Room wins; the mirror is rewritten if different and a divergence is logged. After a restore the mirror is absent, so the first frame uses defaults and then Room's values apply (a brief change is accepted).
- Test `T-SET-06`: corrupt or stale the mirror; the app still ends on Room's value.

### 5.11 Tests, device checks and acceptance

| ID | Test (all proposed, none run) | Pass condition |
|---|---|---|
| T-SET-01 | Registry to export round trip, unit | zero unmapped PORTABLE keys |
| T-SET-02 | Room schema to export registry | zero unlisted tables or columns |
| T-SET-03 | DataStore key registration | zero unregistered keys |
| T-SET-04 | For each of the 16 typed keys: set a non-default value, export, clear data, restore | equal after restore; defaults still absent rows |
| T-SET-05 | Import fixture with invalid, out-of-range and unknown values | defaults applied, every case in the report, no crash |
| T-SET-06 | Mirror corrupt or stale | Room wins |
| T-SET-07 | Post-restore effects with permissions denied, then granted | features disabled with status, then enabled; reminders re-armed once |
| T-SET-08 | All 40 K rows and 9 UK rows against the redacted real export | each key typed, raw-preserved or listed as unknown; zero silent drops |

**Owner device check (SG-BETA).** Change every setting in the Native settings screen, export, clear app data, restore, and compare the screens one by one; deny a permission and restore; confirm the reminder fires once at `reminder.time`.

**Acceptance (measurable).** K register has 40 of 40 rows with a recorded disposition and G-DISP approval before SG-AT. T-SET-01 to T-SET-08 green in CI or logged from the device. `export-completeness` job green. Zero PORTABLE keys read from DataStore.

**Evidence to log.** CI run URLs; the redacted fixture's key report (counts only); the owner's G-DISP record. **Rollback.** Registry changes are code; a bad mapping is fixed by a controlled repair (6.6), not by editing rows.

---

## 6. Room, DataStore, provenance, deterministic IDs, repair and undo (D23, D24)

**Objective.** Define which store holds what, how every imported row proves where it came from, how imports stay add-only after AT, and how a batch or a repair is undone without touching later Native work. **Why.** After AT, Native is the only system of record. A re-import or a bug fix must never overwrite something the owner did in Native. **Unblocks.** The importer (section 8), AT (section 7), backup and restore (section 9). **Needed by.** The schema and provenance write path before the first import code (P3); proven before SG-AT.

### 6.1 Stores

| Store | Holds | Class | In export (9.3) | In Layer B (9.5) |
|---|---|---|---|---|
| `aeruno.db` (Room) | All domain tables below, `setting`, `import_meta`, `import_job`, `authority`, `at_attempt`, `at_post_commit`, `audit_event`, `backup_record`, `repair_job` | PORTABLE | yes | via the logical payload only |
| `aeruno_routes.db` (Room) | `run_point` only | PORTABLE, isolated for privacy and size | optional file, by explicit choice | no (cloud and device transfer, 9.5) |
| DataStore (Preferences) | DL-01 to DL-15 | DEVICE_LOCAL | no | no |
| Bootstrap mirror file | Non-authoritative copy of boot-critical keys | cache | no | no (`noBackupFilesDir`) |
| `files/snapshots/` | Rolling private snapshots (9.2) | local safety copies | no | no |
| `files/auto_backup/` | Layer B payload (9.5) | derived copy | no | the only included path |
| `noBackupFilesDir/run_spool/` and the rehearsal store files | Per-run append-only spool (Part 2 GPS-09); the rehearsal databases `aeruno_rehearsal.db` and `aeruno_routes_rehearsal.db` (Part 2 ATX-03) | device-local, disposable | no | no |

**Domain tables [I; schema finalised in P3, names follow V11 F5 and H6].**
- Programmes: `programme`, `day_progress`, `day_edit`, `day_swap`.
- Logs: `set_log`, `rep_history`, `weight_log`, `body_log`, `fitness_test`, `daily_checkin`.
- Readiness and level: `readiness_day`, `readiness_applied`, `readiness_override`, `soreness`, `run_level_state`.
- Runs: `run`, `run_summary`, `run_event` (main DB); `run_point` (routes DB).
- Steps and profile: `steps_day` (columns `source`, `quality`, `tz_id`, `read_at`, `finalized_at`; imported rows carry `source = legacy_import`; Part 2 12.2.9), `profile`.
- Infrastructure (append-only or forward-only, exempt from the provenance block): `import_job`, `import_meta`, `authority`, `at_attempt`, `at_post_commit`, `audit_event`, `backup_record`, `repair_job`, `repair_row_log`.

| ID | Requirement |
|---|---|
| DAT-01 | MUST: dates are ISO local dates; instants are epoch milliseconds UTC; a run stores `start_instant_utc`, `tz_id` and `start_local_date`. Time comes from an injected `Clock` |
| DAT-02 | MUST: Room `exportSchema` is on and the schema JSON is committed. No `fallbackToDestructiveMigration`. Every migration has a `MigrationTestHelper` test. A database opened by an older app than its schema is refused, never downgraded |
| DAT-03 | MUST: if a database fails to open, the app keeps the files, shows a recovery screen and offers the newest valid snapshot. It never deletes |
| DAT-04 | MUST: `run.route_state` is `present`, `unavailable` (points not restored) or `none` (no GPS). The UI renders all three |
| DAT-05 | SHOULD: foreign keys are on with RESTRICT, so dependents block deletion (used by undo, 6.7) |
| DAT-06 | MUST: `steps_day` stores one source per local day (Part 2 STP-05 [OR]) with `source`, `quality`, `tz_id`, `read_at` and `finalized_at`; imported Legacy totals have `source = legacy_import` |
| DAT-07 | MUST: run points are durable through the run spool (Part 2 GPS-09 to GPS-14); the backup barrier pauses the drainer, never the spool; a run is never held only in memory |

### 6.2 The provenance block

Every domain table carries these columns [I; names are final-form proposals]:

| Column | Meaning |
|---|---|
| `id` | Primary key (6.3) |
| `origin` | `native`, `legacy_import`, `legacy_recovery` or `legacy_post_cutoff` |
| `legacy_key` | Canonical locator in the Legacy file, for example `v2|<planKey>|progress|12:w`. NULL for Native rows |
| `import_job_id` | The batch that created the row. NULL for Native rows |
| `importer_version` | Version of the importer rules that produced it |
| `import_hash` | SHA-256 (hex, first 32) of the row's canonical content at import time |
| `rev` | Native revision marker. 0 at creation; +1 for every Native write |
| `created_at`, `modified_at` | Epoch ms |
| `modified_by` | `import`, `native`, `repair` or `undo` |
| `repair_job_id` | Last repair that changed the row. NULL otherwise |
| `deleted_at` | Tombstone time. NULL when live |

**Definition.** A row is an *unmodified imported row* when `origin` starts with `legacy_`, `rev = 0`, `deleted_at IS NULL` and a freshly computed canonical hash equals `import_hash`. Both checks are needed: `rev` catches repository writes, the hash catches a write that bypassed them.

| ID | Requirement |
|---|---|
| PRV-01 | MUST: every domain table has the provenance block. `T-PRV-05` fails the build if an `@Entity` lacks it and is not on the infrastructure list |
| PRV-02 | MUST: imported rows get `origin = legacy_import`, `rev = 0`, `modified_by = import` |
| PRV-03 | MUST: Native-created rows get `origin = native`, `legacy_key = NULL`, `rev = 0` and an ID from the injected UUIDv7 generator (exception: `setting`, whose ID is the deterministic UUIDv5 of its key for every origin, 6.3) |
| PRV-04 | MUST: any Native write to an imported row sets `rev = rev + 1`, `modified_by = native`, updates `modified_at`. `origin` stays. The row never becomes "unmodified" again, even if edited back |
| PRV-05 | MUST: a Native delete of a row that has a `legacy_key` writes a tombstone (`deleted_at`, `rev + 1`), never a physical delete, so no later import resurrects it. Native-only rows may be deleted physically |
| PRV-06 | MUST: the repository layer is the only code that writes provenance tables. DAOs are `internal`; write methods are not visible to UI or ViewModels. `T-PRV-05` enforces it with an architecture test (tool choice [U]: Konsist or a source-scanning unit test, decided when `T-PRV-05` is written in P3) |
| PRV-07 | SHOULD: defence in depth in SQLite. A trigger aborts any UPDATE on a provenance table whose `rev` does not increase, unless a temporary repair-mode marker is set by the repair path (spike S-TRIG in P3; [U] until proven on device) |
| PRV-08 | MUST: derived values (streaks, PRs, progression, readiness) are never stored as authoritative rows. Any cache carries `derived_version` and is rebuildable |

### 6.3 Deterministic IDs

**Imported rows.** `id = UUIDv5(NS_IMPORT, name)` where `NS_IMPORT` is one fixed namespace UUID generated once and committed in `:domain importer/Ids.kt`, and `name` is the UTF-8 NFC string `entity ␟ key parts` joined by U+001F [I; UUIDv5 is defined in RFC 4122 and kept in RFC 9562]. The job ID is not part of the name (the one exception is `import_meta`, an infrastructure table that records what each job saw), so importing the same Legacy record twice always yields the same ID. That makes duplicate rows impossible and makes repair targeted. **No name uses an array position that Legacy can shift** (an ordinal, a sequence number or an index): see PRV-14.

**Plan key.** Legacy sanitises plan IDs on import: non-alphanumerics removed, first 16 characters kept, else `"p"+n` [V `DIO doImport`]. In Legacy `n` is still 0 inside that loop, so the fallback is the constant `p0`, and a second plan with an empty sanitised ID silently overwrites the first (`np[sid] = …`) [V, audit 6 Dec 2026]. Native uses `planKey = sanitize16(rawId)`, so IDs are identical whether or not the data once passed through a Legacy import. On an empty result or when two raw IDs collapse to the same key, the importer reports a conflict and uses `p~<first 8 hex of SHA-256 of the canonical plan>` (never an ordinal) for the later one; a collision is reported, never overwritten. The raw ID is kept in `import_meta` (Part 2 LGX-07).

| Entity | Name for UUIDv5 | Note |
|---|---|---|
| `programme` | `programme ␟ planKey` | content hash kept in `import_hash`, not in the ID |
| `day_progress` | `day_progress ␟ planKey ␟ dayIdx` | one row per programme day; ticks and numbers are typed columns |
| `day_edit` | `day_edit ␟ planKey ␟ dayIdx ␟ slot` | |
| `day_swap` | `day_swap ␟ planKey ␟ dayIdx ␟ slot` | only from a recovery source (AL01) |
| `run`, `run_summary` | `run ␟ planKey ␟ dayIdx ␟ endEpochMs` | `endEpochMs` is the summary's `t`, which is the run's **end** (commit) time [V `LEG/web/js/core/timers-run.js:121`], or the last route point's time when no summary exists; ties broken by the canonical-content hash. The summary and the route share the run ID through evidence-based pairing, never by array position (Part 2 LGX-05, LGX-06). Older store: `run ␟ prefs ␟ dayIdx ␟ endEpochMs` |
| `set_log` | `set_log ␟ exerciseNFC ␟ dayIdx ␟ setIdx` | `programme_id` NULL (R-ATTR) |
| `rep_history` | `rep_history ␟ exerciseNFC ␟ dayIdx ␟ n` | `n` is the position among entries with the same `dayIdx` in file order. Legacy keeps only the newest 400 pairs per exercise, so this collection is **AT-only**: a later export never adds it by ID (Part 2 ATX-11) |
| `weight_log` | `weight_log ␟ exerciseNFC ␟ dayIdx ␟ setIdx` | Shape `{exercise:{dayIdx:[kg per set]}}` [V `LEG/web/js/features/loads.js`, `features/progression.js:41`]; clamp and cleaning rules are fixed by the `cleanLog` characterisation test T-MIG-03 [U] |
| `body_log`, `fitness_test` | `<entity> ␟ epochMs ␟ ordinalAtSameMs` | |
| `daily_checkin`, `readiness_override`, `steps_day` | `<entity> ␟ isoDate` | |
| `readiness_day` | `readiness_day ␟ dayIdx` | |
| `readiness_applied` | `readiness_applied ␟ rawKey` | |
| `soreness` | `soreness ␟ muscleId` | |
| `run_level_state`, `profile` | `<entity> ␟ singleton` | |
| `setting` | `setting ␟ nativeKey` | deterministic for every origin (5.3) |
| `import_meta` | `import_meta ␟ importJobId ␟ legacyKey` | infrastructure; the job ID is part of the name here (5.3) |

| ID | Requirement |
|---|---|
| PRV-09 | MUST: re-importing the same Legacy file produces byte-identical IDs and `import_hash` values (`T-PRV-01`) |
| PRV-10 | MUST: ID derivation and canonical serialisation are pure functions in `:domain importer/` with golden vectors committed as test resources |
| PRV-14 | MUST: no deterministic ID or pairing depends on an array position Legacy can shift: not an ordinal, a sequence number or an index. A second, different export of the same history adds only genuinely new items, with no duplicate and no overwrite (Part 2 `T-LGX-02`; fixture pair F13) |

### 6.4 Write paths and cross-database atomicity

Two databases cannot share a transaction. The protocol that keeps them consistent [I]:

1. Write `import_job(id, kind, state = started, file_sha256, started_at)` to `aeruno.db` first.
2. Write the route points to `aeruno_routes.db` in their own transaction, each row tagged with `import_job_id`. These rows are *staged*: no `run` row says `present` yet.
3. Verify the staged point counts per run against the file.
4. In one `aeruno.db` transaction: write all domain rows, set `run.route_state = present` where points exist, set `import_job.state = committed`.
5. On every launch, recovery runs: staged route rows whose job is not `committed` are deleted; a `committed` job whose route rows are missing is reported as a verification failure and **offered for route re-attach** (P10b, 8.5 (d)): route restoration is an add-only supplement, never a repair (REP-05); the affected runs are `route_state = unavailable` meanwhile (DAT-04); a job left in `started` rolls back (rows deleted by `import_job_id`, snapshot untouched). The Authority Transfer adds `at_attempt` and `at_post_commit` on top of this protocol (7.2, Part 2 ATX-02a).

`T-PRV-08` kills the process between each pair of steps and checks recovery on every one.

### 6.5 Import modes

| Mode | Allowed when | Rule |
|---|---|---|
| REHEARSAL | state PRE_AT only | May replace everything (wipe, then import) in the **primary** store. Data is visibly disposable (7.2). Undo by snapshot. Not the same as the REHEARSAL-mode *transfer* of 7.9, which runs against a separate rehearsal store |
| AT_BASELINE | once, at AT (7.4) | Into an empty store. Special `import_job.kind` |
| STANDARD | state AUTHORITATIVE | **Add-only.** Each item is classified (below). Only `new` items are written |
| REPAIR | AUTHORITATIVE | Controlled, auditable, unmodified imported rows only (6.6) |
| RECOVERY, POST_CUTOFF_ADOPT | AUTHORITATIVE | Controlled add-only with per-item owner approval (7.6, 8.5) |

**Item classes in a STANDARD import after AT.**

| Class | Condition | Action |
|---|---|---|
| `new` | ID absent, `date_basis = dated` and local date before the cutoff | ADD with provenance |
| `already_imported` | ID present and `import_hash` equal | SKIP, counted |
| `legacy_changed` | ID present, `rev = 0`, hash differs from the new file's hash | SKIP, reported; a repair candidate |
| `native_modified` | ID present and `rev > 0` | SKIP, reported. Never touched |
| `native_deleted` | tombstone present | SKIP, reported |
| `post_cutoff` | local date on or after the cutoff | SKIP, reported as a conflict (7.6) |
| `undatable_late` | ID absent and `date_basis` is `programme_index` or `unattributed` (a plan-relative entry that cannot be proved to precede the cutoff) | SKIP, reported, never auto-imported; listed for per-item owner adoption (POST_CUTOFF_ADOPT, 7.6; Part 2 ATX-10) |
| `invalid` | fails validation | REJECT with a reason |

| ID | Requirement |
|---|---|
| PRV-11 | MUST: after AT a STANDARD import writes only `new` items. A property test replays random Native edits and deletes, then re-imports; no `native_modified`, `native_deleted` or Native-origin row may change (`T-PRV-02`) |
| PRV-12 | MUST: a STANDARD import is idempotent: the second run of the same file writes zero rows (`T-PRV-01`) |
| PRV-13 | MUST: every import, repair, undo and restore writes an `audit_event` with counts by class, job ID, file SHA-256, importer, schema and app versions |

### 6.6 Controlled repair

Used only when an importer rule was wrong and rows were written with the wrong content.

| ID | Requirement |
|---|---|
| REP-01 | MUST: a repair needs a written reason and the owner's approval, stored in `repair_job` before anything changes |
| REP-02 | MUST: a pre-repair snapshot (9.2) is taken and verified first |
| REP-03 | MUST: a dry run lists every eligible row with before and after content. Eligible means an unmodified imported row (6.2) whose recomputed canonical content under the fixed importer differs from what is stored |
| REP-04 | MUST: eligibility is checked again inside the update transaction. A row that is no longer unmodified is skipped and reported |
| REP-05 | MUST: a repair never touches Native-created rows, natively modified rows or tombstones, and never inserts or deletes rows. Missing rows are added by a normal add-only supplement import, not by repair |
| REP-06 | MUST: each changed row keeps `rev = 0`, gets the new `import_hash`, `importer_version`, `repair_job_id`, `modified_by = repair`, and a before and after image in `repair_row_log` |
| REP-07 | MUST: a repair can be undone only for rows still equal to their after-image. Rows changed since stay as they are |

### 6.7 Undo of an import batch

| ID | Requirement |
|---|---|
| REP-08 | MUST: undo of a batch removes only rows with that `import_job_id` that are unmodified imported rows (6.2) and have no surviving dependents. FK RESTRICT supplies the dependency check |
| REP-09 | MUST: a row from the batch that was natively modified, or that has Native dependents, is kept and reported as `kept_by_native_work`. Its `import_job_id` stays, so the audit trail stays true |
| REP-10 | MUST: undo removes rows physically (not tombstones), because they were never the owner's work; a later import may add them again |
| REP-11 | MUST: pre-AT, undo is a snapshot restore (REHEARSAL). After AT, undo is the row-level rule above; a snapshot restore after AT is the emergency path in 7.7 |

### 6.8 Tests, device checks and acceptance

| ID | Test (proposed, none run) | Pass condition |
|---|---|---|
| T-PRV-01 | Determinism and idempotency on all fixtures, and a second, **different** export of the same history (fixture pair F13) | identical IDs and hashes; second import of the same file writes 0 rows; the second export adds only genuinely new items (Part 2 `T-LGX-02`) |
| T-PRV-02 | Property test: random Native edits and deletes, then STANDARD re-import | no Native or modified row changes |
| T-PRV-03 | Undo after Native edits | modified rows and rows with dependents kept; the rest removed; counts match the plan |
| T-PRV-04 | Repair eligibility and re-check inside the transaction | only unmodified rows change; before and after images stored |
| T-PRV-05 | Architecture and schema test: every non-infrastructure table has the provenance block and an `id` primary key; infrastructure tables are exactly `import_job`, `import_meta`, `authority`, `at_attempt`, `at_post_commit`, `audit_event`, `backup_record`, `repair_job`, `repair_row_log`; no DAO write call outside repositories | zero violations |
| T-PRV-06 | Trigger test (if S-TRIG passes) | direct SQL UPDATE without `rev` bump is refused |
| T-PRV-07 | Tombstone: delete an imported row natively, re-import | row stays deleted |
| T-PRV-08 | Kill-between-steps on the cross-database protocol | recovery leaves no staged orphans and no `present` run without points |
| T-PRV-09 | Midnight-boundary and DST fixtures for `start_local_date` | dates equal the expected table |

**Owner device check (SG-BETA).** Import a redacted fixture, edit one imported day by hand, import the fixture again, confirm the edit survives and the report names it as `native_modified`; undo the batch and confirm the edited day remains.

**Acceptance (measurable).** T-PRV-01 to T-PRV-09 green (T-PRV-06 only if S-TRIG passes). Zero direct provenance writes outside repositories. **Evidence to log.** CI URLs, the golden-vector files, the audit export from the device. **Risks and rollback.** A provenance bug is caught by the property test before AT; after AT a controlled repair (6.6) fixes imported rows and the pre-repair snapshot allows full reversal.

---

## 7. Authority Transfer (D24)

**Objective.** Move the system of record from Legacy to Native once, explicitly and audibly, with no continuous sync and no split records. **Why.** Two apps each holding "the truth" is how fitness history gets corrupted. D24 fixes one global event. **Unblocks.** Post-AT Native-only Beta (SG-NB) and everything after. **Needed by.** The wizard, classifier and restore rules are built and rehearsed before SG-AT. AT itself is an owner decision (G-AT).

### 7.1 Invariants

| ID | Requirement |
|---|---|
| ATR-01 | MUST: exactly one AT exists per installation lineage. It is global: no programme, run or screen has its own owner |
| ATR-02 | MUST: before AT (state `PRE_AT`) Legacy is authoritative and all Native data is visibly disposable: a persistent "PRE-AT · TEST DATA" marker on Today and Me, and `_PREAT_TESTDATA` in every export file name |
| ATR-03 | MUST: AT cannot run in a debug or spike build. `AT_ALLOWED` is false there, enforced at build time |
| ATR-04 | MUST: AT runs only on an empty authoritative store. "Empty" means: no row in any domain table, no `import_job` or `at_attempt` of kind AT, and no `setting` row other than those onboarding creates (NS-01); infrastructure rows `audit_event` and `backup_record` may exist (Part 2 ATX-06, INV-4). The wizard offers "Reset test data" (snapshot first, typed confirmation) and refuses otherwise |
| ATR-05 | MUST: the state flips to `AUTHORITATIVE` in the same Room transaction that commits the baseline import (6.4 step 4; Part 2 ATX-02a: the same transaction inserts the `authority` row, settles `at_attempt` and creates the `at_post_commit` rows). There is no state with baseline data and `PRE_AT`, or the reverse |
| ATR-06 | MUST: after AT there is no continuous sync, no automatic Legacy read, and no in-app way back to `PRE_AT` except the emergency restore (7.7) |
| ATR-07 | MUST: no programme day, workout or run is split across the cutoff (7.3, 7.5) |
| ATR-08 | MUST: the AT record is persisted in Room, in every snapshot and export manifest, and in a separate AT receipt file (7.2) |
| ATR-12 | MUST: the `authority` row is immutable after creation (no UPDATE, no DELETE: a trigger and a repository rule). Everything that happens after the commit (receipt, first snapshot, audit export, route verification, step-source check, schedule switch, backup marker) is tracked in `at_post_commit`. The transfer is complete only when every required task is `DONE` (derived state `AT_COMPLETE`; Part 2 ATX-01 to ATX-02d) |
| ATR-13 | MUST: a REHEARSAL-mode transfer runs the real wizard against a separate rehearsal store and can never write the primary `authority` table; the primary `authority.state` accepts only `PRE_AT` and `AUTHORITATIVE`, and an insert guard requires `at_attempt.mode = 'REAL'` (Part 2 ATX-03, ATX-04). No in-app way back from a real AUTHORITATIVE state is introduced |
| ATR-14 | MUST: the cutoff day is the local date of the final Legacy export and of the commit (same-day rule); the attempt aborts if the date changes or the dead interval is exceeded (Part 2 ATX-06 INV-1 to INV-4) |

### 7.2 The authority record

Table `authority` (one row, **immutable after creation**: ATR-12) [I]:

| Field | Content |
|---|---|
| `transfer_id` | UUIDv7 created at STAGE (it equals `at_attempt.attempt_id`, shown in the wizard and typed in ATC-13) and copied here at commit |
| `state` | `PRE_AT` or `AUTHORITATIVE` (before AT the row holds `PRE_AT` with null fields) |
| `cutoff_local_date` | First local date Native owns, `YYYY-MM-DD` |
| `cutoff_instant_utc` | Start of that date in `timezone_id`, via `atStartOfDay(zone)` (correct across DST) |
| `timezone_id` | IANA zone, for example the owner's home zone |
| `legacy_export_sha256` | SHA-256 of the final Legacy export file |
| `legacy_export_exported_at` | The file's `exported` ISO instant [V `pack()` writes `new Date().toISOString()`] |
| `legacy_backup_app`, `legacy_backup_version`, `legacy_backup_schema` | From the envelope (`arya-28day-tracker`, 2, at most 2) |
| `legacy_meta` | The envelope's `meta` counts (`plans`, `ticks`, `runDays`, `stepDays`, `stepsTotal`) |
| `importer_version`, `room_db_version`, `export_format_version`, `app_version_name`, `app_version_code` | Versions in force at commit |
| `app_id`, `signing_cert_sha256` | Identity at commit (audit that the production key was used) |
| `step_baseline` | `{credited_from_utc = cutoff_instant_utc (Health Connect) or max(cutoff_instant_utc, baseline_captured_at) (sensor fallback), source_plan, armed_at_utc, uncovered_intervals, hc{sdk_status, sdk_extension_version, on_device_available, permission_granted}, and for a sensor fallback raw_counter, boot_marker, elapsed_realtime_ms, captured_at_utc}`. Captured during STAGE, frozen in `at_attempt.arming_json` when the attempt becomes VERIFIED and **copied into this row inside the commit transaction**; nothing is captured or written after the commit (Part 2 STP-22 to STP-26, 12.2.11) [I; device behaviour [U], `T-STP-D17..D19`] |
| `baseline_import_job_id` | The AT baseline job |
| `committed_at` | Epoch ms |
| `checklist_json` | The result of every check in 7.3 |

**AT receipt.** The post-commit task `RECEIPT` writes `AT_RECEIPT_<transferIdShort>.json` (this record plus the dry-run report counts, no personal data) through SAF to a folder the owner picks, and verifies it. The owner stores it beside the two Legacy export copies. It is not needed to run Native; it is needed to prove lineage later.

**`at_attempt` and `at_post_commit`** (infrastructure tables, forward-only; full contract in Part 2 12.3.1, ATX-01 to ATX-02d). `at_attempt`: `attempt_id`, `mode` (`REAL`, `REHEARSAL`), `state` (`STAGED`, `VERIFIED`, `COMMITTED`, `COMMITTED_REHEARSAL`, `ABORTED`), `zone_id`, `cutoff_local_date`, `cutoff_instant_utc`, `export_sha256`, `export_instant_utc`, `arming_json`, `checklist_json`, `created_at`, `verified_at`, `committed_at`. `at_post_commit`: one row per required task (`RECEIPT`, `POST_SNAPSHOT`, `AUDIT_EXPORT`, `ROUTES_VERIFY`, `STEP_ARM_VERIFY`, `SCHEDULE_SWITCH`, `BACKUP_MARKER`) with `state` (`PENDING`, `DONE`, `FAILED`), `attempts`, `artifact_sha256`, `done_at`; created `PENDING` inside the commit transaction and resumed idempotently at every launch. A task whose artifact is missing or fails its hash is redone. `AT_COMPLETE` is derived: `authority.state = AUTHORITATIVE` and no required task of the transfer is not `DONE`.

### 7.3 Cutoff semantics and the no-split rule

- The cutoff is a **local date** `C`, never a mid-day instant. Native owns every record whose local date is on or after `C`. Legacy owns every record dated before `C`.
- **Programme day.** Legacy progress has no timestamps. A programme day's date is `plan.start + dayIdx` calendar days [V A7]. Rule: in the final export, every programme day dated on or after `C` must have no progress (no ticks, no `w r g s jt wk x`). Any progress there is a split and blocks AT.
- **Run.** Classified by the programme day it belongs to (`plan.start + dayIdx`, Legacy's own attribution, `dy` in `rsum` and `routes`). `rsum.t` is the run's **end** (commit) time, not its start [V `LEG/web/js/core/timers-run.js:121`; `features/runcalc.js:159`], so it is used only to flag disagreement: a run whose end instant, or whose end minus `rsum.s`, falls in a different local date from its programme day, or within two hours of local midnight, is listed for owner review because Legacy stored no time zone [I]. A run that straddles midnight belongs wholly to its programme day (Part 2 LGX-06).
- **Steps.** Day totals belong to the date key. Date `C` is a full day owned by Native: for Health Connect it is read as `[cutoff_instant_utc, end of C)` retroactively, and Legacy's own value for `C` and later dates is ignored (`post_cutoff`). Dates before `C` come from Legacy's export, which refreshes `ds` from the counter first [V `pack`, `packFresh`]. A day that mixes a Legacy part and a Native part is not produced (Part 2 STP-05 [OR], STP-23). The step day totals are **excluded** from the clean-day check below (steps are re-sourced). Counted, owned and uncovered intervals are computed and shown in the wizard; the AT-day policy is OD-06 [OPEN] (Part 2 12.2.11).
- **Logs.** Entries with an epoch or ISO date use it (`date_basis = dated`). `setLog`, `wtLog`, `reps`, readiness and check-in entries keyed by plan-relative day index have `date_basis = programme_index`: they use the date of that day in the programme they are attributed to by the evidence rule (Part 2 LGX-08: the single programme with activity, else R-ATTR); with no attribution they are `unattributed`, stay unclassified and are imported as pre-AT in the AT baseline only (R-ATTR). In every later import they are `undatable_late` (6.5, 7.6), never `new`.
- **Choice of `C` (same-day rule, Part 2 ATX-06 and ATX-06a).** `C` is the local date of the final export's `exported` instant **and** of the commit, in the AT time zone `Z`. Legacy's `exported` is a UTC ISO string and Legacy stores no zone [V `pack()`], so the wizard shows the export's local date and time in `Z` and the owner confirms it. The clean-day check applies to `C` and later: the export must hold no dated entry on those dates other than step day totals. The owner therefore picks a morning with no Legacy activity before the export. A cross-midnight transfer (export on one date, commit on the next) is not offered; wanting one is OD-06 option (c) and would need a different design.
- **Native rows dated before `C`.** After the commit, a Native-created row with a local date before `C` is allowed only through an explicit "late entry for a pre-cutoff date" action that flags the row in the audit trail [I]. What the owner does on date `C` between the export and the commit is recorded nowhere: it is forbidden by ATC-12 and the wizard's confirmation, and if it happened it is entered in Native afterwards as ordinary rows dated `C`.
- A Legacy day that straddles nothing (all of it before `C`) is wholly Legacy's even if Native edits it later; such an edit is an ordinary Native write (`rev + 1`).

### 7.4 Pre-AT checklist (every item must pass)

Type M = checked by the app. O = attested by the owner and recorded. The wizard shows all items and stores the result in `authority.checklist_json`.

| ID | Check | Type |
|---|---|---|
| ATC-01 | Application ID equals the production ID (G-ID); signing certificate SHA-256 equals the registered production certificate (G-KEY); build is release and not debuggable | M |
| ATC-02 | Store is empty (ATR-04) | M |
| ATC-03 | Final Legacy export selected through SAF: envelope valid, schema at most 2, SHA-256 computed, `exported` read, `meta` counts agree with the file | M |
| ATC-04 | Two independent archived copies: the owner picks both files through SAF and the app confirms equal SHA-256 and, as a heuristic, that the two files were written under different tree URIs or provider authorities; independence of the physical media or accounts is the owner's attestation | M and O |
| ATC-05 | Dry run: zero `invalid` items; every K, UK and AL row shown with its disposition and acknowledged (G-DISP) | M and O |
| ATC-06 | No-split check passes (7.3) | M |
| ATC-07 | Parity sheet reviewed: the app shows programme percentage, streak, PR list, readiness today, step totals; the owner compares them with Legacy's screens | O |
| ATC-08 | Usage inventory complete for all 34 ledger rows; every used-but-missing capability is built, or the owner agreed to pause it (G-USE) | O |
| ATC-09 | Backup proven on this build and phone: snapshot restore and manual export restore passed (BAK tests); **OD-12 is recorded and a scheduled-export folder is chosen, or the owner records that scheduled export is deferred** (then Layer A relies on private snapshots and manual exports, and the receipt says so); at least one verified `complete = true` export exists. The transfer is not blocked by the deferral (Part 2 BKX-06) | M and O |
| ATC-10 | Time zone equals the owner's home zone; automatic time and zone are on (the app reads the settings; the home zone is the owner's confirmation) | M and O |
| ATC-11 | Permissions granted as needed (activity recognition, notifications, precise location if runs are wanted), **and the step source is armed on the production build**: Health Connect `READ_STEPS` granted and one aggregate read returned a value, or a sensor baseline captured. If `armed_at_utc` is not before `cutoff_instant_utc` the wizard computes the uncovered interval, shows it and requires acknowledgement (Part 2 12.2.11, STP-22 to STP-26) | M |
| ATC-12 | Legacy frozen: no run in progress and no data entry in Legacy after the export. "Legacy background tracking stopped" is satisfied after the commit by PAT.5 (Part 2 ATX-13 to ATX-16): before the commit Legacy's background step counting is harmless (dates before `C` are complete in the export and `C` is read from the Native source) | O |
| ATC-13 | Typed confirmation `TRANSFER AUTHORITY <first 8 chars of the transfer ID>` (the `attempt_id` created at STAGE) and the owner's G-AT decision with the cutoff date | O |
| ATC-14 | No active Native run and no unrecovered run spool (Part 2 GPS-13, ATX-05); checked again inside the commit transaction | M |

### 7.5 Procedure (ordered; Part 2 ATX-08 is the contract)

0. **Preflight dry run (PAT.0).** At least one day before, run the no-split logic in dry-run mode on a **non-final** Legacy export. It reports what would block (progress, a run or a log dated on or after the candidate `C`; programme days on or after `C` with progress). The owner fixes anything it reports in Legacy while Legacy is still not frozen.
1. **Pick the day and freeze Legacy.** A morning with no Legacy activity. Finish or discard any run. Stop using Legacy. Re-check the step source (ATC-11).
2. **Final Legacy export** (backup v2) with Legacy's own Export, on the same local date as the commit. Copy it to two independent locations. Note the SHA-256 shown in Native later. If the final no-split check below fails, the freeze is lifted: correct Legacy, make a new export and restart (ATC-12's attestation restarts with it).
3. **Native, production build, empty store:** Me, Data, Authority. Select the file. The app computes the SHA-256, runs the dry run and shows the preview (counts by entity, date ranges, K, UK and AL rows, no-split result, uncovered step intervals, parity sheet).
4. **`C` is fixed** by the same-day rule (7.3). The wizard shows the zone and the export's local date and time for confirmation.
5. **Walk the checklist** (7.4). Nothing proceeds until every item is green.
6. **STAGE.** Create `at_attempt(mode = REAL, state = STAGED)` (its `attempt_id` is the transfer ID); write `import_job(kind = AT_BASELINE, state = started)`; stage route points (6.4 steps 1–3); run the arming probe.
7. **VERIFY.** Counts per entity against the file and the dry-run plan; recompute every plan day's status through `:domain` and compare with the Legacy progress (V11 H7); `PRAGMA integrity_check` and `foreign_key_check` on both databases; a simulated second import must plan zero writes; recompute every `import_hash`; freeze `arming_json`; check INV-1 to INV-4 and ATC-14. The attempt becomes `VERIFIED`, the last abortable state. Any failure: the job rolls back, state stays `PRE_AT`, the owner sees the reason.
8. **COMMIT** (one `aeruno.db` transaction): domain rows, `run.route_state`, `import_job committed`, the `authority` row with `state = AUTHORITATIVE` and `step_baseline` copied from `arming_json`, `at_attempt.state = COMMITTED`, the `at_post_commit` rows as `PENDING`, one `audit_event`. **`backup.schedule.frequency` is not set here**: the post-commit task `SCHEDULE_SWITCH` sets `daily` only if NS-08 is true and a folder is chosen, otherwise it stays `off` and the receipt records the deferral (Part 2 BKX-05).
9. **Post-commit tasks** (idempotent, resumed at every launch): `RECEIPT`, `POST_SNAPSHOT`, `AUDIT_EXPORT`, `ROUTES_VERIFY`, `STEP_ARM_VERIFY`, `SCHEDULE_SWITCH`, `BACKUP_MARKER`; then the marker switches from "PRE-AT · TEST DATA" to "Native is authoritative". **There is no step baseline capture after the commit.** `AT_COMPLETE` is reached only when every task is `DONE`.
10. **Legacy shutdown (PAT.5).** After `AT_COMPLETE` the owner revokes Legacy's Physical activity and Notifications permissions, removes its widgets and force-stops it, and logs the `T-LEG-D01` evidence (Part 2 ATX-13 to ATX-16). Legacy stays installed as a read-only reference until retirement (SG-RET).

### 7.6 Legacy records on or after the cutoff

| Situation | Class | Default | Controlled resolution |
|---|---|---|---|
| A later Legacy export holds a run, day or log dated on or after `C` | `post_cutoff` | Skipped and reported. Never imported by a STANDARD import | (a) ignore, recorded; (b) re-enter by hand in Native; (c) POST_CUTOFF_ADOPT for one whole run or day, with the owner's per-item approval |
| POST_CUTOFF_ADOPT preconditions | | | Native has no row for the same programme day, no row whose time window overlaps the run, and no `step` or log entry for that item. Rows get `origin = legacy_post_cutoff` and a normal provenance block |
| A later export changes a pre-cutoff row Native imported earlier | `legacy_changed` or `native_modified` (6.5) | Skipped and reported | Controlled repair if the row is unmodified (6.6); otherwise nothing |
| A later export holds a new pre-cutoff row | `new` | Added | none needed |
| A later export holds a plan-relative entry (`setLog`, `wtLog`, `reps`, `rd`) not already imported | `undatable_late` | Never auto-imported | Per-item owner adoption through POST_CUTOFF_ADOPT with explicit programme attribution (Part 2 ATX-10). The AT import stores an attribution watermark (imported source keys per collection, highest imported day index per programme) in `import_meta`; `reps` entries are AT-only (Part 2 ATX-11) |

### 7.7 Backup restoration and authority (the rollback hazard)

A backup carries `manifest.authority` (`state`, `transfer_id`, `cutoff_local_date`, `committed_at`) and `manifest.data_high_water_utc` (the newest `modified_at` in it). Restore compares it with the device.

| Backup | Device | Result |
|---|---|---|
| `PRE_AT` | empty or `PRE_AT` | Allowed (rehearsal). Replaces after a snapshot |
| `PRE_AT` | `AUTHORITATIVE` | **Blocked.** Emergency path only: typed phrase `REVERT AUTHORITY`, a verified pre-restore snapshot, and a plain warning that everything after the backup is lost and the app returns to `PRE_AT`. An `audit_event` records the reversal. The owner must then re-run AT from the archived Legacy export |
| `AUTHORITATIVE` (T) | empty | Allowed. The install adopts the record after checking application ID and signing certificate |
| `AUTHORITATIVE` (T) | `AUTHORITATIVE` (same T) | Allowed as a roll-back to an earlier point. The preview counts the rows newer than the backup that will be lost. Snapshot first |
| `AUTHORITATIVE` (T) | `AUTHORITATIVE` (different T′) | **Blocked.** Different lineage |
| `AUTHORITATIVE` (T) | `PRE_AT` with rehearsal data | Allowed after typed confirmation; rehearsal data is disposable |
| Application ID differs from this app's (including `.debug` and `.spike` against release) | any | **Blocked.** Only exception: `PRE_AT` to `PRE_AT` "cross-build rehearsal restore" with a typed confirmation and test data only (Part 2 ATX-17) |
| Signing certificate digest not in the accepted list (Part 2 IDN-13) | snapshot or `AUTHORITATIVE` export | **Blocked.** A `PRE_AT` export from another certificate is allowed with a warning (a data file, not a trust boundary) |
| `AUTHORITATIVE` from a previous production ID (key-loss contingency, Part 2 10.3) | successor ID | **Blocked** by default; allowed only with the typed phrase `ADOPT LINEAGE FROM <old id>` and an `audit_event`. The app verifies only the manifest's claim; that the old key is truly lost is the owner's attestation |

**Safe restore protocol (all sources: snapshot, export file, Layer B payload).**

1. Choose the source.
2. Verify the container: manifest present; `COMPLETE.json` is the last entry and every check of the validity contract passes (9.1 BAK-05, Part 2 BKX-01); every file matches `SHA256SUMS`; format version known; application ID equal; signing certificate digest in the accepted list for snapshots and `AUTHORITATIVE` exports; Room schema version not newer than this app.
3. Preview: counts per table, date ranges, size, creation time, app version, authority block, routes included or not, completeness flag, and what the restore would lose compared with now.
4. Apply the matrix above.
5. Take a pre-restore snapshot of the current store and read it back. Skip only if the store is empty.
6. Restore into staging files (`files/restore_staging/`), opening with Room migrations if the backup is older.
7. Validate staging: `PRAGMA integrity_check`, `foreign_key_check`, counts against the manifest, provenance invariants on a sample, a recompute of streak and programme percentage without error.
8. Swap with a journal: write `restore.journal` naming each step. Close the databases (after `PRAGMA wal_checkpoint(TRUNCATE)`, best effort), move **all** live files of each database (`.db`, `-wal`, `-shm`, for both databases) to `*.pre_restore`, move the staged files into place, reopen. Staged databases are checkpointed and closed and must have no `-wal` or `-shm` before the swap (asserted); after the swap any stray companion is deleted. An old `-wal` is never left beside a new main file. On the next launch the journal is read and the swap is finished or reverted.
9. Run the post-restore effects (5.8), set DL-02, write the audit event.
10. Keep `*.pre_restore` for at least 7 days and until the owner confirms the restored data [I].

**What the app verifies and what the owner attests.**

| Check | App verifies | Owner attests |
|---|---|---|
| Container validity, format version, application ID, certificate digest against the list, `authority` block, schema version, `integrity_check`, row counts | Yes | |
| Two Legacy copies have equal SHA-256 | Yes | |
| Two copies are under different tree URIs or provider authorities | Partly (heuristic) | |
| The two copies sit on independent media or accounts (ATC-04) | | Yes |
| Legacy frozen and its services stopped (ATC-12) | Only the optional stopped flag (Part 2 ATX-18) | Yes, with the `T-LEG-D01` evidence |
| Home time zone (ATC-10) | Automatic time and zone settings | Yes |
| Key custody copies exist (G-KEY) | | Yes |

| ID | Requirement |
|---|---|
| ATR-09 | MUST: no restore replaces a store before steps 2, 4, 5 and 7 have passed |
| ATR-10 | MUST: killing the process at any journal step leaves either the old or the new store, never a mix (`T-ATR-06`) |
| ATR-11 | MUST: a restore never reads authority from DataStore or a file name; only from the verified manifest and the restored `authority` row |

### 7.8 Failure and reversibility

- Before the COMMIT (procedure step 8): any failure, including a date rollover or an exceeded dead interval, leaves `PRE_AT` and an empty store; staged rows are removed by job ID. Nothing needs undoing.
- After the COMMIT: no in-app reversal by design. A crash resumes from `at_post_commit` (Part 2 ATX-02a); a lost routes database makes the affected runs `unavailable` and queues a route re-attach, an add-only supplement (ATX-02d). A fidelity problem found later is fixed forward: controlled repair (6.6) for imported rows, add-only supplements for missing rows, Native edits for anything else.
- Disaster path: restore the post-AT snapshot or export. If only pre-AT material exists, 7.7's emergency path applies.

### 7.9 Tests, device checks and acceptance

| ID | Test (proposed, none run) | Pass condition |
|---|---|---|
| T-ATR-01 | `CutoffClassifier` unit tests: midnight, DST start and end, zones without local midnight, run crossing midnight, time-zone change | classification equals the expected table |
| T-ATR-02 | No-split check on fixtures with a split programme day, a split run, a clean-day cutoff | blocks or passes as expected |
| T-ATR-03 | Full AT on the synthetic fixture set in an instrumented test | commit, `AUTHORITATIVE`, post-commit tasks `DONE`, receipt written, counts equal |
| T-ATR-04 | Injected failure at STAGE, VERIFY and inside the commit transaction (procedure steps 6, 7, 8) | rollback, `PRE_AT`, empty store |
| T-ATR-05 | Restore matrix: every row of the table in 7.7 | allowed or blocked exactly as listed |
| T-ATR-06 | Kill-at-each-journal-step during restore | old or new store, never a mix |
| T-ATR-07 | Debug and spike builds | AT unavailable |
| T-ATR-08 | `post_cutoff` classes on a second export | skipped, reported, zero writes; adoption preconditions enforced |

**Owner device checks.** (SG-BETA) One REHEARSAL-mode transfer on the production-signed build against the rehearsal store with the redacted fixture (ATR-13): the primary `authority` table stays empty and `PRE_AT`; "Reset rehearsal" deletes the rehearsal files. "Reset test data" (wipe the primary PRE_AT store, snapshot first) is a separate action and is not an authority reversal. (SG-AT) The real procedure, with the parity sheet compared screen by screen. The Part 2 tests `T-ATX-01` to `T-ATX-11` extend this table.

**Acceptance (measurable).** T-ATR-01 to T-ATR-08 and Part 2 `T-ATX-01` to `T-ATX-11` green; one REHEARSAL-mode transfer logged with its audit export; every checklist item has a recorded result; zero split items on the final export; the owner's written G-AT approval names the cutoff date. **Evidence to log.** The AT receipt, `authority.checklist_json`, the final export's SHA-256 and both archive locations, the parity-sheet comparison. **Risks.** Time-zone ambiguity for runs near midnight; global-PR attribution (R-ATTR); owner using Legacy after the export; Legacy's installed services still running after the transfer (Part 2 ATX-13 to ATX-16); a late step-source arming (uncovered interval, OD-06). All three are surfaced by the checks above, not assumed away.

---

## 8. Migration: Legacy to Native (one history move, split P10a and P10b)

**Objective.** Carry the owner's Legacy history into Native exactly once, prove it faithfully, and account for every field that cannot travel. **Why.** D24 and D25: Native becomes the only record and Legacy is later retired, so nothing may vanish unrecorded. **Unblocks.** AT (section 7) and Legacy retirement (SG-RET). **Needed by.** P10a is complete before SG-AT. P10b happens after AT and is add-only.

### 8.1 Rules

| ID | Requirement |
|---|---|
| MIG-01 | MUST: the only automatic path is the Legacy official export (backup v2 JSON), read from a file the owner picks through SAF. The importer reads that file and nothing else. Legacy stays untouched [O2] |
| MIG-02 | MUST: reading Legacy's own storage (SharedPreferences, WebView data) is a separate, owner-approved recovery method (G-RECOV, a sub-decision of G-DISP), per field, never automatic, never writing to Legacy |
| MIG-03 | MUST: the Native importer does not truncate to Legacy's caps (520 points per run, 10 runs per day, 12 plans, 400 entries). It validates shape and range and applies only safety bounds. Legacy's route cap of 520 is an import slice only: Legacy-recorded routes are already decimated to about 501 points at record time (AL14) |
| MIG-04 | MUST: every row of M01–M26, K01–K40, UK01–UK09 and AL01–AL21 has a disposition. Nothing is dropped silently |
| MIG-05 | MUST: values with no typed home are kept raw in `import_meta` and reported |
| MIG-06 | MUST: all data and derived history needed for correct PRs, progression, readiness, streaks, trends and history-dependent screens is imported and proven in P10a, before AT |
| MIG-07 | MUST: fidelity is proven with deterministic synthetic fixtures and a redacted real-data fixture before AT (8.6). The real fixture never enters a public repository |
| MIG-08 | MUST: the preview shows counts per entity, date ranges, size, and every Absent, Lossy and Dropped item in plain words. The owner confirms each lossy category before anything is written (V11 H7) |
| MIG-09 | MUST: an import report (counts by class, warnings, lossy items) is saved and viewable in Me, Data |
| MIG-10 | MUST: the envelope check refuses anything that is not `app = arya-28day-tracker`, `version = 2`, `schema` at most 2 [V `DIO doImport`] |
| MIG-11 | MUST: duplicate protection comes from the file SHA-256 and the deterministic IDs (6.3) |
| MIG-12 | MUST: no identifier or pairing in the importer depends on an array position that Legacy can shift (ordinal, sequence number, index); routes and summaries are paired by evidence (6.3, PRV-14, Part 2 LGX-05 to LGX-07) |

Disposition vocabulary (from the owner): **OFFICIAL** official export · **RECOVERY** separately owner-approved recovery (G-RECOV) · **MANUAL** manual recreation in Native · **LOSS** explicit accepted loss · **DEFER/DROP** approved defer or drop. Each is a proposal [I] until recorded under G-DISP.

### 8.2 Entity matrix M01–M26

Sources: `DIO` (`pack`, `doImport`, `restorePrefs`, `axClean*`), `LEG/web/js/core/store.js`, V11 H1 and H6 [V]. Fidelity: Full, Mapped, Lossy, Absent (not in the backup), Dropped, Derived.

| ID | Legacy item | Native destination | Fidelity | Disposition · phase · ledger |
|---|---|---|---|---|
| M01 | Envelope: `app`, `version`, `schema`, `exported`, `active`, `meta` | validation; `programme.active`; `authority` fields | Full | OFFICIAL · P10a · L20 |
| M02 | `profile` | `profile` (ranges from the ported profile cleaner) | Full | OFFICIAL · P10a · L4 |
| M03 | `plans[id].plan` | `programme.template_json` through ported `vplan` | Full | OFFICIAL · P10a · L3 |
| M04 | `plans[id].gen` (generator inputs) | `programme.gen` | Full | OFFICIAL · P10a · L4 |
| M05 | Progress ticks `<i>:wu`, `:cd`, `:j`, `:e<n>`, `:h<n>` (value 1) | `day_progress` tick columns | Full (meaning of `h<n>` not traced [U]; settled by the `T-MIG-02` characterisation of `cnt()` in `plan-ui.js`) | OFFICIAL · P10a · L3, L7 |
| M06 | Progress numbers `w r g s x jt wk` + day index (1–199,999; `x`: 1 rest, 2 closed) | `day_progress` numeric columns | Full | OFFICIAL · P10a · L3, L19 |
| M07 | `schedMap` (-1 means inserted rest; an older backup may carry `prefs.schedMap`, which `DIO doImport` reads for the active plan when the plan has none) | `programme.schedule` | Full | OFFICIAL · P10a · L3 |
| M08 | `workoutEdits` (sets 1–10, reps 1–50; the older location `prefs.workoutEdits` is deleted by Legacy `loadApp`) | `day_edit` | Full | OFFICIAL · P10a · L3, L7 |
| M09 | `plans[id].routes` (points are `[lat (5 decimals), lon (5 decimals), epoch ms]`) | `run`, `run_point` (routes DB) | Full for the stored points, which Legacy **decimated at record time** to about 501 points (`saveRoute`, `LEG/web/js/core/run-extras.js:31`) and which exclude runs under 5 points; flagged `legacy_decimated` (AL14; Part 2 GPS-15) | OFFICIAL · P10a · L14 |
| M10 | `plans[id].rsum` (`t d s st jt wt ga es cd sl lv lu km pt pp be`, `be` at 12 distances) | `run_summary` | Full for kept fields. `t` is the run's **end** time; `rsum` is capped at 10 per day by `shift` and is a separate array from `routes`, so a summary and a route are paired by time and duration, never by position (Part 2 LGX-05) | OFFICIAL · P10a · L14 |
| M11 | `prefs.routes` older store (K30) | `run`, `run_point` only when the **active** plan's routes are missing | Mapped | OFFICIAL · P10a · L14 |
| M12 | `prefs.setLog` (K32) | `set_log` | Mapped (attribution lost, AL18) | OFFICIAL · P10a · L7 |
| M13 | `prefs.reps` (K31) | `rep_history` | Mapped (the key is `dayIdx` [V]; AT-only, 6.3) | OFFICIAL · P10a · L7 |
| M14 | `prefs.wtLog` (K33) | `weight_log` | Mapped (shape fixed by T-MIG-03) | OFFICIAL · P10a · L7 |
| M15 | `prefs.body`, `prefs.fit` (K34, K35) | `body_log`, `fitness_test` | Full | OFFICIAL · P10a · L16 |
| M16 | `prefs.brain` (K01) | `daily_checkin` | Mapped | OFFICIAL · P10a · L2 |
| M17 | Readiness group: `rd`, `rdAp`, `rdOv`, `sore`, `lrd`, `lvl` (K36–K38, K29, K26, K27) | readiness tables, `soreness`, `run_level_state` | Mapped (attribution lost, AL18) | OFFICIAL · P10a · L2, L13, L17 |
| M18 | `prefs.ds` (K39) | `steps_day` (day totals) | Full for totals; imported rows carry `source = legacy_import` (DAT-06) | OFFICIAL · P10a · L15, L16, L19 |
| M19 | The 16 typed settings (5.5) | `setting` | Mapped | OFFICIAL · P10a · L28 and others |
| M20 | Raw-only prefs, UK01–UK09, unknown keys | `import_meta` | Raw | OFFICIAL, raw · P10a · L28 |
| M21 | Streaks, programme percentage, PRs, progression, trends | recomputed in `:domain` (8.4) | Derived | OFFICIAL inputs; outputs proven · P10a · L16, L19 |
| M22 | `plan.swaps` (`features/swap.js`) and `plan.coach` (Smart Week `log`, `owned`, `last.undo`; `features/coach.js:15`). Neither is written by `pack()` [V] | `day_swap` for swaps; none for `coach` | **Absent** | AL01, AL19 |
| M23 | Live run state `aryaRun1`, `aryaLast1` | none | **Absent** | AL02 |
| M24 | SharedPreferences `arya_steps`, `arya_voice`, `arya_widget`, `arya_sync` | none | **Absent** | AL03 to AL07 |
| M25 | IndexedDB `aryafit-lib` | none | **Absent** | AL08 |
| M26 | localStorage UI and cache keys (`axLite`, `axLiteAuto`, `axSync`, `axWx`, `axTips`, `axHomeMore`, `axIcon`, `axIconMatch`, the old v1 store `arya28v1`), onboarding draft and skip, safety copies `aryaApp2.bak`, `.bakts`, `.premig`, `.bad`, `.preimport` | none | **Absent** or **Dropped** | AL07, AL09 to AL13, AL17, AL20, AL21 |

**Register-to-ledger data mapping.** All 34 ledger rows are mapped to the register rows that carry their persisted state, or marked stateless with the evidence, in Part 2 LGX-11 (before the audit the matrices above cited 24 of the 34 rows).

### 8.3 Absent, Lossy and Dropped register AL01–AL21

"Approval" is the owner's G-DISP record; until then each disposition is a proposal. S-RECOV (8.6) decides whether any RECOVERY option is possible at all.

| ID | Field | Why it is missing or lossy | Proposed disposition | Phase |
|---|---|---|---|---|
| AL01 | `swaps` | Persisted in the plan (`plan.swaps`, `features/swap.js:7`), not in backup v2 [V V11 H1; `pack()` lists only `plan`, `progress`, `schedMap`, `workoutEdits`, `routes`, `rsum`, `gen`]. Lives in the WebView localStorage JSON, not in SharedPreferences (S-RECOV scope, 8.6). Changes presentation only, not tick keys | If the owner does not use swaps (G-USE, L12): LOSS. If used for active or future days: MANUAL re-swap before AT, or RECOVERY if S-RECOV allows. Completed historical days: RECOVERY, optional | P10a (active days); P10b (history) |
| AL02 | Live run `aryaRun1`, `aryaLast1` | Not in the backup | MANUAL: finish or discard in Legacy before the final export (ATC-12). Otherwise LOSS | before AT |
| AL03 | `arya_steps` day detail beyond `prefs.ds` | Only `ds` day totals travel; Legacy prunes to about 400 days (`stepsPrune`, `features/steps-progress.js:7`); 500 is only its import slice [V] | LOSS if `ds` covers every day the owner cares about; otherwise RECOVERY of missing day totals | P10b |
| AL04 | `arya_voice` | Not in the backup | MANUAL: set up again (L25) | before AT |
| AL05 | `arya_widget` | Not in the backup | DEFER-L24 (widgets LATER) | after AT |
| AL06 | `arya_sync` | Not in the backup | LOSS (L21 replaced by manual and scheduled export) | n/a |
| AL07 | Icon choice (`axIcon`, `axIconMatch`, **localStorage**, `features/appicon.js`) | Not in the backup | LOSS or DROP with L26 | n/a |
| AL08 | IndexedDB `aryafit-lib` (online library) | Not in the backup | DEFER-L11; re-download if that feature ships | after AT |
| AL09 | Weather cache (`axWx`) | Cache, not in the backup | LOSS (L27 LATER) | n/a |
| AL10 | Help tips (`axTips`) | UI state, not in the backup | LOSS (L29 LATER) | n/a |
| AL11 | Onboarding draft and skip | Transient | LOSS | n/a |
| AL12 | Lite-mode keys `axLite`, `axLiteAuto` | UI keys, not in the backup. Relation to `v2Fx` [U]; settled by the P10a.4 loss preview reading `axLite` on RF1 and the usage inventory (G-USE) | MANUAL: choose `appearance.fx_level` in Native | before AT |
| AL13 | Sync state `axSync` | Not in the backup | LOSS (L21) | n/a |
| AL14 | Route decimation and Legacy's import cap | Legacy's `saveRoute` (`core/run-extras.js:31`) decimates every recorded route to about 501 points at record time and discards runs with fewer than 5 points [V]; the cap of 520 is only Legacy's import slice and cannot bind on a Legacy-recorded route | OFFICIAL, with every imported route flagged `legacy_decimated`. The record-time loss is permanent and applies to every Legacy run; there is no "exactly 520 points" detector. RECOVERY is not possible (the points were never stored) | P10a |
| AL15 | Appearance preferences: five non-Forest skins, accents, `acc`, `v2Theme`, `amo`, `gls`, `v2Intro`, `v2` | No production equivalent (D9, D13) | LOSS or DEFER-L28 per K rows; raw kept | P10a |
| AL16 | Preferences outside the whitelist (UK01–UK09, unknown) | Dropped by Legacy's own import; Native reads the whole `prefs` object | OFFICIAL, raw | P10a |
| AL17 | Safety copies `aryaApp2.bak`, `.bakts`, `.premig`, `.bad`, `.preimport` | Not portable by design | LOSS. Legacy stays installed until retirement | n/a |
| AL18 | Plan attribution of global logs (`setLog`, `reps`, `rd`, `lvl`, `lrd`) | The backup stores one global object keyed by plan-relative day index | Import with `programme_id` NULL and the original index (R-ATTR). Attribute to the active plan only with the owner's approval | P10a |
| AL19 | Smart Week state `plans[id].coach` (`log`, `owned`, `last.undo`) | Persisted in the plan (`features/coach.js:15`), not in backup v2 [V]; its effects on `schedMap` and `workoutEdits` do travel | LOSS of the log and ownership marks if the owner does not rely on Smart Week history (G-USE, L6); otherwise MANUAL or RECOVERY if S-RECOV allows | P10a |
| AL20 | `axHomeMore` (Today "more" panel state, `ui/home.js`) | UI state in localStorage, not in the backup | LOSS | n/a |
| AL21 | `arya28v1` (old v1 store read once by `loadApp` on a fresh install) | Read-only fallback key, never written by current code | LOSS | n/a |

### 8.4 Derived history: what must be right before AT

These values depend on history, so the history behind them moves in P10a. Sources are Legacy code [V] unless marked.

| Derived value | Legacy definition | Inputs | Oracle |
|---|---|---|---|
| Programme percentage, days done | `LEG/web/js/core/plan-ui.js` `stats()`: percentage = ticked items divided by all items over non-rest days (`x = 1` days are skipped); a day counts as done when every item is ticked or `x = 2` | M05–M08 | headless-browser run of Legacy on the fixture, plus a reviewed port |
| **Streak** | `stats()` and a duplicate `streakNow()` in `LEG/web/js/features/readiness.js`. Count consecutive done-or-closed days backwards from the last such day, skipping rest days; reset to 0 if any day between that day and yesterday is neither rest nor closed. Depends on `todayIdx()` (device-local date) | M05–M07, plan start, today | same. The domain engine takes an injected `Clock` |
| PRs and best efforts | `rsum.be` at 400, 805, 1000, 1609, 3219, 5000, 10000, 15000, 16093, 20000, 21097, 42195 m [V `axCleanRsum`]. Engine location for PR lists [U] | M10 | characterisation test T-MIG-02; Legacy UI test `prs_ui_test.py` exists, not run |
| Progression and loads | `LEG/web/js/features/loads.js` (`AxLoads`) | M08, M12–M14 | `LEG/tests/loads.test.js` [V exists; part of the 16 that pass [S]] |
| Run level | `levelcalc` (decay after 7 idle days; cleared on plan generation) | M10, M17 | `LEG/tests/levelcalc.test.js` |
| Readiness | `LEG/web/js/features/readiness.js`; `coachcalc` for Smart Week | M16, M17, M05, **M18 and K40 (steps: `features/readiness.js:40` reads `PR.ds` and the step goal)** | `LEG/tests/coachcalc.test.js`; readiness oracle by headless run |
| Weekly review | `LEG/web/js/features/weekly.js` (reads `PR.ds`, line 21); derived only, no stored state | M05, M10, M18 | readiness and weekly oracle by headless run at the fixed date below |
| Trends, history screens | run summaries, body, fitness, steps, loads | M10, M15, M18, M14 | headless run plus domain tests |

**Oracle method [I].** Two complementary oracles, both outside the Native app. (1) A Node harness (`tools/oracle/`, proposed) loads the Legacy engine files and writes golden JSON into `domain/src/test/resources/golden/`; Kotlin tests compare. (2) For DOM-bound values (`stats()`), a headless-browser run of `LEG/web` with the fixture imported through Legacy's own `doImport`, as the Legacy Python UI tests do [V files exist; not run]. The frozen Legacy source stays in the repository as the golden-test oracle (D25). **Fixed date.** Every oracle run uses an injected fixed date `ORACLE_TODAY` (a `Date` shim in the Node `vm` and in the headless run), and Native's `ParitySheet` and goldens take the same `parityDate` from the injected `Clock`, so `todayIdx()`-dependent values (streak, readiness today) compare like for like (Part 2 LGX-10). The day-status resolver still takes no step value (Part 2 STP-19).

### 8.5 P10a and P10b

**P10a (before AT) covers:** M01–M21, every K, UK and AL row dealt with as in the registers above, the AT baseline importer, the REHEARSAL importer, the oracle harness and fixtures. Entry: persistence (P3) and the engines of 8.4 ported (P1); the Legacy census (P0.11) and the S-REAL parser-only dry run on RF1 (P3.12) precede the importer's completion. Exit: SG-AT fidelity conditions.

**P10b (after AT) is add-only.** It can never overwrite Native data (6.5). An item belongs in P10b only if **all** hold:

| ID | Entry criterion |
|---|---|
| PB-1 | No derived value in 8.4 depends on it |
| PB-2 | It is written add-only through the repository, with provenance and a job ID |
| PB-3 | It has its own fixtures and tests |
| PB-4 | The owner approved it in writing (G-DISP or G-RECOV) |
| PB-5 | No ledger row required at SG-AT depends on it |

**Initial P10b catalogue.** (a) RECOVERY of historical swaps (AL01) and missing step day totals (AL03), if approved. (b) POST_CUTOFF_ADOPT items (7.6), including `undatable_late` entries with explicit programme attribution. (c) Typed adoption of raw values once their feature ships: `reminder.nudges` (K15), `ncp` (K09), `amo` and `v2Theme` (K13, K20), `bmode` (UK02), only where no Native setting row exists. (d) Route re-attach, add-only and never a repair, from the archived Legacy export or a Layer A complete export for runs marked `unavailable`, including routes lost after the commit (Part 2 ATX-02d), using the deterministic run IDs and the evidence-based pairing of Part 2 LGX-05 (9.6).

### 8.6 Fixtures, fidelity proof and spikes

**Synthetic fixtures** (generated by a committed script, deterministic, safe to publish):

| ID | Content |
|---|---|
| F01 | One 28-day plan, minimal progress |
| F02 | 12 plans |
| F03 | Inserted rest days and a 500-entry `schedMap` |
| F04 | Rest (`x = 1`) and closed (`x = 2`) days around streak edges |
| F05 | Routes: runs near Legacy's decimated size (about 501 points) and runs above 520 points as hostile input, 10 runs in one day, a run crossing midnight, runs on DST dates, a run under 5 points |
| F06 | `setLog` for 60 exercises over 300 days, non-ASCII names, `reps` pairs |
| F07 | Readiness, check-ins, soreness, level |
| F08 | 500 step days |
| F09 | All 40 K keys at range boundaries, six UK keys, three unknown keys |
| F10 | Hostile and invalid: oversized, wrong types, newer schema, wrong app, duplicate plan keys |
| F11 | Plan-key collisions after sanitising |
| F12 | Size stress for timing |
| F13 | The pair of two exports of one history: runs appended, `rsum` pushed past 10 entries so the oldest shifts, a shifted `reps` window, a reschedule, a deleted run (for `T-LGX-02`) |

**Redacted real-data fixture RF1.** Made on the owner's own PC or phone by a committed redaction tool (`tools/redact/`, proposed) that removes free text and profile identifiers and replaces coordinates with a synthetic route of the same point count and timing; dates are kept so classification is tested. RF1 lives only in private storage, never in the public repository and never in CI. The public artefact is `rf1.expected.json`: counts and the SHA-256 of the canonical redacted file. The parity run is executed by the owner locally or in-app; its result (counts and pass or fail) is logged as evidence.

**Spikes.**

| ID | Question | Method |
|---|---|---|
| S-RECOV | Can Legacy storage be read read-only on the owner's phone? Which package is it (A5, resolved at source, phone confirmation [U])? | `adb shell pm list packages` filtered for `arya`; `adb shell dumpsys package <id>` and read the debuggable and backup flags. Legacy is built with `assembleDebug` [V `LEG/.github/workflows/build.yml`], so the APK is probably debuggable [I]; only if it is, `run-as <id>` read-only copy. **Scope: both stores** (Part 2 LGX-04): SharedPreferences (`arya_steps`, `arya_voice`, `arya_widget`, `arya_sync`) and the WebView profile (localStorage LevelDB holding the `aryaApp2` JSON with plans, `swaps`, `coach`, and the `ax*` keys; IndexedDB `aryafit-lib`). Output: yes or no per field. Legacy is never modified |
| S-REAL | Does the real export hold keys beyond K and UK, or differ from the fixtures? How many programmes have activity (R-ATTR)? Are there routes under 5 or over about 501 points, and how long are `rsum` arrays? | Parser-only dry run on RF1 (Part 2 P3.12); nothing is imported |

### 8.7 Tests, risks and acceptance

| ID | Test (proposed, none run) | Pass condition |
|---|---|---|
| T-MIG-01 | Envelope and hostile-input validation (F10) | refused or sanitised with a reason; no crash |
| T-MIG-02 | Oracle parity: programme percentage, streak, PRs, progression, level, readiness, trends on F01–F09 | integers exact; floats within 1e-9 relative |
| T-MIG-03 | Characterise `AxLoads.cleanLog` and `AxNudge.clean` | ID parts for `weight_log` fixed; nudge blob schema written down |
| T-MIG-04 | Key coverage | every one of K01–K40 and UK01–UK09 typed, raw-preserved or reported; unknown keys listed; zero silent drops |
| T-MIG-05 | Disposition tables | every M, K, UK and AL row has a disposition and a phase |
| T-MIG-06 | `lvl` and `lrd` ordering on plan generation and undo | equals the Legacy golden |
| T-MIG-07 | Route fidelity flag and pairing | every imported route flagged `legacy_decimated`; no 520-point detector; route-only, summary-only and more-than-10-runs fixtures pair by evidence (Part 2 `T-LGX-03`, `T-LGX-05`) |
| T-MIG-08 | Re-import after the AT baseline (second export) | zero writes (PRV-12) |
| T-MIG-09 | RF1 parity (owner-run) | counts equal `rf1.expected.json`; parity sheet equals Legacy screens |
| T-MIG-10 | F12 import time on the owner's phone | at most 60 s [I threshold], no ANR |

Part 2 adds `T-LGX-01` to `T-LGX-10`: census coverage, two-export idempotency, route pairing, plan-key fixtures, decimation flag, trigger survival, readiness and weekly parity at a fixed date, late-export classification, schema registry, stale-document grep.

**Risks.** R-ATTR: global logs keyed by plan-relative day index cannot be attributed to a plan with certainty (AL18). Mitigation: import unattributed, show a one-time owner decision, never guess silently. R-SHAPE: `weight_log` and nudge shapes are traced only by characterisation (T-MIG-03). R-REAL: the real export may differ from the synthetic fixtures; RF1 is the control. R-OLD: older Legacy backup versions are refused (MIG-10); the AT export comes from the current Legacy.

**Acceptance (measurable).** T-MIG-01 to T-MIG-10 pass. RF1 report: zero invalid items, zero silent drops, every lossy item acknowledged. All K, UK and AL rows (40 + 9 + 21 = 70 at the 6 Dec census, generated from the registry) carry an approved disposition before SG-AT. Re-import writes zero rows. **Evidence to log.** Oracle golden files and diff output, the RF1 counts report, the owner's G-DISP record, S-RECOV and S-REAL outcomes. **Rollback.** Before AT: reset test data and re-run. After AT: controlled repair (6.6) or undo of the batch (6.7).

---

## 9. Backup and restore: Layer A (AERUNO-managed) and Layer B (Android Auto Backup) (D26)

**Objective.** Make sure the owner's data survives a lost phone, a bad import, a bad update and a mistaken restore, with two independent safety nets. **Why.** After AT, Native is the only record (D24). D26 approves both layers: A is the one the owner controls and the one every acceptance test relies on; B is supplementary. **Unblocks.** AT (checklist ATC-09), post-AT Native-only Beta, cutover acceptance. **Needed by.** A1 and manual export (A2) before SG-BETA; scheduled export (A3) and Layer B before SG-AT; independent restore evidence for both before SG-AT.

### 9.1 Requirements

| ID | Requirement |
|---|---|
| BAK-01 | MUST: Layer A is complete on its own: snapshots, manual export, scheduled export to a user-chosen folder, checksums, versioning, preview, validation and restore. No acceptance test may depend on Layer B |
| BAK-02 | MUST: Layer B is supplementary. Its loss changes nothing about Layer A, and an independent restore test passes with every Layer A file removed |
| BAK-03 | MUST: every backup file carries a manifest and per-file SHA-256. A restore refuses a file that fails any check and leaves the store untouched |
| BAK-04 | MUST: formats are versioned. A reader accepts every older format version and refuses a newer one with a clear message |
| BAK-05 | MUST: a half-written file never validates, and a filename is never evidence. A backup is a valid completed backup only if its ZIP parses with a valid central directory, `COMPLETE.json` is the last entry (manifest SHA-256, entry count, total size, `createdAtUtc`, `backupId`), every entry matches `SHA256SUMS`, `manifest.backupId` equals `COMPLETE.backupId`, and for app-written files a `backup_record` row is `VERIFIED` with the same `backupId` and whole-file SHA-256 (or the owner imports it explicitly and the other checks pass). Restore, retention and the picker reject anything else (Part 2 BKX-01 to BKX-04) |
| BAK-06 | MUST: no backup contains a secret, signing key or token, and no log or audit file contains coordinates |
| BAK-07 | MUST: the app never promises an exact execution time for scheduled work (9.4). It shows the last verified success and a freshness state |
| BAK-08 | MUST: GPS route inclusion is an explicit, recorded choice per channel (9.3). It is never silently included or excluded |
| BAK-09 | MUST: a backup taken while Room is being written is still consistent: both databases are captured under one barrier (9.2) |
| BAK-10 | MUST: restore follows the single protocol in 7.7, whatever the source |
| BAK-11 | MUST: scheduled export stays off until NS-08 is recorded; plaintext is never described as safe (Part 2 BKX-05, OD-12) |

### 9.2 Layer A1: rolling private snapshots

- **What.** A raw safety copy in `files/snapshots/snap_<utc>.aerunosnap`: a ZIP with `manifest.json` (`kind = snapshot`), `aeruno.db` and `aeruno_routes.db`. It is the fast, internal net. It restores only into the same lineage with a schema not newer than the app (DAT-02).
- **When.** Before every import, repair, undo, restore, AT and Room migration; once a day when the app is idle (opportunistic WorkManager job, with a catch-up when the app next moves to the background and the last snapshot is overdue).
- **Pre-migration copy.** Before opening a database whose `user_version` is older than the app's schema, copy both files first (`T-BAK-A3`).
- **Consistency (BAK-09).** A `BackupBarrier` in the repository layer takes an exclusive lock that pauses all writes to both databases (maximum hold 5 s; on timeout retry later). A run in progress keeps appending fixes to its durable run spool; the barrier pauses only the drainer that moves spooled points into Room (Part 2 GPS-09 to GPS-12), so no fix is held only in memory and none is lost beyond T1. Inside the barrier each database is copied with `VACUUM INTO` (preferred; also compacts). The copy is opened read-only, `PRAGMA integrity_check` runs, and table counts are compared with the live database inside the same barrier. `VACUUM INTO` needs SQLite 3.27 or newer; the SQLite version on the owner's phone is [U] (spike S-VAC: `SELECT sqlite_version()` plus an instrumented `VACUUM INTO` test). Fallback if the spike fails: `PRAGMA wal_checkpoint(TRUNCATE)` followed by a file copy inside the barrier.
- **Atomicity.** Validity is decided by BAK-05 and Part 2 BKX-01, not by a name: write `<n>.partial`, flush, verify by reading back, then finalise (9.4). Snapshots are verified before any retention step counts them.
- **Retention and limits:** 9.7.

### 9.3 Export format (A2 and A3) and GPS route privacy (G-PRIV)

**Format [I].** One ZIP per export: `AERUNO_<appIdShort>_<yyyyMMdd-HHmmss>Z[_PREAT_TESTDATA]_<transferShort or none>.aerunobak`.

| Entry | Content |
|---|---|
| `manifest.json` | `formatVersion`; `kind` (`export` or `auto_payload`); `createdAtUtc`; `tz`; `appId`; `signingCertSha256`; `appVersion`; Room versions of both databases; `registryVersion`; `authority` block (7.7); `dataHighWaterUtc`; row counts per table; `complete` (true or false); `excluded` list; `includesRoutes`; per-file SHA-256; `completeness` (5.9) |
| `data/<table>.ndjson` | One JSON object per row, stable field names, provenance block included. Covers every EXPORTED table, including `setting` (portable settings, D23) and `import_meta` |
| `authority.json`, `audit.ndjson` | The AT record and the audit trail (no coordinates, BAK-06) |
| `routes/run_point.ndjson.gz` | Present only if route points were included |
| `SHA256SUMS` | Hash of every other entry |
| `COMPLETE.json` | **Last entry.** Manifest SHA-256, entry count, total size, `createdAtUtc`, `backupId` (BAK-05; Part 2 BKX-01) |

Logical NDJSON is the canonical backup format because it survives schema changes and can be read without the app. Additive changes keep `formatVersion`; any change to the meaning of a field bumps it (BAK-04). Size is [I] about 160 KB per hour of GPS before compression at 3,600 points per hour (V11 F5); the main data without routes is small.

**GPS route privacy analysis.** Route points reveal home, work, routine and absences. They also dominate backup size. The owner decides per channel (G-PRIV). Defaults below are adopted when v1.2 is approved unless the owner objects before the first real-data build; each states what changes if the owner chooses otherwise.

| Channel | Default | Reason | If the owner chooses otherwise |
|---|---|---|---|
| A1 private snapshot | Include | App-private, same sandbox as the live database; needed for a faithful rollback | Excluding would make a snapshot rollback lose every route |
| A2 manual export | Ask each time (`backup.routes.manual = ask`): the export screen shows the route size and a plain privacy sentence and remembers a chosen answer | The owner sees the destination at that moment | `include` always: simplest, riskiest if the destination syncs to a cloud. `exclude` always: backups are marked `complete = false` |
| A3 scheduled export | Unset (`backup.routes.scheduled = unset`). The schedule cannot be enabled until the owner chooses include or exclude | Unattended writes to a folder the app cannot classify (local or cloud-synced) | `include`: complete unattended backups. `exclude`: private but incomplete; route re-attach later needs a manual complete export |
| B cloud (Auto Backup) | Exclude, fixed, not a setting | Precise location history would go to a cloud account without a per-export choice; routes would also threaten the size quota (9.5) | Including raw route data risks quota failure for the whole backup (9.5) and weakens privacy |
| B device transfer | Exclude (same payload as cloud) | Simplicity; the app is sideloaded, so device transfer may never apply (9.5) | A separate full payload for transfer is a possible later improvement (D-D2D, low priority) |
| AT receipt, audit, logs | Never contain coordinates | BAK-06 | none |

**Completeness rule.** An export with `includesRoutes = false` has `complete = false`. It is valid and restorable; runs without points get `route_state = unavailable` (DAT-04). The AT checklist (ATC-09) needs at least one verified `complete = true` export. Privacy zones or coarse-trimmed routes are a possible later feature [I] and are not assumed here.

### 9.4 Manual and scheduled export

**Manual export (A2).** Me, Data, Export. `ACTION_CREATE_DOCUMENT` picks the destination. `ACTION_CREATE_DOCUMENT` creates the final-named document at once, so rename is not available. The app records `backup_record` as `WRITING` with the `backupId` and remembers the document URI device-locally (DL-15), streams the ZIP, writes `COMPLETE.json` last, closes, **re-opens and verifies every check of BAK-05 and the whole-file SHA-256**, and only then sets `VERIFIED` and shows "Verified" with the hash and size. After a failure or process death the next launch sets `INCOMPLETE` and tries to delete the document it created (Part 2 BKX-02). Every manual export shows the plain privacy statement (Part 2 BKX-05). The hash is the one the owner records for archives (ATC-04).

**Scheduled export (A3).**
- **Policy gate.** Scheduled export cannot be enabled until NS-08 `backup.privacy.recorded` is true (SET-12, BAK-11); the Authority Transfer does not enable it by itself (7.5 steps 8 and 9, Part 2 BKX-05, BKX-06).
- **Folder.** `ACTION_OPEN_DOCUMENT_TREE`, then `takePersistableUriPermission` for read and write; the grant survives reboots [D]. The URI lives in DL-03, never in a backup. Some persisted URIs may be unusable until the device is first unlocked [D], so a run before first unlock retries later.
- **Mechanism.** WorkManager periodic work. A periodic request has a 15-minute minimum interval, may be delayed by Doze and battery optimisation, and with constraints does not run until they are met [D, `PeriodicWorkRequest`, 3 Dec 2026]. Therefore: no exact alarms, no foreground service, and **no promise of an execution time**. The UI says "about every day or week, when the phone allows".
- **Freshness (BAK-07).** The backup card shows the last verified success and a state: current (within 1.5 times the interval), stale (up to 3 times), overdue (beyond). When overdue, the next app foreground or background runs a catch-up export.
- **Failures.** Lost folder grant, deleted folder, full storage or a locked device give an in-app banner and exponential retry. A persistent failure also raises a notification if the notification permission is granted. No failure touches the store.
- **Write protocol (Part 2 BKX-03).** Create `<n>.aerunobak.partial` in the folder, write, verify by reading back, then try `DocumentsContract.renameDocument`. If the provider cannot rename (`FLAG_SUPPORTS_RENAME` absent, or no URI returned [U per provider; settled by `T-BKX-02` and the owner's real providers, U-BKX-2]), **copy** into a new final-named document, verify it, then delete the `.partial`; a crash during the copy leaves a final-named file without `COMPLETE.json`, which BAK-05 rejects and cleanup removes. Records in `WRITING`, `INCOMPLETE` or `INVALID` older than 24 h, and their documents, are deleted by the app, only those it created (tracked by `backupId`, also an 8-character name suffix).
- **Retention.** `backup.schedule.keep_count` newest files (NS-03). Only files matching the AERUNO name pattern, created by this app and listed in `backup_record`, are ever deleted, and only after a newer file verified. The only verified file is never deleted. Retention counts only `VERIFIED` records.
- **Record.** Each run writes `backup_record` (kind, time, size, SHA-256, includes_routes, destination label, result, `verified_at`, authority state). The label is not the URI.

### 9.5 Layer B: Android Auto Backup (supplementary)

**What the platform does [D, fetched 3 Dec 2026, `developer.android.com/identity/data/autobackup.md.txt`].** Backup runs only when the user enabled it, at least 24 hours have passed, the device is idle and on Wi-Fi (unless mobile data is allowed); "roughly every night, but a device might never back up". The system stops the app during backup and ignores foreground apps by default. Only the most recent backup is kept, in a private Drive folder, end-to-end encrypted on Android 9 and higher when the user has a screen lock. Restore happens when the app is installed, after the APK is installed and before it can be launched. By default the system includes files, shared preferences and the database directory, and excludes the cache, code cache and `getNoBackupFilesDir()`. For apps targeting Android 12 or higher, `android:dataExtractionRules` controls cloud backup (`<cloud-backup>`) and device transfer (`<device-transfer>`). If an `<include>` is given, only the included files are backed up, `<exclude>` wins, and paths do not accept wildcards or `..`.

**Two decisions.**

*Quota: documents disagree [D, A6].* The Auto Backup page says each app gets up to 25 MB and that above it the system calls `onQuotaExceeded()` and does not back up to the cloud. The backup-testing page (dated 2026-02-26) says Android 12 and higher allow "2 MB for cloud backup" and 2 GB for device transfer. Layer B is designed to the stricter bound. S-QUOTA measures the truth.

*Raw database files versus a logical payload.* Including `aeruno.db` directly (B1) is rejected [I]: the system restores before the app can validate anything, so authority checks (7.7), schema-downgrade protection (DAT-02) and integrity checks are bypassed; a write-ahead-log file can be copied out of step; two databases cannot be captured as a pair; and the size risk above would silently disable all of Layer B. **Chosen design (B2):** the app writes one self-contained payload, `files/auto_backup/aeruno_auto.aerunobak`, in the export format of 9.3 with `kind = auto_payload`, routes always excluded. Only that directory is included. On restore the system puts that file back, and the app then runs the normal validated restore (7.7). One format, one restore path, a consistent snapshot, and a payload far below the quota.

**Payload rules.**
- Written when data changed and the app moves to the background, at most every 15 minutes, and after AT commit and after a restore. It is generated inside the barrier from one read transaction (BAK-09), so it is internally consistent.
- Size budget: target 1 MB, warn at 1.5 MB, hard limit 2 MB [I, from A6]. Shedding order if over: older audit events (keep 200), then raw `import_meta` older than the AT baseline (acceptable only because Layer A's post-commit `AUDIT_EXPORT` holds the same information; the manifest records `shed` and the card says "automatic backup is incomplete: keep a manual export"; Part 2 BKX-07); if still over, the payload is not written and the backup card says "automatic backup too large, rely on exports". Measured size on RF1 and F12 is test T-BAK-B7.
- Step day totals travel in the payload only if the owner confirms it (Part 2 OD-09); the payload carries `authority_state` and the manifest fields `appId` and `signingCertSha256` (Part 2 BKX-11). Device-local step baselines and Health Connect state are excluded (DL-06, DL-13).

**Manifest and rules [I; proposed paths].** `app/src/main/AndroidManifest.xml` changes from `allowBackup="false"` [V current] to:

```xml
<application
    android:allowBackup="true"
    android:dataExtractionRules="@xml/data_extraction_rules" ... >
```

`app/src/main/res/xml/data_extraction_rules.xml`:

```xml
<data-extraction-rules>
  <cloud-backup disableIfNoEncryptionCapabilities="true">
    <include domain="file" path="auto_backup/"/>
  </cloud-backup>
  <device-transfer>
    <include domain="file" path="auto_backup/"/>
  </device-transfer>
</data-extraction-rules>
```

- Excluded by construction: both databases and their journals, DataStore (device-local), `files/snapshots/`, staging and restore directories, the bootstrap mirror (`noBackupFilesDir`).
- `disableIfNoEncryptionCapabilities="true"` means no cloud backup on a device without a screen lock [D]. Layer A is unaffected.
- No `fullBackupContent`: with minSdk 31 no Android 11 device can install the app. Lint behaviour on a missing `fullBackupContent` is [U] (checked by the first CI lint run).
- No `<cross-platform-transfer>` section. The platform says a mode with no rules is fully enabled [D], but cross-platform transfer (Android 16 QPR2) needs a matching app on the other platform identified by bundle and team ID [D], and none exists. [U]: confirm on an Android 16 QPR2 device that nothing transfers.
- A custom `BackupAgent` is optional. If added only to record `onQuotaExceeded()` and `onRestoreFinished()` as a marker file in `noBackupFilesDir`, it must set `android:fullBackupOnly="true"` and must not touch the `Application` subclass or content providers, because the system runs it in restricted mode [D].

**Restore on first launch.** If the system restored `files/auto_backup/` and no database exists, the app offers "Automatic backup found" with date, counts and authority state and runs 7.7. Restore marks every run `route_state = unavailable` (no points), sets DL-02 and shows the age of the payload.

**Unproven for this project's distribution [U].** The owner installs APKs from CI, not from Play. The documentation says restore happens when the app is installed from Play, during device setup or with `adb install` [D]; it does not say that installing an APK by hand triggers it. Whether a restore also requires the same signing certificate as the backup is not stated on the fetched page [U]. Tests T-BAK-B3 and T-BAK-B8 settle both. Until then Layer B is a possible extra, not a plan input.

### 9.6 Restore (all sources)

Restore follows 7.7 exactly. Source-specific points:
- **Snapshot (A1):** raw database files; same lineage; schema not newer than the app; staging restore then swap.
- **Export (A2, A3):** NDJSON rows are inserted into fresh staging databases through the repository's restore writer, which preserves provenance columns exactly (restore does not create a new import job and does not change `rev`).
- **Payload (B):** the same reader as an export; `complete = false` by construction.
- **Routes after restore.** Runs without points are `route_state = unavailable` and the UI says so. Route re-attach (P10b catalogue item (d), 8.5) restores points from a complete export by the deterministic run ID; it only adds points to runs that have none.
- **Marker.** DL-02 records the restore job. First launch after a restore also runs the 5.8 effects.
- **Old files.** `*.pre_restore` is kept at least 7 days and until the owner confirms.

### 9.7 Retention and limits

| Item | Rule [I unless noted] |
|---|---|
| A1 snapshots | Newest 7 daily and 4 weekly; every pre-event snapshot of the last 30 days, never fewer than the latest 3; total cap the larger of 200 MB and 3 times the live database size. Low storage (under 500 MB free): remove oldest dailies first; pre-event snapshots from the last 7 days are never removed; if the cap still cannot be met, skip and warn |
| A2 manual export | Never deleted by the app |
| A3 scheduled export | `keep_count` 3 to 60, default 14; deletion rules in 9.4 |
| B payload | One file, overwritten. Android keeps only the latest backup [D]. Size budget in 9.5 |
| `*.pre_restore` | At least 7 days and until confirmed |
| Export size | Warn above 100 MB; routes dominate |
| Audit in export | All events, but the B payload sheds as in 9.5 |

### 9.8 Independent restore tests

"Independent" means: the Layer A tests run with the system backup switched off (`adb shell bmgr enable false`), and the Layer B tests run on a device from which every Layer A file has been removed. **Destructive-test rule (Part 2 BKX-09, QA-11):** a test that uninstalls, clears data or restores over the primary store runs only while the primary store holds no AUTHORITATIVE data, and Layer B tests run on the Zone-4-signed production build (Part 2 IDN-12, BKX-08). After the transfer, backup proof uses non-destructive variants: restore into the rehearsal store, and for Layer B only the payload written, its size and its manifest; re-running `T-BAK-B1` to `B8` after the transfer needs a second device or Android user and the owner's explicit consent.

| ID | Test (proposed, none run) | Environment | Pass condition |
|---|---|---|---|
| T-BAK-A1 | Export, clear data, restore | emulator or CI instrumented [U infrastructure; S4 test-stack spike settles it]; owner phone | per-table canonical SHA-256, counts, settings and parity sheet all equal |
| T-BAK-A2 | Snapshot taken before an import, then restore | same | state equals the pre-import state |
| T-BAK-A3 | Pre-migration copy exists before a schema upgrade | instrumented | both files copied before the first write |
| T-BAK-A4 | One flipped byte; truncated ZIP; missing `SHA256SUMS` line | unit | refused with a reason; store untouched |
| T-BAK-A5 | Newer format or schema refused; older format migrated | unit and instrumented | as stated |
| T-BAK-A6 | Scheduled export: `.partial`, verify, finalise by rename or copy-and-delete, retention deletes only own `VERIFIED` files (Part 2 `T-BKX-02` to `T-BKX-04`) | instrumented with WorkManager test helpers; then real device | correct files; no foreign file deleted |
| T-BAK-A7 | Folder grant revoked, folder deleted, storage full | instrumented | banner and retry; no store change |
| T-BAK-A8 | Route channels: export with and without routes, restore, then re-attach from a complete export | instrumented | `route_state` correct; re-attach adds points only to runs without them |
| T-BAK-A9 | Restore authority matrix | unit and instrumented | equals `T-ATR-05` |
| T-BAK-A10 | Kill the process during snapshot, export and restore | instrumented | no file passes BAK-05 unless complete, whatever its name (Part 2 `T-BKX-01`, `T-BKX-05`); old or new store, never a mix (Part 2 `T-ATX-10`: WAL companions) |
| T-BAK-A11 | Writes during a snapshot with a run in progress | instrumented | pair is consistent; every `present` run has its point count; no spooled fix lost beyond T1 (Part 2 `T-GPS-07`) |
| T-BAK-B1 | Cloud backup and reinstall, using the platform script (`bmgr backupnow`, uninstall, reinstall) [D] | owner phone with a Google account | app offers and completes a validated restore with no Layer A file present |
| T-BAK-B2 | The same with the local transport (`bmgr transport com.android.localtransport/.LocalTransport`) [D] | emulator or device | as B1; repeatable |
| T-BAK-B3 | The owner's real install method (CI APK installed by hand) | owner phone | restore occurs or not; the outcome is recorded either way |
| T-BAK-B4 | Exclusion proof after a restore | owner phone | only `files/auto_backup/` came back; no database, DataStore, snapshot or route file |
| T-BAK-B5 | Device-to-device test mode script (`backup_enable_d2d_test_mode`) [D] | owner phone | as B1 |
| T-BAK-B6 | S-QUOTA: payloads of 0.5, 1.5, 3 and 30 MB on the real transport; read logcat for the transport-quota and `onQuotaExceeded` messages [D] | owner phone | the real cloud quota is recorded; A6 is closed |
| T-BAK-B7 | Payload size on RF1 and F12 | unit | within the 1 MB target; shedding works above it |
| T-BAK-B8 | A build signed with a different key restores or does not | two builds | outcome recorded (settles the signature question) |

### 9.9 Privacy, security and open decisions

- Exports and snapshots hold health-type data and, if chosen, location. They are plain ZIPs in a location the owner picks, so the owner should choose private storage. Layer B is end-to-end encrypted by Android when a screen lock exists [D].
- Optional passphrase encryption of exports (D-ENC) is decided together with G-PRIV as Part 2 **OD-12 [OPEN]** **before the first scheduled export**; until then scheduled export stays off and plaintext is never described as safe. Encryption adds a risk of losing the passphrase and the backup together. If the owner chooses it, it is built in Part 2 P9.12 before SG-AT; it is not otherwise needed for AT (the AT proceeds with scheduled export off, ATC-09).
- No signing key, token or secret is ever written into a backup (BAK-06).

### 9.10 Acceptance, evidence, risks and rollback

**Acceptance (measurable).** T-BAK-A1 to A11 pass. S-VAC and S-QUOTA outcomes recorded. At least one verified `complete = true` export exists from the production build (ATC-09). Scheduled export, if enabled under OD-12, has produced at least 3 verified files on the owner's phone over normal use (supplementary evidence, not a quota of runs). Part 2 `T-BKX-01` to `T-BKX-10` pass. T-BAK-B1 to B8 are each recorded as PASS, FAIL or INCONCLUSIVE on the Zone-4-signed production build before SG-AT (Part 2 P10a.9, BKX-08); B2, B5 and B7 pass where applicable. Layer B is labelled "unproven" in every status screen until T-BAK-B3 passes.

**Evidence to log.** CI run URLs; the owner's device logs of B1 to B6 (logcat excerpts); sizes and hashes of the verified exports; the backup card screenshot; the G-PRIV record (channel by channel).

**Risks.** The cloud quota is 25 MB or 2 MB depending on the page (A6). Auto Backup may never run on a sideloaded app (9.5). A scheduled export can silently stop (mitigated by the freshness state, BAK-07). An owner who excludes routes everywhere cannot restore them (mitigated by the completeness rule). **Rollback.** A bad backup change is code: revert it; existing verified exports remain readable because older format versions are always accepted (BAK-04).

---

## Integration status after the 7 Dec 2026 harmonisation (temporary; delete at final integration)

This block is not part of the plan. It records what was applied to Part 1 and what Part 1 still obliges the later parts to carry.

### H1. Applied edits

| Source of the edit | Applied where |
|---|---|
| Integration notes N-NS (namespaces, header, archive) | Part 1 conventions, A8, evidence basis |
| P1-REG-5, P1-STP, Part 2 amendment (1) | 5.4, 5.6, 5.7 (NS-07, NS-08, DL-13 to DL-15, UK07 to UK09, UK06), SET-12 |
| P1-SCH, Part 2 amendment (2) | 5.3, 6.1, 6.2 (PRV-03), 6.3, DAT-06, DAT-07 |
| P1-ID, P1-6.4, P1-6.5 | 6.3, PRV-14, 6.4 step 5, 6.5 (`undatable_late`), 6.8 |
| P1-AT-7.2 to 7.5, P1-LATE-7.6, P1-RST-7.7, P1-RH-7.9, Part 2 amendments (3) and (4) | 7.1 (ATR-12 to ATR-14), 7.2, 7.3, 7.4 (ATC-09 to ATC-14), 7.5, 7.6, 7.7, 7.8, 7.9 |
| P1-REG, P1-RTE, P1-PAR, P1-LED, P1-MISC, Part 2 amendment (5) | 8.1 to 8.7 (M07 to M13, M18, M20, M22, M24, M26; AL01 to AL21; 8.4; F13; S-RECOV; S-REAL; T-MIG-04, T-MIG-07) |
| P1-GPS, P1-BAK, P1-PRIV, P1-LB, Part 2 amendment (6) | 9.1 (BAK-05, BAK-11), 9.2 to 9.5, 9.8, 9.9, 9.10 |
| Part 1 H5 (sections 1 to 4 integration amendments) | Applied in `AERUNO_HANDOFF/MASTER_DEVELOPMENT_PLAN_v1.2/01_SECTIONS_1-4_INTEGRATED.md` |

### H2. What the later parts carry

- **Part 2** carries the contracts of 12.3 (ATX), 12.4 (BKX) and 12.5 (LGX), the task graph, and the tests `T-ATX`, `T-BKX`, `T-LGX`, `T-LEG-D`. Layer B payload work is task P10a.8 and its restore proof P10a.9, both before SG-AT (not P12); scheduled export is P9.11 behind the privacy gate P9.12.
- **Part 3** (not started) carries: the 34-row ledger with the data mapping of Part 2 LGX-11; risks R-AT-STEP, R-SPOOL, R-LEGACY-SVC, R-PLAN-REL, R-CENSUS, R-PRIV in addition to R-ATTR, R-SHAPE, R-REAL, R-OLD, R-QUOTA, R-SIDELOAD, R-SCHED, R-TZ, R-ROLLBACK, R-CLOUDSYNC, R-TRIG; the open owner decisions in `AERUNO_HANDOFF/MASTER_DEVELOPMENT_PLAN_v1.2/SUPPORT/OPEN_OWNER_DECISIONS_UPDATED_2026-12-07.md`; the unverified items with their methods.

### H3. Owner items

- **G-DISP** content: the K, UK and AL tables, all rows (40 + 9 + 21 = 70 at the 6 Dec census, generated from the registry; each a proposal). **G-RECOV** is a sub-decision of G-DISP, decided per field after S-RECOV.
- **G-PRIV** and **D-ENC** are decided together as Part 2 **OD-12** before the first scheduled export; the channel defaults of 9.3 stand until the owner objects.
- **OD-06** (AT-day step policy) is open; **R-ATTR** is raised only if the RF1 dry run (P3.12) shows more than one programme with activity.
- **Engineering proposals [I] registered, not owner decisions:** raw preservation of unmapped legacy values; Layer B as a logical payload (B2); logical NDJSON as the canonical export format; deterministic UUIDv5 import IDs with provenance and tombstones; the same-day cutoff rule and the post-commit task machine; the rehearsal store; the backup validity contract.
- **Thresholds that are proposals [I]:** 150 ms boot read, 60 s import, 1 MB and 2 MB payload bounds, 7 daily and 4 weekly snapshots, 200 MB or 3 times the live database as snapshot cap, 5 s barrier, 7-day `*.pre_restore`, 120-minute dead interval, `spool_sync_s` 2 s, 5-minute and 20% route pairing tolerances.

### H4. Unverified items and the method that settles each

See `AERUNO_HANDOFF/MASTER_DEVELOPMENT_PLAN_v1.2/SUPPORT/INTEGRATION_CHANGE_LOG_2026-12-07.md`, section "Remaining [U] and how each is settled", and Part 2 `AERUNO_HANDOFF/MASTER_DEVELOPMENT_PLAN_v1.2/SUPPORT/UNVERIFIED_ITEMS_AFTER_PART2_AUDIT.md`. Every [U] in Parts 1 and 2 names its test or spike inline; the register adds the phase or gate each one blocks.

### H5. Self-check of Part 1

Counts confirmed by the assembly and verification script on 7 Dec 2026 [S, document consistency only]: K 40, UK 9, M 26, AL 21, fixtures F01 to F13; the K, UK and AL registers total 70 rows; section 5 to 9 headings in order; no unresolved section reference and no unresolved Part 2 task, gate, OD or requirement reference in Part 1 and sections 1 to 4, checked against the audit-corrected Part 2; identifiers were checked by script, and the only hits were two notations reviewed by hand (the combined row `DL-04, DL-05`, and the register IDs `U-SRC-1` to `U-SRC-3` and `U-BKX-2`, defined in the change log).

---

# AERUNO Native — Master Development Plan v1.2 — PART 2 (sections 10–16)

**Status:** PART 2 OF 3. CLEAN INTEGRATED WORKING DRAFT. Not final, not frozen. This edition preserves Claude Account 1's sections 10–16 and the audit corrections from Claude Account 2, with the 7 Dec integration updates applied. The audit disposition matrix is retained separately at `AERUNO_HANDOFF/MASTER_DEVELOPMENT_PLAN_v1.2/SUPPORT/PART2_AUDIT_DISPOSITION_MATRIX.md`. No owner decision was made or changed by this cleanup.
**Date:** original draft 5 Dec 2026; audit correction 6 Dec 2026; sections 1–9 integration 7 Dec 2026; Part 2 cleanup 10 Dec 2026. **Continues:** sections 1–4 (`AERUNO_HANDOFF/MASTER_DEVELOPMENT_PLAN_v1.2/01_SECTIONS_1-4_INTEGRATED.md`) and Part 1, sections 5–9 (`AERUNO_HANDOFF/MASTER_DEVELOPMENT_PLAN_v1.2/02_SECTIONS_5-9_INTEGRATED.md`). **Covers:** 10 Identity and signing · 11 Security, CI and the update ZIP · 12 GPS and steps · 13 Quality assurance · 14 Dependency graph and critical path · 15 Phases and tasks (P0–P12, with P10a and P10b) · 16 Stages and gates.
**Documentation only.** No application code, Legacy files, Gradle files, manifest, CI workflow or GitHub repository content was modified, built or committed as part of this Part 2 cleanup.

---

## Part 2 conventions (to be consolidated into the shared Appendix A during final integration)

**Evidence tags** as in the v1.2 header: [V] verified in a named file · [S] actually run, with what was run · [D] documented by an authoritative source, URL and date checked · [O] explicit owner decision · [I] engineering recommendation or inference · [U] unknown or untested, with the test that settles it. A test that exists but has not run is never [S].

**Decision-status tags (added in Part 2, because owner-approved items and proposals must not blur).**

| Tag | Meaning |
|---|---|
| **[O]** | Owner-approved decision already in V12P section 2, or an owner instruction in the prompt |
| **[OR]** | Owner-requested requirement received on 4 Dec 2026 (step tracking). It fixes the direction. It does not approve the engineering detail that implements it |
| **[I]** | Engineering proposal. Not approved. Changes only on owner or evidence input |
| **[OPEN]** | Outstanding owner decision. Part 2 recommends but never resolves it (list in this front matter and in section 19, Part 3) |

**Path abbreviations.** `LEG` = `AERUNO_HANDOFF/legacy-reference/`. `V11` = the v1.1 master plan (`AERUNO_HANDOFF/MASTER_DEVELOPMENT_PLAN_v1.2/SUPPORT/MASTER_PLAN_v1.1_REFERENCE.md`), unchanged. The old 01-prefixed v1.1 filename is historical only (AUD-C10). `V12P` = v1.2 sections 1–4. `P1` = Part 1 (sections 5–9).

**Identifier families.**

| Family | Meaning |
|---|---|
| IDN-nn, CI-nn, GPS-nn, STP-nn, QA-nn | Normative requirements (MUST, SHOULD) for identity, CI and security, GPS, steps, QA |
| T-IDN, T-CI, T-GPS, T-STP-Unn, T-STP-Dnn | Proposed tests. **T-STP-U** = software test with fakes (CI). **T-STP-D** = device protocol. All proposed; none has run |
| S2, S2h, S2r, S3, S4, S5, S1, S-CI-ENV | Spikes (section 14). Part 1 spikes (S-BOOT, S-TRIG, S-VAC, S-RECOV, S-REAL, S-QUOTA) are scheduled in section 15 |
| OD-nn | Open owner decisions raised or touched by Part 2 (below) |
| P0.n … P12.n, P10a.n, P10b.n, PAT.n | Phase tasks (section 15). Task IDs are stable |
| SG-PRE, SG-BETA, SG-AT, SG-NB, SG-R1C, SG-CUT, SG-RET | Stage gates (section 16) |

Stage gates (SG-) are sets of measurable conditions. Owner gates (G-ID, G-KEY, G-PRIV, G-USE, G-DISP, G-AT, G-RET) and open decisions (OD-) are decisions only the owner can make. G-RECOV is a sub-decision of G-DISP (Part 1, A2).

**Two namespaces that must never be matched by number (AUD-namespace).** (1) **Decision-register IDs** `D1` to `D26` and `O1` to `O7` are the owner-decision and recommendation IDs of V11 and V12P. In the cross-check below they are written `V11-D1`, `V11-D3`, `V11-D5`, `V11-D6`. (2) **Audit-finding IDs** are written `AUD-C1…AUD-C10`, `AUD-D1…AUD-D7`, `AUD-E1…AUD-E5`, `AUD-F1…AUD-F6`: the independent audit of v1.2 sections 1–9 (kit file `AERUNO_HANDOFF/MASTER_DEVELOPMENT_PLAN_v1.2/SUPPORT/ORIGINAL_ACCOUNT2_AUDIT_FINDINGS.md`; the audit's own labels were C, D, E, F). `AUD-D1` (step baseline) has nothing to do with `V11-D1` (production ID). The `AUD-` prefix is reserved for audit findings; decision-register IDs retain their original names and meanings.

**Integration and correction conventions.** The Part 1 amendments identified in the audit integration notes have been applied in the integrated sections 5–9 dated 7 Dec 2026. The audit disposition matrix remains available as a separate traceability record; inline edit markers are not part of this clean draft. New identifier families, all engineering proposals [I]: **ATX-nn** (Authority Transfer execution contract, 12.3), **BKX-nn** (backup validity, privacy timing and Layer B proof, 12.4), **LGX-nn** (Legacy source facts and migration contracts that Part 2 schedules, 12.5); tests **T-ATX, T-BKX, T-LGX** and device procedures **T-LEG-D**. Every one of them is proposed and none has run. Nothing in this pass is an owner decision: where a product choice remains, it is tagged [OPEN] (OD-06, OD-12) and the recommendation is marked [I].

---

## Integration status

Part 2 retains the original sections 10–16 content and the corrections made after the independent audit. It is now aligned with the integrated sections 1–4 and Part 1 sections 5–9 dated 7 Dec 2026. The outdated resume record, draft completion report and temporary Appendix AC have been removed from this clean Part 2. Their useful audit traceability and evidence notes remain in the separate SUPPORT files.

**Verification boundary.** Structural checks and source reviews described in the supporting reports are document/static checks only. The Android build, CI workflows, proposed software tests, provider tests and owner-device procedures remain unrun unless a later evidence record explicitly says otherwise. Do not infer implementation completion from a plan requirement or test definition.

**Supporting records.** Audit dispositions, remaining evidence gaps, updated owner decisions, Legacy census notes and the integration change log are in `AERUNO_HANDOFF/MASTER_DEVELOPMENT_PLAN_v1.2/SUPPORT/`.

---

## Cross-check against V11-D1, V11-D3, V11-D5 and V11-D6 (decision-register meanings, not audit findings)

**What the IDs mean here [V].** V11-D1 production app ID, signing custody, repository, distribution (V11 Appendix 1 C; reframed by the owner as D1/D19, V12P section 2). V11-D3 `allowBackup` and extraction rules (V11 Appendix 1 C; V12P conflict 2). V11-D5 closed-day semantics (settled by O7, V12P section 2; E12). V11-D6 steps approach, "evidence from S2 decides" (V11 Appendix 1 C and F14).

| ID | Status of the decision | What the step-tracking design touches | Result | Audit findings that touch it (AUD-*) |
|---|---|---|---|---|
| **V11-D1** | **[O]** for the principle: the first real-data build uses the final production ID and a stable production key. **[OPEN]** for the package name (G-ID), key custody (G-KEY), distribution | Health Connect grants, the sensor baseline and Recording API subscriptions are all per application ID. A grant made to a debug or spike ID does not carry to the production ID. Step arming for AT must therefore happen on the production-ID build. Distribution outside Google Play is [U] for Health Connect grants (T-STP-D01) | No conflict. Adds a dependency: arm steps only on the production-ID build (STP-18). D1 is not resolved by Part 2 | AUD-F4 (production signing before any production-ID rehearsal): met by IDN-12 and the P4.8 prerequisites. AUD-C2 (Legacy ID): IDN-04 corrected |
| **V11-D3** | v1.1 recommendation (no cloud restore) is **superseded** by **[O]** D26 (both backup layers). **[OPEN]**: the Layer B design in P1 section 9.5 (logical payload) is an engineering proposal [I], not an approved decision | The Layer B payload carries `steps_day` totals, which are health data. Sensor baselines and Health Connect state are device-local and excluded (P1 DL-06, DL-13) | No conflict. Raises OD-09: the owner should confirm that daily step totals may travel in Android Auto Backup | AUD-E2, AUD-E3, AUD-F6: privacy timing and Layer B proof, BKX-05 to BKX-09 |
| **V11-D5** | **[O]** settled (O7, E12). Part 2 does not reopen it | Day status depends on ticks, rest and closed flags only. No step value is an input to `DayStatusResolver` | No conflict by construction. `T-STP-U20` asserts that no step value reaches the day-status resolver | none |
| **V11-D6** | **[OPEN]**. V11 rule: "no background-attribution architecture is chosen before S2 evidence" | The owner's 4 Dec requirement **[OR]** names Health Connect as the preferred source. That fixes the primary direction. It does **not** choose the fallback for Android 13 and lower, nor for devices where Health Connect is unavailable or denied | D6 is split: **D6-primary** (Health Connect preferred) is directed by [OR]. **D6-fallback** stays [OPEN] and evidence-gated (OD-03). **Premise correction:** V11 option C ("snapshots") assumed the step counter keeps counting while no app listens. Current Android documentation says the sensor "should only count steps while the sensor listener is registered" [D, section 12.2.3]. Option C is therefore unverified and is not pre-selected | AUD-D1 (Health Connect credits by time range; a sensor baseline is boot-relative), AUD-D6 (frozen Legacy step service): STP-22 to STP-26, ATX-13 to ATX-16 |

---

## Open owner decisions raised or touched by Part 2

Part 2 gives a recommendation for each. **None is resolved here.** Each carries into section 19 (Part 3).

| ID | Decision | Part 2 recommendation [I] | Needed by |
|---|---|---|---|
| OD-01 | Production application ID (G-ID, D1) | Decide before P4.8. Choose a stable reverse-DNS ID the owner controls; never the Legacy IDs; avoid `nativeprototype` | before P4.8 |
| OD-02 | Signing-key custody (G-KEY, D1/D19) | Offline-generated key, two encrypted offline copies, CI signing only in an approval-gated environment (section 10.3) | before P4.8 |
| OD-03 | Step fallback source for Android 13 and lower, and for Health Connect unavailable or denied (D6-fallback). Includes whether the Recording API on mobile, which depends on Google Play services, is acceptable | Decide after spike S2 on the owner phone. Implement Health Connect first; do not build a fallback until S2 or S2r evidence exists | after S2 |
| OD-04 | How steps are labelled when Health Connect totals include other apps and devices ("phone and connected apps") and how they are presented if hardware limits apply (D6, V11 F8) | Label the source on Today and in history detail | P7.7 |
| OD-05 | Whether to request Health Connect background read, so the goal-reached alert can fire while the app is closed | Do not request at first (least privilege). Foreground refresh only. Revisit after P7 | P7.3 |
| OD-06 | **AT-day step policy** (12.2.11, 12.3.2; AUD-D1, AUD-D3). How the Authority Transfer day is counted. Options: (a) same-day transfer, the AT day is a full day read from the Native source, Legacy's value for that date ignored; (b) same-day transfer, the AT day is `partial`, counted only from arming; (c) cross-midnight transfer with a composite day (Legacy part plus Native part), which contradicts STP-05 [OR] and is **not** designed here | (a) when `armed_at_utc` precedes the cutoff, otherwise (b); the wizard computes and shows which applies. Never (c) unless the owner changes STP-05 | before SG-AT |
| OD-07 | Whether the new apply workflow supports `DELETE.txt` (D18 detail), within protected paths | Yes, bytes-only, with the protected-path list in 11.4 | P0.4 |
| OD-08 | Use of a GitHub Environment with required reviewers for signing | Yes, once T-CI-ENV-01 passes on this repository | P0.9 |
| OD-09 | Daily step totals inside the Layer B payload (D3, D26 detail) | Allow, with the privacy note in 12.2.9 | before SG-AT |
| OD-10 | Support level for Android 12 and 13 (minSdk 31, D8) | "Supported, device-unverified" unless an Android 13 or lower device is available | P12 |
| OD-11 | Length of the observation period before cutover acceptance and retirement (D25 requires one but gives no length) | At least 14 consecutive days of Native-only use. A period, not a quota of workouts (QA-01) | SG-CUT |
| OD-12 | **Scheduled-export privacy policy** (AUD-E2; BKX-05): D-ENC (plaintext or encrypted exports), G-PRIV route inclusion per channel, and acceptance of a cloud-synced destination folder. Scheduled export stays **off** until it is recorded; plaintext is not described as safe | Recommend an encrypted option if any export may land in a synced folder; routes excluded from scheduled exports by default | before the first scheduled export (P9.12) and before SG-AT-05 |

---

## Owner-requested step requirements [OR] and where they are met

| # | Requirement received 4 Dec 2026 | Section |
|---|---|---|
| R1 | Health Connect as preferred source of daily step totals; use `aggregate()`, not hand-summed records; on-device tracking on compatible Android 14+ devices; investigate the Android 13 and lower fallback including the Android Recording API; no deprecated Google Fit APIs; inspect the existing implementation first; one source of truth, never add overlapping sensor and Health Connect totals; offline-first with graceful denial, revocation, unavailable Health Connect and missing data | 12.2 |
| R2 | Step accuracy tests: normal walking, phone movement without walking, screen-off, background, restart, permission changes, duplicate sources, daily reset and time zone; no promise of perfect accuracy; known sensor limitations documented | 12.2.13 and 13.3 |
| R3 | Migration and AT: how existing step history and baselines are preserved; no conflict with D24 | 12.2.11 |
| R4 | Dependencies, permissions, privacy, phases, acceptance criteria, failure handling; device-dependent items marked unverified | 12.2.5 to 12.2.14, 15 (P7), 16 |

---

## 10. Identity and signing

**Objective.** Fix the application identity and signing identity so that the first build that holds real data can be updated in place for the life of the product. **Why.** Android ties installed data to the application ID and the signing certificate. Changing either later means uninstall and data loss, or a new data silo. D1 and D19 were reframed by the owner (V12P section 2). **Unblocks.** Production-ID rehearsals (SG-BETA), the Authority Transfer identity check (P1 ATC-01), Health Connect and sensor arming (section 12), the release pipeline (11.5). **Needed by.** The package name (G-ID, OD-01) and key custody (G-KEY, OD-02) before P4.8; neither is resolved here.

### 10.1 Requirements

| ID | Requirement | Status |
|---|---|---|
| IDN-01 | The first build that holds real data uses the final production application ID and a stable production signing key. No `.beta` ID for the authoritative data build | [O] |
| IDN-02 | Debug and spike builds may use separate IDs and disposable data | [O] |
| IDN-03 | The package name and offline key custody are owner gates before the first real-data build (G-ID, G-KEY) | [O] |
| IDN-04 | Native never uses a Legacy application ID, and never touches Legacy data, before retirement is approved. The Legacy ID is settled at source level: Legacy `LEG/.github/workflows/build.yml` defaults `APP_ID` to `com.arya.fit3` and patches it over the Capacitor `appId` `com.arya.fit` (also `AERUNO_HANDOFF/DATA_AND_MIGRATION.md` section 4) [V]; `com.arya.fit` is the code namespace. Because that workflow accepts an `app_id` input, the ID installed on the owner phone is confirmed once with `adb shell pm list packages` (non-blocking evidence, [U] until logged). The ID is needed only for the optional stopped-state check (ATX-18) | [O], A5 [V at source], phone confirmation [U] |
| IDN-05 | Build types: `debug` gives `<PROD>.debug`, `spike` gives `<PROD>.spike`, `release` gives `<PROD>`. Until OD-01 is decided, `debug` keeps `com.aeruno.nativeprototype` [V `app/build.gradle.kts`, `build.yml`] so nothing churns before the decision | [I] |
| IDN-06 | The code package (`namespace`) and the `applicationId` are independent, so choosing the production ID does not require moving source files. The Gradle behaviour is confirmed by the first build with the new ID | [I], [U] until P0.4 |
| IDN-07 | No key, keystore, passphrase or token is committed, logged or exposed to a job that runs untrusted code (CI-02, 11.5). The existing key-file guard stays | [I] |
| IDN-08 | The expected production certificate SHA-256 is public data. It is recorded in `docs/IDENTITY.md` (proposed) and in a build constant `PRODUCTION_CERT_SHA256` | [I] |
| IDN-09 | `AT_ALLOWED` is true only in `release` builds. ATC-01 compares the installed signing certificate with `PRODUCTION_CERT_SHA256` through `PackageManager` signing info | [I], P1 ATR-03 |
| IDN-10 | A production-ID build signed with any other key must never be installed on the owner's phone. If one is, the data is disposable (PRE_AT) and the app is uninstalled before AT | [I] |
| IDN-11 | Health Connect permissions, Recording API subscriptions and sensor baselines belong to one application ID. Rehearsal on a `.debug` build does not arm the production build (STP-18) | [I], section 12 |
| IDN-12 | No production-ID build holds or rehearses anything until G-ID and G-KEY are recorded and P4.8 has produced a Zone-4-signed release APK. Every gate item that needs production-signed evidence (SG-BETA-05, P10a.5, P10a.9, P10a.11, the Layer B tests) runs only on a Zone-4-signed build. The `T-BAK-B8` second-key build uses a throwaway test key through the Zone 4 dry run (T-CI-07) and is installed only on a store that holds no AUTHORITATIVE data (BKX-09) | [I] |
| IDN-13 | The accepted production certificate is a **list**, not one constant: `PRODUCTION_CERT_SHA256` plus, if a rotation is ever made, the digests of the APK signing-certificate lineage (`SigningInfo.getSigningCertificateHistory()` [D; availability confirmed at P4.8]). The Authority and restore checks compare against the list (ATX-17) | [I] |

### 10.2 Application ID by build type [I]

| Build | Application ID | Key | Data | Used for |
|---|---|---|---|---|
| prototype today | `com.aeruno.nativeprototype` [V] | fresh debug key every CI build [V `build.yml`] | none kept | current N02–N04 tests |
| `debug` | `<PROD>.debug` after OD-01 | debug key | disposable | feature work, CI |
| `spike` | `<PROD>.spike` | debug key | disposable | spikes S1–S3, S2h, S2r (section 14) |
| `release` | `<PROD>` | production key | PRE_AT test data and REHEARSAL-mode transfers (ATX-03), then real after AT | SG-BETA onwards |

### 10.3 Key custody options (OD-02) [OPEN]

| Option | How | Strength | Weakness | Part 2 view |
|---|---|---|---|---|
| A | Key generated offline, two encrypted offline copies, base64 held as a secret in a GitHub Environment with required reviewers; signing job separate from the build job (11.5) | Key never in untrusted CI; approval before every signature | Depends on Environments for this repository (T-CI-ENV-01); needs a computer once to generate the key | **Recommended** [I] |
| B | Sign locally on the owner's computer | Key never leaves the owner | Needs a computer for every release; the owner's computer availability is [U] (V11 asked) | Acceptable fallback |
| C | Generate the key inside CI | No computer needed | The key exists only in CI | Not recommended |
| D | Reuse the Legacy key | In-place update from Legacy | V11 records the Legacy key as a fixed debug keystore [V V11 H3]; the Legacy ID is also never reused [O]. No key file was found in the uploaded snapshot [S: scan, P1 front matter] | Rejected |

Whatever option is chosen: at least two independent encrypted offline copies, the passphrase kept apart from the keystore, and a written recovery note. Losing the key means a new ID and a restore from a Layer A export (P1 section 9). APK signature rotation with a lineage may soften that; it is [U] and is not relied on.

### 10.4 Choosing the production ID (OD-01) [OPEN]

Criteria, not a choice: stable reverse-DNS name the owner controls; short; never `com.arya.fit3` or `com.arya.fit`; not containing `prototype` or `beta`; no later rename. The decision is needed before P4.8 and before any real import.

### 10.5 Tests, device checks, acceptance

| ID | Test (proposed, none run) | Pass condition |
|---|---|---|
| T-IDN-01 | `aapt2 dump badging` per build type in CI | package equals the table in 10.2 for each type |
| T-IDN-02 | `apksigner verify --print-certs` on the release APK | certificate SHA-256 equals `PRODUCTION_CERT_SHA256` |
| T-IDN-03 | Unit: identity guard | false for `debug` and `spike`; true only for a `release` build with the matching certificate |
| T-IDN-04 | Device: install the release APK over a debug-signed build with the same ID | install is refused (documents the uninstall requirement) |
| T-IDN-05 | Device: the in-app certificate check on the production build | digest equals the constant |
| T-IDN-06 | Unit: certificate allow-list evaluation: single digest, rotated lineage, unknown digest | accepted only for listed digests |

**Owner device check (SG-BETA).** Install the release APK; open Me, Data, Authority; confirm "identity: production" and the certificate digest. **Acceptance (measurable).** T-IDN-01 to T-IDN-06 pass; OD-01 and OD-02 recorded in the decision log before P4.8; two verified offline key copies exist (owner attestation). **Evidence.** CI run URLs, the digest, the owner's record. **Risks.** Key loss; ID chosen too early or too late; GitHub Environment unavailable (then option B). **Rollback.** Before real data exists the ID can change freely; after AT it cannot without a new data silo (P1 section 9 restore path).

---

## 11. Security, CI and the update ZIP

**Objective.** Keep the proven update-ZIP workflow while making sure that no untrusted content can run with write access or signing secrets. **Why.** The update ZIP is produced by an assistant session and uploaded by the owner. Its contents, including Gradle scripts, are code that nobody has reviewed. The owner's principles (D17/D18 as reframed in V12P section 2) are: separate the read-only preflight from the privileged apply, run no untrusted code with write or signing privileges, keep `.github/workflows/` outside normal ZIP restores. **Unblocks.** Safe use of ZIP updates through the whole roadmap, and the release signing path. **Needed by.** The split pipeline in P0.4; the Environment check in P0.9; the signing path before P4.8.

### 11.1 Requirements

| ID | Requirement | Status |
|---|---|---|
| CI-01 | A read-only preflight is separate from the privileged apply stage | [O] |
| CI-02 | No script or build file from an uploaded ZIP runs in a job that has write access or signing secrets | [O] |
| CI-03 | Changes to `.github/workflows/` stay outside normal ZIP restores by default | [O] |
| CI-04 | The update-ZIP workflow is preserved where it remains safe | [O] D15 |
| CI-05 | Four trust zones (11.2) | [I] |
| CI-06 | The apply job copies bytes only: exactly the files listed in the preflight manifest, each checked against its SHA-256. It executes nothing from the ZIP | [I] |
| CI-07 | The scripts that guard the pipeline (`.github/**`, `tools/update/**`) are not changeable through a ZIP, so the guard cannot be removed by the thing it guards | [I] |
| CI-08 | ZIP caps: at most 2,000 files and 50 MB expanded; no symlinks, absolute paths, `..`, backslashes, NUL, case-folding collisions or device files | [I] |
| CI-09 | Release signing is two jobs. The build job has no secrets and produces an unsigned APK. The signing job references the approval-gated environment, never checks out repository code, never runs Gradle, and signs the artifact with pinned build-tools | [I] |
| CI-10 | Every workflow sets `permissions: {}` at the top and grants per job; third-party actions are pinned by commit SHA; `persist-credentials: false` on checkouts; no `pull_request_target`; no self-hosted runners | [I] |
| CI-11 | A `deprecated-fit-guard` job fails the build if a deprecated Google Fit API appears (12.2.4) | [OR] direction, [I] mechanism |
| CI-12 | Dependency versions are pinned in `gradle/libs.versions.toml` and reviewed by hand. The exact stable version of the Health Connect client library is chosen at P0 (1.1.0 is stable [D]; newer stable [U]) | [I] |
| CI-13 | The key-file guard stays. Secret scanning and push protection are used if the repository offers them (availability [U]). `AGENTS.md` is corrected in P0.6 (V12P conflict 8) | [I] |
| CI-14 | Native does not rely on the secret `ARYA_PAT`; whether it exists in this repository is [U] | [I] |
| CI-15 | `build.yml` gains per-build-type ID assertions and the jobs `unit`, `export-completeness`, `oracle-diff` (P1) and, optionally, `connected` | [I] |
| CI-16 | A failed preflight leaves `update.zip` in place with a report. A failed apply leaves the repository unchanged. A concurrency group prevents two applies at once | [I] |
| CI-17 | Triggers and branches: Zones 1 and 2 run only for pushes **to `main`** that touch `update.zip`; Zone 2 re-checks `github.ref == refs/heads/main`; the trusted scripts enforce the protected-path list (11.4) in both zones. **Verified gap today [V, pinned snapshot]:** `apply-update.yml` triggers on `push` with `paths: ['update.zip']` and **no `branches` filter**, and its extractor refuses only `..`, absolute and backslash paths, `.git`, `.github` and key-like names: it has **no protected-path list**, so until P0.4 lands a ZIP could overwrite `AERUNO_HANDOFF/legacy-reference/**` [I, from reading the script]. `delete-files.yml` does protect `AERUNO_HANDOFF/legacy-reference` against deletion [V] | [I] |
| CI-18 | `oracle-diff` pins one exact Node version, chosen and recorded at P0.11. Legacy CI uses Node 20 and runs `tests/store.test.js` only [V]; the earlier claim that all 16 Legacy test files pass is the Part 1 author's own run [D] and is repeated in CI | [I] |
| CI-19 | Build-affecting changes are labelled: a ZIP that changes `*.gradle.kts`, `gradle/**`, `settings.gradle.kts`, the manifest or a dependency version is labelled BUILD-AFFECTING in the preflight report. Gradle dependency verification metadata (`gradle/verification-metadata.xml`) is committed so a ZIP cannot silently add or swap a dependency. Zone 3 runs ZIP-derived Gradle with no secrets, but **Zone 4 signs its output**, so Zone 4's approval page prints the commit SHA, the BUILD-AFFECTING paths changed since the last signed release, and the SHA-256 of the unsigned APK. The owner cannot review code, so the approval page is the control | [I] |

### 11.2 Trust zones and flow [I]

```
Zone 0  update.zip  (untrusted: written by an assistant, uploaded by the owner)
   |  push touching update.zip
   v
Zone 1  PREFLIGHT   contents: read, no secrets, no write token
   |  - unpack to a temp folder, validate paths, caps, deny-list, protected paths
   |  - overlay on a checkout and run unit tests and lint (untrusted code runs HERE only)
   |  - emit manifest (path + SHA-256 of every file) and the zip as an artifact
   v  (needs: preflight success)
Zone 2  APPLY       contents: write, actions: write, no secrets
   |  - uses the TRUSTED script from the pushed commit (zip not yet applied)
   |  - copies manifest files only after re-checking SHA-256; executes nothing
   |  - commits [skip ci], removes update.zip, dispatches build.yml
   v
Zone 3  BUILD       contents: read, no secrets; assembleDebug / release-unsigned, tests
   v  (release only, owner approval)
Zone 4  SIGN        environment: production-signing (required reviewer); secrets present
                    no repo code, no Gradle; apksigner + digest check on the Zone 3 artifact
```

**Current pipeline [V, re-read 3 Dec 2026, P1 front matter and V12P section 3].** One job holds `contents: write` and `actions: write`, extracts bytes with Python and runs no Gradle (so the present apply job is already bytes-only). There is no preflight, no tests before commit, no deletion support, no ID assertion beyond `com.aeruno.nativeprototype`. `delete-files.yml` is a separate manual workflow with protected paths. `.github/` files in a ZIP are skipped with a warning. Also verified in the pinned snapshot: `apply-update.yml` has no `branches` filter and no protected-path list; `delete-files.yml` has a protected list that includes `AERUNO_HANDOFF/legacy-reference` (CI-17).

### 11.3 What changes from v1.1 [I]

| v1.1 | v1.2 | Why |
|---|---|---|
| D17: run tests inside the privileged apply job | Tests run in the read-only preflight (Zone 1) | Untrusted code never meets the write token |
| D18: `.github/` files by ZIP using a PAT | `.github/workflows/` by manual paste in the GitHub editor; no PAT in Native | The built-in token cannot change workflow files [V both workflows]; a PAT in a ZIP-driven job is a privileged path for untrusted content |
| Signing: "stable beta key as a secret" | Zone 4, approval-gated, no repo code | A build script in the repository could otherwise read the key |

### 11.4 Update ZIP rules [I]

- **Layout.** Repo-relative paths, no enclosing folder (unchanged, V11 B11).
- **Protected paths** (a ZIP may not add, change or delete them): `.github/**`, `tools/update/**`, `AERUNO_HANDOFF/legacy-reference/**` (the golden-test oracle, D25), any key-like file (existing deny-list: `.jks .keystore .p12 .pfx .pem keystore.properties local.properties google-services.json .env`). `docs/log/**` may receive new files but existing entries are never changed or deleted.
- **Deletion (OD-07 [OPEN]).** If approved, `DELETE.txt` (one repo path per line) is validated in Zone 1 and executed in Zone 2 with the same protected-path list. Needed, for example, to move N02–N04 out of `app/src/main` (P2a.7). A deletion that touches `app/`, `domain/` or `gradle/` requires the preflight report to show a green build of the result.
- **Workflow changes.** The owner pastes a changed workflow by hand. An optional later workflow that applies `.github/` changes under Environment approval is not part of v1.2.
- **ZIP generator.** None exists in either repository and the owner's generator was not supplied [V search, V11 B11], so ZIP creation rules are enforced by Zone 1, not assumed.

### 11.5 Release signing path [I]

1. **Zone 3** builds the unsigned, zip-aligned APK from the approved commit and uploads it as an artifact. No secrets.
2. **Zone 4** (`release.yml`, proposed) runs only on manual dispatch from `main`. It references the environment `production-signing`; a reviewer approves; only then are the secrets available. It downloads the artifact, signs it with `apksigner` from pinned build-tools, verifies the certificate SHA-256 against `PRODUCTION_CERT_SHA256`, verifies the repository is public (11.6), and uploads the signed APK.
3. The job never runs `./gradlew` and never executes anything from the checkout.

### 11.6 GitHub Environments: what is verified and what is not

**Documented [D, fetched 4 Dec 2026].** Environments, environment secrets and deployment protection rules are available in public repositories on all current GitHub plans; on Free, Pro and Team plans required reviewers exist only for public repositories; up to six reviewers; a job cannot read environment secrets until a required reviewer approves it; a "prevent self-review" option exists; converting a repository from public to private makes protection rules and environment secrets ignored; self-hosted runners are not isolated (`https://docs.github.com/en/actions/how-tos/deploy/configure-and-manage-deployments/manage-environments`, `https://docs.github.com/actions/reference/deployments-and-environments`). This confirms the claim in V12P section 3 at the level of GitHub's documentation.

**Not verified for this repository [U].** Whether this repository is public today (V12P says `build.yml` and the apply message state it is, [V]), which plan the owner's account is on, and whether the Environment actually pauses a job. **Do not assume.** Tests:

| ID | Test (proposed, none run) | Pass condition |
|---|---|---|
| T-CI-ENV-01 | Create environment `production-signing` with the owner as required reviewer; dispatch a no-op workflow that references it | the job waits for approval and does not start before it |
| T-CI-ENV-02 | A second workflow that does not reference the environment tries to read a test secret stored in it | the secret is empty |
| T-CI-ENV-03 | Query the repository's visibility in the signing job (`gh api repos/<owner>/<repo>`) and fail when it is private | job fails on a private repository |

Notes. With a single owner, leave "prevent self-review" **off**, or the owner could never approve their own run [I]. If the repository ever becomes private on a plan without Environments, protection and secrets are ignored [D], so the signing job refuses to run (T-CI-ENV-03). If T-CI-ENV-01 fails, key custody falls back to option B (10.3).

### 11.7 Tests, device checks, acceptance

| ID | Test (proposed, none run) | Pass condition |
|---|---|---|
| T-CI-01 | Preflight against crafted ZIPs: `..`, absolute path, backslash, symlink, oversized, 2,001 files, protected path, key-like name, `.github/` entry | each rejected with a reason; none applied |
| T-CI-02 | Preflight with a ZIP whose test fails | apply does not run; `update.zip` stays; report shown |
| T-CI-03 | Apply with a manifest hash that does not match the file | apply aborts; repository unchanged |
| T-CI-04 | Apply never executes ZIP content: a ZIP containing a script and a changed `build.gradle.kts` | the script does not run in Zone 2; the Gradle change is exercised only in Zone 1 and Zone 3 |
| T-CI-05 | Concurrent pushes of `update.zip` | one apply at a time |
| T-CI-06 | `deprecated-fit-guard` on a file that references a banned API | job fails |
| T-CI-07 | Zone 4 dry run with a test key | signs the artifact; refuses an artifact built by a different commit |
| T-CI-08 | Permission audit script over the final workflow files (`tools/ci/job_permissions_check.py`) | fails if any job that runs ZIP-derived code has `contents: write`, `actions: write` or a secret |
| T-CI-09 | Push `update.zip` on a non-`main` branch; dispatch Zone 2 from a non-`main` ref | no apply; nothing committed to `main` |
| T-CI-10 | ZIP that adds, changes or deletes a file under `AERUNO_HANDOFF/legacy-reference/**`, `tools/update/**` or `.github/**`, with and without `DELETE.txt` | rejected by preflight and again by apply; repository unchanged |
| T-CI-11 | ZIP that changes `gradle/libs.versions.toml` or adds a dependency; a dependency whose checksum is not in the verification metadata | labelled BUILD-AFFECTING; the dependency-verification failure fails the build; Zone 4 page shows the labelled paths |

**Acceptance (measurable).** T-CI-01 to T-CI-11 and T-CI-ENV-01 to T-CI-ENV-03 recorded. No job that runs ZIP-derived code has `contents: write`, `actions: write` or any secret (checked by reading the final workflow files, `T-CI-08`). **Evidence.** Run URLs; the final workflow files; the owner's record of OD-07 and OD-08. **Risks.** Longer apply time (preflight builds); the guard scripts themselves need review because they are protected from ZIP change; an Environment-less fallback (option B) slows releases. **Rollback.** The old single-job `apply-update.yml` is kept in `docs/log/` as a restorable paste for the owner.

---

## 12. GPS and steps

**Objective.** Define how runs are recorded and recovered (12.1) and how daily steps are measured and stored (12.2), inside the approved architecture: Room is the source of truth (D23), one global Authority Transfer (D24), Native is offline-first. **Why.** Both features run in the background, depend on the device, and are where data is most easily lost or counted twice. **Unblocks.** P6 and P7, the AT step arming (12.2.11), widgets later. **Needed by.** S3 and S2 results before P6 and P7 close; the step design before the first production-ID rehearsal.

### 12.1 GPS tracking and recovery

V11 F7 (the event-sourced run model, checkpoints, heartbeat watchdog) and F7a (interruption classes 1–10) are carried forward **unchanged** as engineering proposals [I]. V12P conflict 11 is resolved here: the v1.1 tolerance T2 mixed a time bound with a speed assumption, so it is replaced by four independent measures.

| ID | Requirement | Status |
|---|---|---|
| GPS-01 | A run uses a foreground service of type `location`, started only from visible UI, with durable spooling per GPS-09 (checkpoint and fsync intervals are candidates, set after S3 measures write cost) | [I] (V11 F6, F7) |
| GPS-02 | The run is event-sourced (Start, Pause, Resume, AutoPause, AutoResume, Interrupt, ResumeAfterGap, SignalLoss, Finish, Discard). Duration is the sum of observed segments. A gap is shown as a gap | [I] (V11 F7) |
| GPS-03 | No distance across an interruption (classes 1–8 and 10). Signal loss while running (class 9) follows Legacy: after a gap over 25 s a straight-line bridge only if displacement is at least 3 m and implied speed at most 4.5 m/s; gaps are counted in the Legacy code [V `LEG/native/java/RunTrack.java`: `GAP_S = 25`, `GAP_MAX = 4.5`, displacement at least 3 m] and Native flags every bridge (V11 D21). A stricter rule is the owner's choice (D21) | [I]; D21 [OPEN] |
| GPS-04 | Route points live in `aeruno_routes.db`; their backup and export privacy follows P1 section 9.3 (G-PRIV) | [O] D23/D26, [I] detail |
| GPS-05 | Fine location and notifications are requested in context. Background location is not requested. Whether a restarted service can read location without it is [U] (S3) | [I] |
| GPS-06 | The recovery sheet offers Resume (new segment after an explicit gap, never silent), Save (finish at the last trusted time) and Discard (confirmed; hidden and kept 30 days, D20) | [I]; D20 [OPEN] |
| GPS-07 | The run records route points only from the platform location provider behind a `LocationSource` interface, with a fake GPX source for tests | [I] (V11 F14) |
| GPS-08 | Run recording is independent of the daily step source. A run in progress does not change `steps_day`, and step totals do not feed run distance | [I] |
| GPS-09 | Durable spool. Every accepted fix and every run event is appended to a per-run, append-only spool file under `noBackupFilesDir/run_spool/<run_id>.spool` (length-prefixed records, CRC-32, strictly increasing `seq`) and `fsync`ed at most every `spool_sync_s` (candidate 2 s; S3 sets it). The spool is the durability layer; `run_point` in `aeruno_routes.db` and the run events in `aeruno.db` are the query layer | [I] |
| GPS-10 | Drain. A drainer commits spool records into the store in batches (candidate: every 5 s or 50 records), idempotently by the key `(run_id, seq)`. A spool is deleted only after the run is finished and the stored point count and checksum equal the spool's | [I] |
| GPS-11 | Backup barrier (aligned with integrated P1 section 9.2: the memory-only buffer is replaced by the durable spool). The barrier pauses the **drainer**, never the spool. Fixes arriving during a barrier go to the spool, so no fix is held only in memory. Snapshots, exports and payloads contain drained rows only and record `runs_with_pending_spool` in the manifest. The spool is device-local and excluded from every backup layer | [I] |
| GPS-12 | Recovery on launch. For every spool without a `closed` trailer: validate records (CRC, `seq` continuity), discard a torn tail record (counted), replay idempotently into the store, then show the recovery sheet (GPS-06). If DL-10 `device.run.active_session` and the spool disagree, the spool wins | [I] |
| GPS-13 | Active-run block (ATC-14, ATX-05). While `device.run.active_session` exists or any spool lacks its `closed` trailer the app refuses: the Authority Transfer stage and commit, any restore apply (from the staging step onward), REVERT AUTHORITY, Reset test data, a rehearsal commit and the Layer B first-launch restore, with the message "Finish or discard the run first". Snapshots and exports stay allowed | [I] |
| GPS-14 | Accepted-loss statement. On abrupt termination at most T1 seconds of fixes can be lost. Nothing is claimed for the time the app is not running. If S3 shows that the fsync cost is unacceptable, T1 is raised only with the S3 result logged and stated in the gate report | [I] |
| GPS-15 | Imported Legacy routes carry `route_fidelity = legacy_decimated`. Legacy `saveRoute` (`LEG/web/js/core/run-extras.js:31`) keeps about every n-th point so that a stored route has about 501 points at most, and discards runs with fewer than 5 points [V]. The loss happened at record time, is irreversible, applies to every Legacy run and is never described otherwise. Native-recorded runs are `native_full` | [I] |
| GPS-16 | A route and a run summary are paired by evidence (time and duration), never by array position (LGX-05) | [I] |

**Four independent measures (candidates [I]; thresholds are proposals until S3 supplies data).**

| ID | Measures | Definition | Candidate threshold | Applies to |
|---|---|---|---|---|
| T1 | Loss window | Seconds of observed fixes lost on an abrupt termination | at most 10 s | classes 1–6, 8 |
| T2 | Distance exactness | Distance after a kill and recovery equals the distance computed over the persisted points of the same replay; no distance is invented or duplicated; the bridge distance across an unobserved gap is exactly 0 m. Independent of speed | difference at most 1 m | classes 1–8, 10 |
| T3 | Time accounting | Observed duration equals the sum of observed segments; the gap length is reported and never counted; segments order correctly across a reboot by wall time and boot count | error at most 1 s against replay timestamps | classes 1–8 |
| T4 | Persistence integrity | No duplicate, missing or out-of-order point after recovery; point count and checksum equal the persisted set; splits, best efforts and GPX derive only from persisted points | zero violations | all classes |

None of them applies to what happens while the app is not running, nor to the unobserved gap. No tolerance is claimed there.

**Tests (proposed, none run).** `T-GPS-01` filter, splits, best efforts and GPX equal the Legacy outputs on `LEG/tests/gps_sim.js` tracks (tolerance 1e-6, V11 P6). `T-GPS-02` T1: 20 random kills during a replayed GPX run. `T-GPS-03` T2. `T-GPS-04` T3 including a controlled reboot. `T-GPS-05` T4. `T-GPS-06` one recovery test per interruption class. `T-GPS-07` kill the process during a backup barrier and again during an export: no spooled fix is lost beyond T1. `T-GPS-08` torn tail record and CRC failure: the tail is discarded and counted, earlier records replay. `T-GPS-09` replay is idempotent: kill during a drain, restart twice, identical stored point set. `T-GPS-10` active-run block: stage, restore apply, REVERT AUTHORITY, Reset test data and Layer B restore are all refused while a run is active (GPS-13). `T-GPS-11` spool and DL-10 disagree: the spool wins. **Device protocol:** V11 I2 (spike S3) is retained: kills, force-stop, swipe from recents, reboot, permission revoked, location toggled, battery saver, airplane mode, signal-loss injection (30 s and 120 s), storage-failure injection; tracks of 400 m, 5 km, urban canyon, 5 min stationary. **Acceptance (measurable).** The F7a table filled with observed behaviour; T1 to T4 met for the classes they apply to; a 30 min screen-off run without gaps on the owner phone; the recovery sheet works for every class. **Owner gate.** D20 and D21 stay [OPEN].

### 12.2 Step tracking

#### 12.2.1 What is owner-requested, what is proposed, what is open

| Element | Status |
|---|---|
| Health Connect is the preferred source of daily step totals | [OR] |
| Read totals with `aggregate()`, not manually summed records | [OR] |
| Support on-device step tracking on compatible Android 14+ devices | [OR] |
| Investigate the fallback for Android 13 and lower, including the Android Recording API | [OR] (investigation done in 12.2.3, 12.2.4 and 12.2.8) |
| Do not introduce deprecated Google Fit APIs | [OR] |
| Inspect the existing step implementation before proposing its replacement | [OR] (done in 12.2.2) |
| One source of truth; never add overlapping sensor and Health Connect totals | [OR] |
| Offline-first; graceful handling of denial, revocation, unavailable Health Connect, missing data | [OR] |
| Which fallback to build for Android 13 and lower, or when Health Connect is unavailable or denied | **[OPEN]** OD-03 (D6-fallback) |
| Every concrete rule below: one source per day, replace-not-add, finalisation window, no persisted origins, no writes to Health Connect, permission choices, data model, tests, thresholds | [I] |

#### 12.2.2 Inspection of the existing implementation [V]

**Native repository.** No step-tracking code. The only "steps" in the 10 Kotlin files are sample text (`8,420` and "STEPS") in the two test screens `ui/topblur/TopBlurTestScreen.kt` and `ui/specimen/TypeSpecimenScreen.kt` [V grep, 5 Dec 2026]. The manifest declares no permissions, services or receivers [V].

**Legacy** (`LEG/native/java/StepsPlugin.java`, 345 lines, read in full for the accounting and service parts) [V].

| # | What it does | Finding | Verdict for Native |
|---|---|---|---|
| 1 | Listens to `TYPE_STEP_COUNTER` in a health-type foreground service (`ServiceInfo.FOREGROUND_SERVICE_TYPE_HEALTH` on API 34 and up), `START_STICKY`, restarted by a boot and package-replaced receiver | Always-on service with a persistent low-importance notification; battery-optimisation prompt (`keepAlive`) | A service is needed only if fallback A is chosen (12.2.8). Not for the Health Connect primary |
| 2 | Registers with `SENSOR_DELAY_NORMAL` and a 30 s maximum report latency; flushes on screen-on | Readings can be up to 30 s late | Latency is measured in T-STP-D14 |
| 3 | `credit(raw)`: delta = raw − lastRaw; "raw < lastRaw means reboot, so delta = raw"; cap 30,000; first reading adds 0 | **Flaw by logic:** a reboot is missed when the new raw value is at or above the old `lastRaw`. Example: last 5,000, reboot, walk 6,000 steps, raw 6,000 credits 1,000. No boot count or `elapsedRealtime` is used | Replace with boot-count and elapsed-time detection. Regression test `T-STP-U03` |
| 4 | Day key from `SimpleDateFormat` in the device default zone at credit time | Steps are filed under the date on which the callback arrives, not when they were walked | Attribution rules in 12.2.7 (STP-11) |
| 5 | Totals in SharedPreferences `arya_steps`, key `d_yyyy-MM-dd`, plus `lastRaw`; pruned after about 400 days; widgets read the same file | One mutable store with no provenance | Replaced by `steps_day` in Room (P1 section 6) |
| 6 | Backup v2 carries only `prefs.ds` day totals. Legacy prunes to about 400 days (`stepsPrune`, `LEG/web/js/features/steps-progress.js:7`, and the native `prune`); 500 is only Legacy's import slice `Object.keys(...).slice(0,500)`, which cannot bind on a store Legacy wrote [V]. `lastRaw` and the SharedPreferences file are not exported | The baseline is not portable (P1 AL03) | History imported; baseline not migrated (12.2.11) |
| 7 | Permissions: `ACTIVITY_RECOGNITION`, `POST_NOTIFICATIONS` | Matches the sensor fallback | Same, requested in context |
| 8 | No Health Connect or Google Fit code anywhere in the Legacy reference [S grep for `healthconnect`, `play-services-fitness`, `GoogleFit`, `gms.fitness`] | Legacy never writes steps to Health Connect | No Legacy-originated duplicate in Health Connect can exist |
| 9 | `RunService.java` also registers the step counter (line 230) | Run-time steps are a separate concern | Out of scope for the daily total (GPS-08) |
| 10 | The `Svc` health foreground service is `START_STICKY`, a `Boot` receiver relaunches it on boot and package replacement, and it stops itself when `hasPerm` is false (`StepsPlugin.java` lines 234 to 237 and 341) [V]. `RunService.java` is `START_NOT_STICKY` and runs only during a run [V]. Legacy also has reminder alarms and home-screen widgets (`NotifKit`, `WidgetKit`) | "Frozen" in the repository stops none of this on an installed phone | Operating-system shutdown procedure, ATX-13 to ATX-16 |

**Keep:** the idea of differencing a cumulative counter; the `ds` history; the goal-reached alert behaviour (P1 K08, K40). **Replace:** the always-on service as the primary path, credit-time attribution, value-comparison reboot detection, SharedPreferences storage.

#### 12.2.3 What the platform provides [D, fetched 4 and 5 Dec 2026]

- **Health Connect availability.** From Android 14 (API 34) it is part of the Android framework and cannot be uninstalled. On Android 13 and lower it is an app from Google Play (package `com.google.android.apps.healthdata`), and the client SDK needs a `<queries>` entry for it. It requires Android 9 or higher with Google Play services. `getSdkStatus` reports availability (`https://developer.android.com/health-and-fitness/health-connect/get-started`, `.../guides/health-connect/plan/availability`).
- **On-device steps.** With Android 14 and SDK extension version 20 or higher, Health Connect counts steps itself from `TYPE_STEP_COUNTER`. This is active only when at least one app on the device holds the `READ_STEPS` permission. Steps recorded before the June 2026 update are attributed to the package `android`; afterwards to a device-specific, app-scoped synthetic package name. An `aggregate` read that does not filter by origin includes on-device steps automatically (`https://developer.android.com/health-and-fitness/health-connect/features/steps`).
- **Aggregation.** `aggregate(AggregateRequest(metrics = setOf(StepsRecord.COUNT_TOTAL), timeRangeFilter = …))` returns a total that may be null when there is no data. `aggregateGroupByPeriod` and `aggregateGroupByDuration` return buckets; period buckets need `LocalDateTime` bounds, otherwise an `IllegalStateException` is thrown; bucket lists are sparse. For steps, the Aggregate API removes duplicates across apps by the user's app-priority list and keeps the data of the highest-priority app; only the user can change that list. Other data types are summed across apps (`https://developer.android.com/health-and-fitness/health-connect/aggregate-data.md.txt`).
- **Read limits.** By default an app can read data from up to 30 days before the first permission grant. `PERMISSION_READ_HEALTH_DATA_HISTORY` extends that. Deleting the app revokes permissions; a reinstall starts a new 30-day window. A background-read permission exists (`PERMISSION_READ_HEALTH_DATA_IN_BACKGROUND`, feature check `FEATURE_READ_HEALTH_DATA_IN_BACKGROUND`).
- **Library.** `androidx.health.connect:connect-client` 1.1.0 is stable (announced 3 Nov 2025; version 1.1.0 and later require `compileSdk` 36 and AGP 8.9.1 or higher). The repository baseline has `compileSdk` 36 and AGP 8.13.2 [V], so the requirement is met. Compatibility with Kotlin 2.3.0 is [U] (P0.2). A newer stable version than 1.1.0 is [U] until the releases page is read at P0.
- **Raw sensor.** `TYPE_STEP_COUNTER` reports steps since the last reboot. Android's own sensor guide states that "the step counter sensor should only count steps while the sensor listener is registered" and recommends a foreground service to keep it registered when the app is not in the foreground; some devices have no step counter; sensor events may be batched with a maximum report latency (`https://developer.android.com/health-and-fitness/guides/basic-fitness-app/read-step-count-data.md.txt`; batching: `https://source.android.com/docs/core/interaction/sensors/batching`). **Consequence:** the v1.1 option C ("snapshots, no service") assumed the counter keeps counting while no app listens. That assumption is not supported by this guide and stays [U] until S2-02 (8 hours idle) tests it on the target device.
- **Recording API on mobile.** See 12.2.4.

#### 12.2.4 Source families and the ban on deprecated Fit APIs [OR]

The words "Recording API" name two different things in Google's documentation:

| | Fit Recording API (`Fitness.getRecordingClient`, `RecordingClient`) | **Recording API on mobile** (`FitnessLocal.getLocalRecordingClient`, `LocalRecordingClient`, `LocalDataType.TYPE_STEP_COUNT_DELTA`) |
|---|---|---|
| Status | Part of the Google Fit APIs, **deprecated in 2026**; no new sign-ups since 1 May 2024 [D] | The stated replacement for the Fit Android API; launched with steps [D] |
| Rule here | **Forbidden** | A fallback **candidate only** (12.2.8), not enabled |
| Needs | Google account, scopes | `ACTIVITY_RECOGNITION`; Google Play services at a minimum version; accountless; data on device; only while subscribed; keeps up to 10 days [D] |

`https://developer.android.com/health-and-fitness/health-connect/migration/fit/faq.md.txt`, `https://developer.android.com/health-and-fitness/guides/health-connect/migrate/migration-guide.md.txt`, `https://developer.android.com/health-and-fitness/recording-api` (all [D], fetched 4 Dec 2026).

**Trap to guard.** The Recording API on mobile ships in the Maven artifact `com.google.android.gms:play-services-fitness` (21.2.0 in the guide [D]), the same artifact family that holds the deprecated Fit classes. So the rule is enforced in code, not by dependency name:

| ID | Requirement | Status |
|---|---|---|
| STP-01 | No Google Fit API is used: not `Fitness`, `HistoryClient`, `RecordingClient`, `SensorsClient`, `SessionsClient`, `ConfigClient`, `GoalsClient`, `BleClient`, the Fit REST API, or Google Sign-In for Fit scopes | [OR] |
| STP-02 | The CI job `deprecated-fit-guard` (CI-11) fails on any banned symbol, and fails on the `play-services-fitness` dependency unless the owner's approval of OD-03 is recorded in `docs/log/` | [I] |
| STP-03 | The only `play-services-fitness` classes ever allowed are `FitnessLocal`, `LocalRecordingClient` and the `Local*` data types, and only after OD-03 | [I] |

#### 12.2.5 Permissions, manifest and dependencies [I unless marked]

| Item | Needed when | Note |
|---|---|---|
| `android.permission.health.READ_STEPS` | Health Connect primary | Granted on the Health Connect permission screen; requested in context from Me and onboarding |
| `<queries><package android:name="com.google.android.apps.healthdata"/></queries>` | Android 13 and lower detection | [D] |
| Privacy-rationale activity for `androidx.health.ACTION_SHOW_PERMISSIONS_RATIONALE`, plus an `activity-alias` for `android.intent.action.VIEW_PERMISSION_USAGE` (category `android.intent.category.HEALTH_PERMISSIONS`, permission `android.permission.START_VIEW_PERMISSION_USAGE`) on Android 14 and up | Health Connect primary | The permission screen links to it [D] |
| `android.permission.health.READ_HEALTH_DATA_IN_BACKGROUND` | **Only if OD-05 is decided yes** | Foreground reads suffice otherwise. Feature-checked at runtime [D] |
| `android.permission.health.READ_HEALTH_DATA_HISTORY` | **Not requested** | The default 30-day window covers every day Native owns after the cutoff; earlier history comes from Legacy |
| `android.permission.ACTIVITY_RECOGNITION` | Sensor or Recording API fallback only | Runtime, requested in context |
| `android.permission.POST_NOTIFICATIONS` | Goal-reached alert (P1 K08) | Existing plan |
| `FOREGROUND_SERVICE`, `FOREGROUND_SERVICE_HEALTH`, `RECEIVE_BOOT_COMPLETED` | **Only if fallback A is chosen** | Requirements verified when that decision is made [U] |
| Library `androidx.health.connect:connect-client` (pinned 1.1.0 or a newer stable) | Always | Needs `compileSdk` 36 and AGP 8.9.1 or higher [D] |
| Library `com.google.android.gms:play-services-fitness` 21.2.0 | **Only if OD-03 accepts the Recording API on mobile** | Adds a Google Play services dependency [D] |

**No `WRITE_STEPS`.** AERUNO never writes steps to Health Connect (STP-09). **Distribution.** The Health Connect declaration in the Play Console applies to apps published on Google Play. AERUNO is installed from CI builds, so whether a sideloaded build can obtain the `READ_STEPS` grant is [U] and is the first device test (`T-STP-D01`).

#### 12.2.6 Architecture and source policy [I]

| Component | Lives in | Responsibility |
|---|---|---|
| `StepSource` port | `:domain` `steps/` | `availability()`, `read(day: LocalDate, zone: ZoneId, now: Instant): StepRead` where `StepRead` is `Total(n)`, `NoData`, or `Unavailable(reason)`. No Android types |
| `StepSourcePolicy` | `:domain` | Pure function from device state and preference to the source for one day (below) |
| `StepDayWriter` rules | `:domain` | Replace-only writes, finalisation, write-protection before the cutoff (STP-16, STP-17) |
| `HealthConnectStepSource` | `:app` `platform/steps/` | Adapter over `HealthConnectClient`: availability, permission state, `aggregate()` |
| Fallback adapters | `:app` `platform/steps/` | **Not built until OD-03** (12.2.8): `SensorStepSource`, optionally `RecordingApiStepSource` |
| `StepsCoordinator` | `:app` | Reads on foreground, at day change and on permission change; writes through the repository; exposes state to Today and Me |
| `steps_day` | Room (P1 section 6) | The record (12.2.9) |

**States (`StepSourceState`).** `HC_READY_ONDEVICE` (Android 14 or higher, SDK extension 20 or higher, `READ_STEPS` granted) · `HC_READY_EXTERNAL_ONLY` (Health Connect usable and granted, but no on-device counting, so it only shows what other apps write) · `HC_NEEDS_PERMISSION` · `HC_DENIED` · `HC_REVOKED` · `HC_UNAVAILABLE` · `HC_UPDATE_REQUIRED` · `FALLBACK_READY` · `FALLBACK_NEEDS_PERMISSION` · `FALLBACK_NOT_BUILT` · `NONE`.

**Policy for one day.** With `steps.source_preference` (NS-07 in integrated P1 section 5.7; values `auto` default, `health_connect`, `sensor`):

| Preference | Rule |
|---|---|
| `auto` | 1. `HC_READY_ONDEVICE` gives Health Connect. 2. `HC_READY_EXTERNAL_ONLY` gives Health Connect only if at least one aggregate in the previous 3 local days was non-null; otherwise the fallback if ready. 3. Otherwise the fallback if ready. 4. Otherwise `NONE` |
| `health_connect` | Health Connect if ready, else `NONE` |
| `sensor` | The fallback if ready, else `NONE` |

Until OD-03 is decided there is no fallback: the state is `FALLBACK_NOT_BUILT`, and a device without a usable Health Connect shows "Steps need Health Connect on this device" instead of a number.

#### 12.2.7 Source-of-truth rules

| ID | Rule | Status |
|---|---|---|
| STP-04 | Room `steps_day` is the single record of daily step totals (D23). Sources are inputs, never authorities | [OR] |
| STP-05 | Each local day has exactly one source. The stored total is that source's value. Writes **replace**; they never add. Overlapping sensor and Health Connect totals are never added | [OR] |
| STP-06 | The source for a day is fixed at the day's first evaluation by `StepSourcePolicy` and stored in `steps_day.source` | [I] |
| STP-07 | Health Connect totals come from `aggregate()` over `[start of day, now]` in the day's zone. Each read returns the whole day, so a repeated read cannot double count. `aggregateGroupByPeriod` is allowed for multi-day backfill (same deduplication). `readRecords` followed by a manual sum is never used for totals. No `dataOriginFilter` by default, so on-device steps are included [D] | [OR] direction, [I] detail |
| STP-08 | If the day's source becomes unusable mid-day, the total freezes at the last good value with `quality = partial`. The next local day uses the source the policy then selects. Segments from two sources are never added | [I] |
| STP-09 | AERUNO never writes steps to Health Connect. No `WRITE_STEPS`. This prevents feedback loops and duplicates | [I] |
| STP-10 | A day is finalised at the first successful read after 06:00 local time on the following day, or after 3 days, whichever is first. Until then Health Connect may revise it (a wearable syncing late, or the user reordering app priority). After finalisation only an audited repair (P1 REP rules) changes it | [I] |
| STP-11 | A day is a local date in `tz_id` stored with the row. Its range is `[date.atStartOfDay(tz), next date.atStartOfDay(tz))`, so DST days have 23 or 25 hours. A travelling phone keeps each day in the zone that day started in | [I] |
| STP-12 | No data is not zero. `quality = no_data` is stored and shown as "no data" | [I] |
| STP-13 | Offline-first: every step source is on the device; steps never use the network; a finalised day never depends on a source being available | [OR] |
| STP-14 | Origin package names returned by Health Connect are never stored (they would reveal which health apps are installed). Only the source class is stored | [I] |
| STP-15 | A sensor "shadow" run beside Health Connect, for comparison, is a diagnostic: device-local, off by default, never written to `steps_day` | [I] |
| STP-16 | Days before the AT cutoff are write-protected from every step source (P1 ATR-07); the repository refuses the write | [I] |
| STP-17 | `StepDayWriter` is property-tested: for any pair (Health Connect total, sensor total) the stored value is one of them, never their sum (`T-STP-U09`) | [I] |
| STP-18 | Step sources are armed on the production-ID build. A grant, subscription or baseline made on a `.debug` or `.spike` build does not count for AT (IDN-11) | [I] |
| STP-19 | No step value is an input to `DayStatusResolver` or any plan-progress calculation (D5, E12 unchanged; `T-STP-U20`) | [O] by D5, [I] guard |
| STP-20 | The source is labelled on Today and in history detail ("Health Connect: phone and connected apps" or "This phone") | [I]; OD-04 [OPEN] |
| STP-21 | Any sensor accounting detects a reboot from the boot count and elapsed real time, never from comparing counter values alone | [I] |
| STP-22 | Arming evidence (`armed_at_utc`, `source_plan`, the `hc` block, and the sensor baseline if one exists) is captured during STAGE and **frozen in `at_attempt.arming_json` before the commit**. At the commit it is copied into `authority.step_baseline`. **Nothing is written to `authority` after the commit.** The former step 9 ("capture the step baseline" after the commit) no longer exists (12.3.1) | [I] |
| STP-23 | The cutoff date C is a full local day owned by Native: `credited_from_utc = cutoff_instant_utc`. Legacy's value for C and later dates is ignored. No composite (Legacy part plus Native part) day is produced unless the owner decides otherwise under OD-06, because STP-05 [OR] says one source per day | [I]; OD-06 [OPEN] |
| STP-24 | A Health Connect credit is a time-range `aggregate()` read, not a boot-relative baseline. A sensor fallback, if OD-03 ever builds one, sets `credited_from_utc = max(cutoff_instant_utc, baseline_captured_at)` and stores day C as `partial` | [I] |
| STP-25 | Uncovered intervals are computed, stored (`step_baseline.uncovered_intervals`) and shown in the wizard. None is silently zero | [I] |
| STP-26 | DL-06 `device.steps.baseline` (DataStore) is never Authority Transfer evidence. If it is missing after a restore or commit the sensor path recaptures it and flags the interval | [I] |

#### 12.2.8 Fallback candidates and decision rule (OD-03) [OPEN]

Nothing in this table is built or selected. The candidates differ in what they need and what is unproven.

| | A. Health foreground service (Legacy approach, improved) | RA. Recording API on mobile | C. Snapshots without a service |
|---|---|---|---|
| How | A service keeps `TYPE_STEP_COUNTER` registered; AERUNO differences the counter | Google Play services records steps after `subscribe`; AERUNO reads daily buckets with `readData`; collect periodically because only 10 days are kept [D] | Read the counter at app open, boot, day change and from periodic work |
| Needs | `ACTIVITY_RECOGNITION`, `FOREGROUND_SERVICE`, `FOREGROUND_SERVICE_HEALTH`, boot receiver, persistent notification | `ACTIVITY_RECOGNITION`, Google Play services, `play-services-fitness` | `ACTIVITY_RECOGNITION` |
| Sensor registered when AERUNO is closed? | Yes (the service) | Yes, by Play services [U for Android 13 and lower on real devices] | **Not by AERUNO.** Counting then depends on some other component keeping it active. The Android guide says the sensor counts only while a listener is registered [D] |
| Known risks | Battery, notification, OEM kills, foreground-service rules at targetSdk 36 [U] | Play services dependency; subscription must persist; unknown behaviour across reboot [U] | Possible silent undercount (the premise is contradicted by the guide) |
| Status | Candidate, evidence needed | Candidate, evidence needed, owner must accept the dependency | Candidate, **premise unverified** |

**Decision rule (extends V11 F8; evidence, not preference).** A candidate may be proposed to the owner only if, on a device that can run it: S2-01 to S2-03 and S2-07 to S2-10 pass with app total equal to the source's own delta; the S2-04 midnight series passes; **and, for C, S2-02 (100 steps, 8 hours idle with AERUNO closed, 100 steps) shows the total equals the raw delta including the steps taken while AERUNO had no listener.** RA must also survive a reboot (S2-09) and the owner must accept the Google Play services dependency. A must also show a battery cost the owner accepts (S2-12). If no candidate qualifies, the device uses Health Connect only or shows steps as unavailable, and the owner decides the presentation (V11 D6). Spikes: **S2** (sensor candidates, V11 F8 protocol), **S2h** (Health Connect on the owner phone, 13.3), **S2r** (Recording API; only on a device where it is available).

**What the owner phone can and cannot prove.** The reference phone is Android 16 (V11 I8). It can exercise Health Connect and the sensor candidates, so it can decide the primary path and measure sensor behaviour. It cannot show how Android 12 or 13 behave. Those versions can be exercised only on emulators (API 31 and 33) for lifecycle, and emulators do not provide a real step counter [U]. Support for Android 12 and 13 is therefore "supported, device-unverified" unless a device exists (OD-10).

#### 12.2.9 Data model and privacy [I]

**`steps_day` (additive to P1 section 6.1).** `date` (ISO local date), `total` (integer), `source` (`legacy_import`, `health_connect`, `sensor`, `recording_api`), `quality` (`exact`, `partial`, `estimated`, `no_data`, `legacy`), `tz_id`, `read_at`, `finalized_at`, and the provenance block (P1 6.2). `origin = legacy_import` rows are those imported from `prefs.ds` (P1 K39); they carry `source = legacy_import` and `quality = legacy`.

**Settings and device-local keys (defined in integrated P1 section 5.7).** NS-07 `steps.source_preference` (`auto`, `health_connect`, `sensor`; portable). DL-13 `device.steps.source_state` and DL-14 `device.steps.last_aggregate_at` (device-local). DL-06 `device.steps.baseline` is kept for a sensor fallback.

**Privacy implications.**
- Steps are health data. AERUNO reads only `READ_STEPS`, stores only daily totals, and keeps them on the device. Raw step records and origin names are not stored (STP-14).
- Daily totals are part of exports and of the Layer B payload (P1 section 9). The owner must confirm that this is acceptable for Android Auto Backup (OD-09). Device-local keys and any sensor baseline are never exported.
- A Health Connect total can include a wearable and other apps (deduplicated by the user's priority list [D]), so it can differ from the old phone-only history. The source is labelled (STP-20, OD-04).
- The user can revoke the permission at any time in Health Connect. Deleting AERUNO's data does not delete Health Connect data, and the reverse. No analytics, no network, no third party.
- The permission-rationale screen states: what is read (step counts), why, that it stays on the device, how to revoke.

#### 12.2.10 Failure handling

| Situation | Detection | Behaviour | User sees | Test |
|---|---|---|---|---|
| Health Connect unavailable | `getSdkStatus` = unavailable | Fallback if ready, else `NONE` | "Health Connect is not available on this phone", with an install link on Android 13 and lower | `T-STP-U16`, D08 |
| Update required | provider-update-required status | Prompt to update; fallback meanwhile | Update prompt | U16, D08 |
| Permission not yet asked | `getGrantedPermissions` empty | Explanation sheet, then the Health Connect permission screen, in context | Sheet | D01 |
| Denied | permission result | `HC_DENIED`; fallback or `NONE`; "Try again" and a link to Health Connect settings; no repeated prompting. Whether the system re-prompts after repeated denials is [U] | Status in Me | D07 |
| Revoked while in use | `getGrantedPermissions` on resume; `SecurityException` on read | Freeze today as `partial` (STP-08); next day fallback or `NONE` | Banner | U14, D07 |
| No data (null aggregate) | null result | `no_data`, not 0 | "No data" | U08, D12 |
| Read error, rate limit | exception | Retry with backoff; keep the last good value; mark stale | Stale marker | U16 |
| User clears Health Connect data | totals drop | Finalised days unchanged (STP-13); today may drop | "Health Connect data changed" | D12 |
| User reorders app priority | aggregate changes | Today and the two previous days may change until finalised (STP-10); finalised days do not | none | D09 |
| `ACTIVITY_RECOGNITION` revoked (fallback) | permission check; the process may be ended by the system on revocation [U] | Freeze today `partial`; `FALLBACK_NEEDS_PERMISSION` | Banner | D07 |
| No step counter sensor | `getDefaultSensor` null | Fallback `NONE` | "This phone has no step counter" | U18 |
| Reboot | boot count or elapsed time changes | Health Connect: nothing to do. Sensor: STP-21 | none | U02–U04, D06 |
| Time or zone change | zone or clock change event | STP-11; no duplicate or lost steps | none | U10–U12, D11 |
| Both sources unusable | state `NONE` | No value written. Never 0 | "Step tracking is off" | U18 |

#### 12.2.11 Migration and Authority Transfer (D24)

**What is preserved.**
- **History.** `prefs.ds` (P1 K39; Legacy keeps about 400 days, AUD-C10) imports in P10a into `steps_day` as `origin = legacy_import`, `source = legacy_import`, `quality = legacy`, `tz_id` = the AT time zone. The new tracking architecture does not touch it (STP-16). The import is exact for values 0 to 200,000 (P1 K39).
- **Baselines.** Three different things share the word:

| Baseline | What it is | Preserved? |
|---|---|---|
| Legacy `lastRaw` | The last raw counter value, in the Legacy SharedPreferences file; boot-relative and device-specific; not in the Legacy export (P1 AL03) | **No, and not needed.** A raw counter value means nothing to another app or after a reboot. Native starts its own |
| AT `step_baseline` (P1 7.2) | Audit fields in the AT record | **Reworked (AUD-D1):** frozen before the commit (STP-22), copied at the commit, never written afterwards (12.3.1) |
| Native sensor baseline (DL-06) | Raw counter, boot marker and elapsed time for a sensor fallback | Device-local; created when a fallback is armed; never exported |

**AT record content (aligned with integrated P1 sections 7.2 and 7.5; AUD-D1).** `step_baseline` keeps `credited_from_utc` and the sensor fields, and gains `source_plan` (`health_connect`, `sensor`, `recording_api`, `none`), `armed_at_utc`, `uncovered_intervals` (list of UTC intervals, possibly empty), and `hc { sdk_status, sdk_extension_version, on_device_available, permission_granted }`. **Where it is captured and persisted.** The arming probe runs during STAGE (12.3.1), its result is held in `at_attempt.arming_json` (a Room row, durable) and frozen when the attempt becomes VERIFIED; the commit transaction copies it into the `authority` row. The `authority` row is therefore complete at the instant it is created and is never updated (T-ATX-03). **Order of the instants:** `export_instant_utc` ≤ stage start ≤ `verified_at` ≤ `commit_instant`, all on local date C (ATX-06); `armed_at_utc` ≤ `commit_instant` always, and `armed_at_utc` < `cutoff_instant_utc` for a gap-free day C; `credited_from_utc = cutoff_instant_utc` for Health Connect. ATC-11 (P1 7.4) is **extended** (no new ID): the step source is armed on the production build, meaning Health Connect `READ_STEPS` is granted and one `aggregate()` returned a value, or a sensor baseline was captured; if `armed_at_utc` is not before `cutoff_instant_utc` the wizard computes the uncovered interval, shows it, and day C will be stored `partial` after the owner acknowledges it.

**Why this does not conflict with D24.**
1. There is one global AT and one cutoff. Native owns steps from the cutoff instant (P1 7.3). Health Connect and sensors are **inputs**, never authorities; Room is the record (STP-04).
2. Legacy may keep counting until it is frozen. Its `ds` entries dated on or after the cutoff are `post_cutoff` and are never imported by a standard import (P1 7.6). "Frozen" in the repository does not stop an installed Android service: Legacy's step service and boot receiver are shut down by the operating-system procedure of ATX-13 to ATX-16.
3. No sync and no write-back: AERUNO never writes to Health Connect (STP-09) and never reads Legacy after AT.
4. No per-source or per-day authority split: the source choice is an input policy inside Native.
5. Health Connect data dated before the cutoff is ignored (STP-16). Legacy history is not "enriched" from Health Connect.
6. A PRE_AT store holds disposable step rows (P1 ATR-02) and a REHEARSAL-mode transfer (ATX-03) never writes AUTHORITATIVE. Real arming happens on the production build (STP-18); the grant belongs to the application ID, so a rehearsal on the production build does not change the real transfer.

**AT day and counted, owned and uncovered intervals (OD-06 [OPEN]; AUD-D1, AUD-D3).** Under the same-day invariant (ATX-06) the cutoff date C is the local date of the final Legacy export and of the commit. Dates before C belong to Legacy: its export is complete for them because the export refreshes `ds` from the counter first [V `pack` and `packFresh` in `LEG/web/js/core/data-io.js` and `steps-progress.js`]. Date C belongs wholly to Native. For Health Connect, day C is read as `[cutoff_instant_utc, end of C)` retroactively, so steps between midnight and the commit are **counted, not lost**, provided Health Connect was already recording for this application, that is, `armed_at_utc` precedes `cutoff_instant_utc` (on-device counting runs only while an app holds `READ_STEPS` [D, 12.2.3]; whether the early hours were really recorded is [U], `T-STP-D18`). Legacy's own value for C, a partial morning figure in a same-day export, is ignored (`post_cutoff`). **Intervals.** Owned by Legacy and complete: dates before C. Counted by Native: `[cutoff_instant_utc, end of C)` from the armed source. Uncovered: `[cutoff_instant_utc, armed_at_utc)` when arming came late (day C stored `partial`), and for a sensor fallback `[cutoff_instant_utc, baseline_captured_at)`. A day that mixes a Legacy part and a Native part is **not** produced (STP-05 [OR]). The owner may correct an imported or `partial` day by hand (an ordinary Native write, `rev + 1`). OD-06 stays open: its options are listed in the front matter.

**Double counting: each path closed.**

| Path | Closed by |
|---|---|
| Legacy and Native both counting after AT | Legacy entries on or after the cutoff are ignored, and Legacy's step service is stopped by procedure (ATX-13 to ATX-16) |
| Health Connect plus sensor | STP-05 and STP-17 |
| Health Connect plus a wearable or second app | The Aggregate API's priority deduplication [D]; AERUNO stores the aggregate, not records |
| Health Connect data from before AT | STP-16 |
| Reinstall and re-grant | The 30-day read window; missing days become `no_data`, never 0 [D] |

#### 12.2.12 Known limitations (documented, not promised)

AERUNO does not promise accurate step counts. Known limits [D unless marked]: the counter reports cumulative steps since the last reboot and resets at reboot; it counts only while a listener is registered; not every device has the sensor; events can be delayed by batching; the counting algorithm is vendor-specific and accuracy varies by device, placement and gait [I]; non-walking motion (shaking, vehicles) can add steps and slow walking, carrying or pushing a stroller can miss them [I; measured in T-STP-D03]; Health Connect totals can include other apps and a wearable, follow the user's priority list and can change when it changes; on-device Health Connect counting needs Android 14 with SDK extension 20 or higher and at least one app holding `READ_STEPS`; Health Connect reads reach back 30 days before the first grant by default; attribution near midnight depends on timestamps the platform supplies [U]; OEM battery management can stop background work [I]. The owner phone is characterised, not graded (V11 F8 candidate limits of 5% and 10% are acceptance candidates, not promises).

#### 12.2.13 Software tests (CI, fakes; proposed, none run)

All use a fake `HealthConnectClient` port, a fake counter, a fake `Clock` and fake zones. Device protocols T-STP-D01 to D19 are in 13.3.

| ID | Test | Pass condition |
|---|---|---|
| T-STP-U01 | Sensor accounting, normal increments | stored delta equals counter difference |
| T-STP-U02 | Reboot detected from boot count | delta equals steps since boot |
| T-STP-U03 | **Regression of the Legacy flaw:** reboot where the new raw value is at or above the old `lastRaw` | delta is not `raw − lastRaw`; equals steps since boot |
| T-STP-U04 | Reboot detected from elapsed time when boot count is unavailable | as U02 |
| T-STP-U05 | First reading after install | baseline set; credit 0; no negative |
| T-STP-U06 | Implausible jump | flagged; not silently credited |
| T-STP-U07 | Delta spanning local midnight | attributed by the stated rule; `quality = estimated` |
| T-STP-U08 | Health Connect aggregate: value, 0, null | `Total`, `Total(0)` stored as 0 with source, `NoData` stored as `no_data` |
| T-STP-U09 | **Never-sum property:** random (hc, sensor) pairs | stored value is one of the two, never the sum |
| T-STP-U10 | DST start and end in three zones | day ranges of 23 and 25 hours; no lost or duplicated hour |
| T-STP-U11 | Zone change of +3 hours mid-day | the day keeps its `tz_id`; no duplicate or loss |
| T-STP-U12 | Manual clock change forward and back | no negative, duplicate or reused day; flagged |
| T-STP-U13 | Write before the AT cutoff | refused for every source |
| T-STP-U14 | Source lost mid-day | frozen `partial`; next day uses the policy's choice |
| T-STP-U15 | Finalisation window | revisions accepted until finalised; rejected after |
| T-STP-U16 | Health Connect state machine: grant, deny, revoke, unavailable, update required, error | each yields the expected `StepSourceState` and message |
| T-STP-U17 | Static guard: no `readRecords(StepsRecord` sum outside the debug source set; no banned Fit symbol (also CI-11) | zero hits |
| T-STP-U18 | Policy table: every device state by every preference | matches 12.2.6 |
| T-STP-U19 | K39 import: boundaries 0 and 200,000; entries dated on or after the cutoff | exact; later dates ignored |
| T-STP-U20 | No step value reaches `DayStatusResolver` | dependency test passes |
| T-STP-U21 | Arming ordering invariants: random instants for export, stage, verify, commit, arming, cutoff | accepted only when the orderings of 12.2.11 hold; every violation yields a named reason |
| T-STP-U22 | AT-day classification: day C from the armed Health Connect source, Legacy value for C ignored, late arming gives `partial` with the exact uncovered interval, sensor fallback gives `max(cutoff, baseline)` | stored values and `uncovered_intervals` equal the fixtures; never a sum of two sources |
| T-STP-U23 | No `authority` mutation after commit: property test over all post-commit tasks | the `authority` row hash is unchanged |

#### 12.2.14 Phases, acceptance, unverified items, rollback

**Phases (detail in section 15).** P0.2 (library compile check), P0.5 (spike builds S2, S2h, S2r), P0.10 (`deprecated-fit-guard`), P1.12 (steps domain), P3.3 (`steps_day`), P7.1 to P7.10, P9.9 (settings UI), P10a.1 (K39 import) and P10a.11 (ATC-11 arming), P12 (privacy disclosure).

**Acceptance criteria (measurable).**
1. T-STP-U01 to U23 green in CI.
2. Owner phone, Health Connect path: after the grant, the stored total for today equals the `aggregate()` value of the same moment exactly, in 10 consecutive checks, and equals the figure Health Connect shows for the day within what its screen displays (T-STP-D02) [U until run].
3. Each availability and permission situation in 12.2.10 reaches the stated state on the device where it can be produced (D01, D07, D08); those that cannot be produced are listed [U].
4. No overlapping totals: U09 and D10 pass.
5. Sensor characterisation recorded for the owner phone (not graded), and the fallback decision (OD-03) recorded with its evidence.
6. K39 import exact (U19) and write protection proven (U13).
7. The AT arming check passes in a REHEARSAL-mode transfer (D17), the AT-day rule holds (D18, U22), and late arming is stored `partial` with the uncovered interval shown (D19) (AUD-D1).
8. The privacy screen and source label are in the app.
9. Every device result is logged with device, Android version, SDK extension, Health Connect version and date; anything not logged stays [U].

**Unverified items (each needs a device or a spike).**

| ID | Item | Settled by |
|---|---|---|
| U-STP-01 | Owner phone SDK extension is 20 or higher | `T-STP-D01` (in-app diagnostic) |
| U-STP-02 | On-device steps appear in Health Connect after the grant | D01, D02 |
| U-STP-03 | A sideloaded build can obtain the `READ_STEPS` grant | D01 |
| U-STP-04 | Aggregate deduplication with two writers; effect of reordering priority | D09 |
| U-STP-05 | Period-bucket and range semantics with zone offsets and DST | D11 |
| U-STP-06 | Background-read flow, if OD-05 is yes | S2h |
| U-STP-07 | Health Connect total against the raw sensor delta | D02 (shadow) |
| U-STP-08 | Whether the counter counts with no listener | S2-02 (D04) |
| U-STP-09 | Android 12 and 13 behaviour | no device: emulator lifecycle only; OD-10 |
| U-STP-10 | Recording API on mobile behaviour and availability | S2r (D15) |
| U-STP-11 | Battery effect of each path | D13 |
| U-STP-12 | Behaviour when the user clears Health Connect data | D12 |
| U-STP-13 | Health Connect counting continuity across reboot and Doze | D05, D06 |
| U-STP-14 | Connect-client compatibility with Kotlin 2.3.0 and AGP 8.13.2 | P0.2 |
| U-STP-15 | Health Connect holds the on-device steps of the hours before the commit on the AT day when arming preceded the cutoff (the retroactive read) | D18 |
| U-STP-16 | The shutdown procedure for Legacy's background activity holds across a reboot, and the observation commands detect the service while it runs | T-LEG-D01 (P10a.12, PAT.5) |

**Rollback.** Source adapters sit behind the `StepSource` port. Disabling Health Connect is one preference value (`sensor`) or one build flag. Stored totals are in Room and never depend on a source after finalisation.

### 12.3 Authority Transfer execution contract (AUD-D1 to AUD-D7)

**Objective.** Make the global Authority Transfer (D24) safe to execute: one irreversible commit, ordered inputs, a rehearsal that cannot commit the real transfer, recovery after the commit, defined handling of late Legacy records and of Legacy's still-running services, and a restore matrix that covers identity and file companions. **Why.** The 5 Dec source draft contained several contradictions: it captured `step_baseline` after committing the append-only `authority` row; it described a production-build rehearsal followed by resetting real authority; it did not order cutoff and commit instants; it created the transfer ID at commit despite requiring it earlier; its no-split check came after Legacy freeze; and it lacked post-commit crash recovery. The independent audit identified these as AUD-D1 to AUD-D7. The corrected execution contracts below, together with integrated P1 sections 7.2, 7.5 and 7.9, now define the proposed resolutions: arming evidence is frozen before commit, rehearsal is isolated from real authority, cutoff/commit ordering is explicit, preflight occurs before freeze, and post-commit tasks are resumable. These are still engineering proposals [I]; implementation and device evidence remain outstanding. **Status.** All ATX requirements are engineering proposals [I] and are aligned with the integrated P1 sections 6–9. Their tests and device evidence remain outstanding as stated below. **No owner decision is made or changed:** D23, D24, D25, D26, "Legacy frozen", "one global Authority Transfer" stand. The one product choice left, how the AT day is counted, is OD-06 [OPEN].

#### 12.3.1 Records, state machine and post-commit tasks

| ID | Requirement | Status |
|---|---|---|
| ATX-01 | Two infrastructure tables (exempt from the provenance block, listed in the P1 6.1 infrastructure list and in the export registry). `at_attempt`: `attempt_id` (UUIDv7, created at STAGE), `mode` (`REAL`, `REHEARSAL`), `state` (`STAGED`, `VERIFIED`, `COMMITTED`, `COMMITTED_REHEARSAL`, `ABORTED`), `zone_id`, `cutoff_local_date`, `cutoff_instant_utc`, `export_sha256`, `export_instant_utc`, `arming_json` (frozen at VERIFIED), `checklist_json`, `created_at`, `verified_at`, `committed_at`. `at_post_commit`: `transfer_id`, `task`, `state` (`PENDING`, `DONE`, `FAILED`), `attempts`, `artifact_sha256`, `done_at`. Both change only through forward-only transitions in the repository | [I] |
| ATX-02 | `authority` (P1 7.2) is **immutable after creation** (no UPDATE, no DELETE; a trigger and a repository rule). `transfer_id` equals `at_attempt.attempt_id`; `step_baseline` is copied from `arming_json` inside the commit transaction. The "planned transfer ID" shown in the wizard and typed in ATC-13 is that same `attempt_id`, created at STAGE (integrated P1 7.2 now records the attempt ID at STAGE and copies it at commit) | [I] |
| ATX-02a | State machine. (no attempt) → `STAGED` (staging import, route staging, arming probe; abortable) → `VERIFIED` (all verification checks pass, arming frozen; the last abortable state) → **one Room transaction**: insert the `authority` row (AUTHORITATIVE), set `at_attempt.state = COMMITTED`, insert the `at_post_commit` rows as `PENDING` → post-commit tasks run idempotently → `AT_COMPLETE`. A crash before the commit transaction rolls back to PRE_AT and removes staged rows by job ID (P1 7.8). A crash after it resumes from `at_post_commit` at every app start. The app works as AUTHORITATIVE meanwhile and Legacy stays frozen | [I] |
| ATX-02b | Post-commit tasks (required, each idempotent, each verified by artifact SHA-256 where it makes an artifact): `RECEIPT` (the AT receipt written and verified); `POST_SNAPSHOT` (first A1 snapshot pair, routes included, verified); `AUDIT_EXPORT` (a verified complete Layer A export with the audit trail: the Layer A copy of the raw and lossy import values, BKX-07); `ROUTES_VERIFY` (routes database integrity and per-run point counts equal the staged counts); `STEP_ARM_VERIFY` (the armed source returns a value); `SCHEDULE_SWITCH` (scheduled export enabled only if OD-12 is recorded and a folder is chosen, otherwise `off` with the deferral written into the receipt, BKX-05); `BACKUP_MARKER` (manifests and the Layer B payload carry `authority_state = AUTHORITATIVE`). A task whose artifact is missing or fails its hash is redone | [I] |
| ATX-02c | `AT_COMPLETE` is derived: `authority.state = AUTHORITATIVE` and no `at_post_commit` row of the transfer is not `DONE`. Until then the app shows "Authority Transfer committed, finishing (n of m)"; PAT.4, SG-NB-01 and any claim that the transfer is complete are blocked. The plan never declares the transfer complete while a required artifact is absent | [I] |
| ATX-02d | Routes missing or invalid after the commit (`ROUTES_VERIFY` fails): affected runs get `route_state = unavailable`, never `present` without points, and a route re-attach item is queued (P10b.3) from the archived Legacy export (ATC-04 copies) or a Layer A complete export. **Route restoration is an add-only supplement, not a repair**: REP-05 ("repair never inserts rows") stands, and P1 6.4 step 5 "offered for repair" is replaced by "offered for route re-attach" (reflected in integrated P1 section 6.4) | [I] |
| ATX-05 | **Active-run block (ATC-14, reflected in integrated P1 section 7.4).** The transfer is not staged or committed, a restore is not applied, REVERT AUTHORITY, Reset test data and a rehearsal commit are refused, and the Layer B first-launch restore is not offered while a Native run is active or any run spool lacks its `closed` trailer (GPS-13). The check is made again inside the commit transaction | [I] |

#### 12.3.2 Ordering, cutoff, time zone and the preflight (AUD-D3)

| ID | Requirement | Status |
|---|---|---|
| ATX-06 | **Instants and zone.** The AT zone `Z` is fixed at STAGE from the device zone; ATC-10 requires it to be the owner's home zone and automatic time and zone enabled (the app can read the automatic-time settings [D, confirmed at P10a.5]; the home zone is owner-confirmed). `export_instant_utc` is Legacy's `exported`, a UTC string (`new Date().toISOString()` in `pack()`, `LEG/web/js/core/data-io.js`) [V]; **Legacy stores no zone**, so the wizard shows the export's local date and time in `Z` ("made 7 Dec 2026, 09:12 in Europe/Berlin") and the owner confirms it. `cutoff_instant_utc = C.atStartOfDay(Z)`. **Invariants.** INV-1 same day: local date of `export_instant_utc` in `Z` = C = local date of `commit_instant` in `Z`. INV-2 order: `export_instant_utc` ≤ stage start ≤ `verified_at` ≤ `commit_instant` ≤ end of C, and `commit_instant − export_instant_utc` ≤ 120 min (candidate; the dead interval). INV-3 arming: `armed_at_utc` ≤ `commit_instant`; `armed_at_utc` < `cutoff_instant_utc` for a gap-free day C, otherwise the uncovered interval is computed, shown and acknowledged (STP-25). INV-4 empty store: no domain row exists in the primary store (ATR-04), where "empty" means no row in any domain table, no `import_job` or `at_attempt` of kind AT, and no `setting` row other than those the onboarding creates (NS-01); infrastructure rows `audit_event` and `backup_record` may exist. If the local date changes between STAGE and the commit, or the dead interval is exceeded, the attempt is `ABORTED` and a new export is needed. A cross-midnight transfer (export on D, commit on D+1) is not offered; wanting one is an owner decision under OD-06 (c) and would need a different design | [I] |
| ATX-06a | Consequences of the same-day rule. (i) The owner picks a day with no Legacy activity before the export (do it in the morning, before training). The clean-day check (P1 7.3) applies to C and later and **excludes step day totals** (integrated P1 section 7.3 excludes step-day totals from the clean-day check because steps are re-sourced under STP-23). (ii) What the owner does on date C between the export and the commit is recorded nowhere: forbidden by ATC-12 and by the wizard's confirmation; if it happened it is entered in Native afterwards as ordinary Native rows dated C, because date C is Native's. (iii) A Native-created row dated **before** C after the commit is allowed only through an explicit "late entry for a pre-cutoff date" action, which flags the row in the audit trail; it keeps Legacy-owned history from being silently extended and lets a later import recognise a possible duplicate | [I] |
| ATX-07 | **Preflight before the freeze.** The ATC-05/06 no-split logic runs in dry-run mode on a **non-final** export at least one day before the transfer and reports what would block (progress, run or log dated on or after the candidate C; programme days on or after C with progress). The final check still runs on the final export. If it fails, the freeze is lifted: the owner corrects in Legacy, makes a new export, and the attempt restarts (ATC-12's attestation restarts with it). P1 ATC-12 is read accordingly | [I] |
| ATX-08 | **Procedure order (replaces P1 7.5 where it differs).** 0 dry-run preflight on a non-final export (PAT.0). 1 pick the day; confirm no Legacy activity today. 2 re-check arming (ATC-11). 3 freeze Legacy, final export, two independent copies (PAT.1). 4 wizard: choose the file, hash it, dry run, checklist. 5 STAGE. 6 VERIFY (arming frozen). 7 typed confirmation and COMMIT. 8 post-commit tasks (ATX-02b). 9 `AT_COMPLETE`. 10 Legacy background shutdown and verification (PAT.5). The former step "capture the step baseline after the commit" does not exist | [I] |

#### 12.3.3 Rehearsal that cannot commit the real transfer (AUD-D2)

| ID | Requirement | Status |
|---|---|---|
| ATX-03 | A **REHEARSAL**-mode transfer runs the real wizard, importer logic, verification, arming probe and checklist against a **separate rehearsal store** (`aeruno_rehearsal.db` and `aeruno_routes_rehearsal.db`, in `noBackupFilesDir`) opened by the same repository code. It never opens, reads or writes the primary `authority` table. In the primary database `authority.state` is restricted by a CHECK to `PRE_AT` and `AUTHORITATIVE` and an insert guard requires `at_attempt.mode = 'REAL'`; the rehearsal store's attempt can reach only `COMMITTED_REHEARSAL`. "Reset rehearsal" deletes the rehearsal files. **No in-app way back from a real AUTHORITATIVE state is introduced** (P1 ATR-06 and 7.8 stand). Not to be confused with the importer's `REHEARSAL` *mode* (P1 6.5), which imports fixtures into the **primary** PRE_AT store as disposable test data (ATR-02); the REHEARSAL-mode *transfer* runs the transfer wizard against the separate rehearsal store | [I] |
| ATX-04 | The rehearsal runs on the **production-signed, production-ID build** (so ATC-01 identity, the certificate check, Health Connect arming and the folder picker are the real ones; IDN-12). Every rehearsal screen shows "REHEARSAL: nothing is transferred". "Reset test data" (wipe the primary PRE_AT store, with a snapshot) remains a separate action and is not an authority reversal. The rehearsal store is also the non-destructive restore target after the transfer (BKX-09) | [I] |
| ATX-04a | Alternatives, not needed unless the owner prefers one: **R-B** rehearse only on `.debug` or `.spike` IDs with a faked certificate check (cheaper; loses the identity and certificate evidence that SG-BETA-02 and SG-BETA-05 ask for on the production build); **R-C** no full rehearsal, only unit and instrumented tests (not recommended). The default is the rehearsal store above | [I] |

#### 12.3.4 Late and plan-relative Legacy records (AUD-D6)

| ID | Requirement | Status |
|---|---|---|
| ATX-09 | Every imported record carries a **source and time attribution**: `date_basis` (`dated`: a date or epoch in the Legacy data; `programme_index`: `plan.start + dayIdx`; `unattributed`) and `programme_id` (nullable). Programme-index records (`setLog`, `wtLog`, `reps`, `rd`) are attached to a programme only by the evidence rule LGX-08; otherwise `programme_id` is NULL pending R-ATTR (Part 1) | [I] |
| ATX-10 | The AT import stores an **attribution watermark** in `import_meta`: per collection the set of imported source keys, and per programme the highest imported day index. A later Legacy export is classified against it: ID already imported gives `already_imported`; same ID with different content gives `legacy_changed` (never applied); ID absent and `date_basis = dated` and date before C gives `new` (eligible for P10b); date on or after C gives `post_cutoff`; ID absent and `programme_index` or `unattributed` gives **`undatable_late`, never auto-imported**, listed for per-item owner adoption (POST_CUTOFF_ADOPT), because a plan-relative entry cannot be proved to precede the cutoff | [I] |
| ATX-11 | `reps` entries are `[dayIdx, reps]` pairs kept as the newest 400 per exercise [V `LEG/web/js/core/sheets-views.js:182`, `features/progression.js:17`]. They are programme-index records and **AT-only**: a later export never adds them by ID (LGX-07) | [I] |
| ATX-12 | `ds` entries dated on or after C are `post_cutoff` and ignored. Singleton state (`lvl`, `lrd`, `rdAp`, `rdOv`, settings) that differs in a later export from the baseline is `legacy_changed` and ignored | [I] |

#### 12.3.5 Frozen Legacy services (AUD-D6)

**Facts [V].** `LEG/native/java/StepsPlugin.java`: the `Svc` health foreground service is `START_STICKY`, stops itself when `hasPerm` is false (lines 234 to 237) and is relaunched by a `Boot` receiver only if `hasPerm && hasSensor` (line 341). `RunService.java` is `START_NOT_STICKY`. Legacy also schedules reminder notifications and has home-screen widgets. Android's stopped state, in which an app receives no broadcasts (boot included) until the user launches it, is documented platform behaviour [D, confirmed by T-LEG-D01].

| ID | Requirement | Status |
|---|---|---|
| ATX-13 | Legacy stays installed after the transfer (D25), but its background activity is shut down by an **operating-system procedure that changes no Legacy code**, performed **after the COMMIT** (PAT.5), so that an aborted attempt leaves Legacy usable: (a) revoke Physical activity for Legacy; (b) revoke Notifications for Legacy; (c) remove Legacy's home-screen widgets; (d) Force stop. Effect: the step service cannot restart (no permission), alarms and notifications stop, nothing is broadcast to a stopped app. **ATC-12 is amended accordingly in integrated P1 section 7.4:** before the commit it requires only no run in progress and no data entry in Legacy after the export; "Legacy background tracking stopped" is satisfied by PAT.5 after the commit. Legacy's background step counting before the commit is harmless: dates before C are complete in the export and date C is read from the Native source (STP-23) | [I] |
| ATX-14 | Owner-run, logged evidence, **T-LEG-D01** (all [U] until run): Settings shows Physical activity and Notifications as Not allowed for Legacy; `adb shell dumpsys activity services <LEGACY_ID>` lists no running Legacy service; `adb shell dumpsys package <LEGACY_ID>` shows `stopped=true`; after a reboot, 10 minutes later, the same two checks still hold and no Legacy notification exists. **Positive control (P10a.12):** run the same commands while Legacy is running, before the freeze, and see the service, so the commands are known to detect it | [I] |
| ATX-15 | The procedure is repeated after Android system updates and whenever Legacy has been opened (opening Legacy with permission re-granted may restart its service). Nothing here modifies Legacy; any change to Legacy before retirement needs the owner's explicit approval (V12P) | [I] |
| ATX-16 | **Accepted residual risk.** If the owner re-grants permission and opens Legacy it can again accrue steps and data in its own store. None of it reaches Native automatically (D24: no ongoing sync); step days on or after C are `post_cutoff`; plan-relative entries are `undatable_late`; ATC-12 is owner attestation | [I] |
| ATX-18 | Optional, best effort: if the Legacy package ID is declared in `<queries>`, Native may read `ApplicationInfo.FLAG_STOPPED` for it and show "Legacy appears stopped or running". Informational only, never a gate; its behaviour is [U] until tested (T-LEG-D02) | [I] |

#### 12.3.6 Restore matrix additions and who verifies what (AUD-D7)

| ID | Requirement | Status |
|---|---|---|
| ATX-17 | Additions reflected in the integrated P1 7.7 matrix. **Different application ID** (including `.debug` and `.spike` against release): **Blocked**; the one exception is PRE_AT to PRE_AT "cross-build rehearsal restore" with a typed confirmation and test data only. **Signing certificate**: for snapshots and AUTHORITATIVE exports the manifest's `signing_cert_sha256` must be in the accepted list (IDN-13) or the restore is **Blocked**; a PRE_AT export from another certificate is allowed with a warning (a data file, not a trust boundary). **Key-loss contingency (10.3):** an AUTHORITATIVE backup from a previous production ID into a successor ID is Blocked by default and allowed only with the typed phrase `ADOPT LINEAGE FROM <old id>`, logged in `audit_event`. **WAL and SHM companions:** before the swap close the databases, run `PRAGMA wal_checkpoint(TRUNCATE)` (best effort), and move **all of** `aeruno.db`, `aeruno.db-wal`, `aeruno.db-shm` and the routes pair to `*.pre_restore`; staged databases are checkpointed and closed and must have no `-wal` or `-shm` before the swap (asserted); after the swap any stray companion is deleted; the journal lists every file; an old `-wal` is never left beside a new main file | [I] |

| Check | App can verify | Owner attests |
|---|---|---|
| Container validity, `formatVersion`, application ID, certificate digest against the list, `authority` block, schema version, `integrity_check`, row counts | Yes | |
| Two Legacy copies have the same SHA-256 | Yes | |
| Two Legacy copies were written to different tree URIs or provider authorities (heuristic) | Partly | |
| The two copies are on independent physical media or accounts (ATC-04) | | Yes |
| Legacy is frozen and its services are stopped (ATC-12) | Only the optional stopped flag (ATX-18) | Yes, with T-LEG-D01 evidence |
| Home time zone (ATC-10) | Automatic time and zone settings | Yes |
| Key copies exist (G-KEY) | | Yes |

**Tests (proposed, none run).** `T-ATX-01` state machine property test: forward-only; abort allowed only before COMMITTED. `T-ATX-02` INV-1 to INV-4 across DST, midnight rollover and zone changes. `T-ATX-03` `authority` immutability: UPDATE and DELETE rejected; row hash identical after every post-commit task. `T-ATX-04` a rehearsal on the production build leaves the primary `authority` table empty and `state = PRE_AT`, and a REAL commit attempted from the rehearsal path fails. `T-ATX-05` kill at every post-commit task boundary: resumes; `AT_COMPLETE` only when every task is `DONE` with a matching artifact hash. `T-ATX-06` routes database deleted after the commit: `ROUTES_VERIFY` fails, runs become `unavailable`, re-attach queued, Repair inserts nothing. `T-ATX-07` the attempt aborts on date rollover and on the dead-interval limit. `T-ATX-08` active-run block at every guarded action (with `T-GPS-10`). `T-ATX-09` restore matrix: foreign ID, foreign certificate, lineage phrase. `T-ATX-10` WAL swap with a non-empty WAL, kill at each journal step. `T-ATX-11` dry-run preflight on a non-final export reports exactly the split items of the fixture. **Device (owner, [U]):** `T-LEG-D01` as ATX-14; `T-LEG-D02` the optional stopped-flag check.

### 12.4 Backup validity, privacy timing and Layer B proof (AUD-E1, E2, E3, E5, F5, F6)

**Objective.** A file counts as a completed backup only if it proves it, whatever its name or provider; no scheduled export starts before the privacy and encryption policy is recorded; Layer B restore proof exists before SG-AT and is never re-run destructively on real data. **Status.** All BKX requirements are [I] and are aligned with integrated P1 sections 9.3–9.5, ATC-09 and BAK-05.

| ID | Requirement | Status |
|---|---|---|
| BKX-01 | **Validity contract (AUD-E1).** A file is a valid completed backup only if all hold: V1 the ZIP parses with a valid central directory; V2 the last entry `COMPLETE.json` is present (it holds the manifest SHA-256, the entry count, the total size, `createdAtUtc` and `backupId`); V3 every entry matches `SHA256SUMS`; V4 `manifest.backupId` equals `COMPLETE.backupId`; V5 for app-written files, a `backup_record` row `VERIFIED` carries the same `backupId` and whole-file SHA-256, or the owner imports the file explicitly and V1 to V4 pass. **A filename is never evidence.** Restore, retention and the picker reject any file that fails V1 to V4 (integrated P1 BAK-05 defines validity by verified content, not by filename) | [I] |
| BKX-02 | **Manual export** (`ACTION_CREATE_DOCUMENT`): the provider creates the final-named document at once, so rename is not available. Protocol: record `backup_record` as `WRITING` with the `backupId` and remember the document URI device-locally (DL-15); stream the ZIP; write `COMPLETE.json` last; close; **re-open and verify V1 to V4 and the whole-file SHA-256**; only then set `VERIFIED`. On failure, or after process death, the next launch sets `INCOMPLETE` and tries to delete the document it created; if it cannot, it says so and the file still fails V2 | [I] |
| BKX-03 | **Scheduled export** (tree URI): create the document with a non-final name (`<name>.aerunobak.partial`), write, verify as above, then try to rename. If the provider cannot rename (`FLAG_SUPPORTS_RENAME` absent, or the rename returns no URI), **copy** into a new final-named document, verify it, then delete the `.partial`; a crash in the copy leaves a final-named file without `COMPLETE.json`, which is rejected by V2 and removed by BKX-04. The rule that holds is BKX-01, not the name | [I] |
| BKX-04 | **Cleanup and retention.** Records in `WRITING`, `INCOMPLETE` or `INVALID` older than 24 h, and their documents, are deleted by the app, only those it created (tracked by `backupId`, which is also an 8-character suffix of the name). Retention counts only `VERIFIED` records and never deletes the newest verified backup | [I] |
| BKX-05 | **Privacy timing (AUD-E2).** `backup.schedule.frequency` accepts only `off` until the privacy policy is recorded (NS-08 `backup.privacy.recorded` (integrated P1 section 5.7)) and OD-12 is recorded (D-ENC, G-PRIV per channel, cloud-folder acceptance). The Authority Transfer's `SCHEDULE_SWITCH` task (ATX-02b) sets `daily` only if the policy is recorded and a folder is chosen; otherwise the frequency stays `off`, a banner says "Automatic export is off until you choose privacy settings", and the receipt records the deferral. Layer A snapshots (app-private) are unaffected. Manual export always shows the plain statement that the file is not encrypted unless the owner chose encryption, that it contains health data and, if chosen, routes, and that a synced folder may upload it. **Plaintext is never described as safe.** Legacy's own export files are plaintext and include GPS; the archived copies (ATC-04) are the owner's to protect | [I]; OD-12 [OPEN] |
| BKX-06 | **ATC-09 amendment (reflected in integrated P1 section 7.4).** "A scheduled-export folder is chosen and G-PRIV is set" becomes "OD-12 is recorded and a scheduled folder is chosen, **or** the owner records that scheduled export is deferred, in which case Layer A relies on private snapshots and manual exports and the receipt says so". The Authority Transfer is not blocked by the deferral | [I] |
| BKX-07 | **Layer B shedding (AUD-E3).** The shedding order of P1 9.5 may drop `audit_event` and `import_meta` older than the baseline. This is acceptable only because Layer A holds the same information: the post-commit `AUDIT_EXPORT` task (a verified complete export with the raw and lossy import values) must exist, and the payload manifest records `shed` and the UI says "Automatic backup is incomplete: keep a manual export". Layer B is never the only copy of raw or lossy import values. Quota and restore behaviour remain [U] until S-QUOTA and `T-BAK-B1..B8` | [I] |
| BKX-08 | **Layer B proof exists before SG-AT (AUD-F6, F4, F5).** `T-BAK-B1..B8` are run in P10a.9, each PASS, FAIL or INCONCLUSIVE logged, on the **Zone-4-signed production-ID build** (IDN-12) and on a store without AUTHORITATIVE data. B3 failing labels Layer B "unproven" and is not a blocker; S-QUOTA is recorded in P10a.8. SG-AT-06 lists the tests explicitly | [I] |
| BKX-09 | **Destructive-test rule (AUD-F5).** A test that uninstalls, clears data or restores over the primary store runs only while the primary store holds no AUTHORITATIVE data (QA-11). After the transfer, backup proof uses non-destructive variants: restore into the **rehearsal store** (ATX-03, ATX-04) and Layer A verification; for Layer B only the payload written, its size and its manifest are checked. Re-running `T-BAK-B1..B8` after the transfer needs a second device or Android user and the owner's explicit consent. SG-NB-03, SG-R1C-03 and SG-CUT-04 are read this way | [I] |
| BKX-10 | **SQLite (AUD-E5).** `VACUUM INTO` needs **SQLite 3.27.0 or later** [D, SQLite release notes]. The SQLite version on the owner phone and on each emulator image is [U] until S-VAC reads `sqlite_version()`; the fallback (checkpoint and copy under the barrier, P1 9.2) exists and is tested (`T-BKX-10`) | [I] |
| BKX-11 | Manifests of exports, snapshots and the payload carry `app_id` and `signing_cert_sha256` (recorded in integrated P1 section 9.3) so ATX-17 can check them | [I] |

**Tests (proposed, none run).** `T-BKX-01` truncation at every 4 KB offset and a kill before `COMPLETE.json`: every file invalid. `T-BKX-02` a fake `DocumentsProvider` without rename (instrumented): the copy-and-delete path runs and no partial is ever accepted. `T-BKX-03` retention ignores `INCOMPLETE` and `INVALID` and keeps the newest `VERIFIED`. `T-BKX-04` cleanup deletes only app-created orphans. `T-BKX-05` manual create-document killed mid-write: record `INCOMPLETE`, deletion attempted, picker rejects it. `T-BKX-06` scheduled export refused while OD-12 is unrecorded. `T-BKX-07` transfer commit with an unrecorded policy: `frequency` stays `off` and the receipt notes the deferral. `T-BKX-08` shedding writes the `shed` list and the banner. `T-BKX-09` the test harness refuses destructive tests on an AUTHORITATIVE store. `T-BKX-10` `sqlite_version()` probe and fallback.

### 12.5 Legacy source facts and migration contracts scheduled by Part 2 (AUD-C1, C3 to C10)

Part 1 sections 5–9 contain the integrated migration registers. The source findings below supplement those registers and were established by re-reading the pinned source (commit `f96535a1d9c10e1f6a95aa979db76d7d0804e8bf`). Source facts are [V]; the census run is [S] (see `AERUNO_HANDOFF/MASTER_DEVELOPMENT_PLAN_v1.2/SUPPORT/LEGACY_AST_CENSUS_RESULTS.md`).

| ID | Contract | Status |
|---|---|---|
| LGX-01 | **Stale documents (AUD-C1).** P0.6 supersedes the earlier prototype-era guidance in `AGENTS.md` Part 2 sections 3.3–3.5, the identity wording in `START_HERE.md`, the Room/DataStore wording in the Path A companion, and any conflicting statements in the architecture notes. Current rules: no credentials in source or update ZIPs; only the designated signing job may receive an Environment secret after owner approval; v1.2 governs product scope and task order; Room owns portable data/settings and DataStore is device-local. `T-LGX-10` scans active repository documents for superseded instructions and ignores explicitly historical directories. | [I] |
| LGX-02 | **AST census (AUD-C4).** `tools/census/legacy_census.mjs` (proposed; a prototype was run, see the results file) parses every JavaScript file and inline script under `LEG/web` with an ES parser, follows aliases of `PR` (the identifier, `window.PR`, `w.PR`, `root.PR`, `APP.prefs`, functions that return them such as `pref()`, and the object literal assigned to `prefs:`), plan-level aliases (`axPlan()`, `APP.plans[x]`), `localStorage` and its wrapper calls, and the `getSharedPreferences` names in Java. CI job `legacy-census-diff` fails when a written key or storage key is neither in the registry (K, UK, AL) nor in a reviewed allow-list. A regex over `PR.<key> =` is not a census | [I] |
| LGX-03 | **Census results (AUD-C4) [S on the pinned snapshot].** Written `PR` keys outside the whitelist: `v2Liquid` (`ui/v2-liquid.js:244`), `v2LiquidP` (`:166`), `v2Rst` (`ui/v2-core.js:25`, `core/sheets-views.js:266`) become **UK07, UK08, UK09**. **`born` has a writer** (`pr.born = Date.now()` on a brand-new install, `core/sheets-views.js:266`; consumers `axQuiet()` at `:218`, `ui/help.js:18`, `ui/settings.js:119`): UK06's "no writer found [U]" is withdrawn. Older-location fallbacks `PR.schedMap` and `PR.workoutEdits` (deleted at load, `core/sheets-views.js:269`), `d.prefs.schedMap` (read by `doImport`) and `PR.routes` are notes on M07, M08 and K30, not new rows. The plan-level field `coach` (`features/coach.js:15`: `log`, `owned`, `last.undo`) is **not written by `pack()`** (which exports `plan`, `progress`, `schedMap`, `workoutEdits`, `routes`, `rsum`, `gen`): new **AL19**, Smart Week state (L6). localStorage keys missing from M26: `axHomeMore` (`ui/home.js`) AL20; `arya28v1` (old v1 store read once in `loadApp`) AL21; `axIcon` and `axIconMatch` (`features/appicon.js`) belong to AL07, which is **localStorage, not SharedPreferences**; `aryaApp2.bakts` and `.preimport` belong to AL17. **Register size:** K 40 + UK 9 + AL 21 = **70 rows**, generated from the registry and never typed (QA-12); every place that said "64" says "all K, UK and AL rows" | [S] census, [I] row proposals |
| LGX-04 | **S-RECOV scope (AUD-C3).** S-RECOV inventories both stores: SharedPreferences (`arya_steps`, `arya_voice`, `arya_widget`, `arya_sync`) and the WebView profile (localStorage LevelDB holding the `aryaApp2` JSON with plans, `swaps` and `coach`, and `axLite`, `axSync`, `axWx`, `axTips`, `axHomeMore`, `axIcon*`; IndexedDB `aryafit-lib`, `features/library.js:13`). Whether `run-as` works is [U]: Legacy is built with `assembleDebug` [V `LEG/.github/workflows/build.yml`], so the installed APK is probably debuggable [I]. If it does not work, swaps and Smart Week state are read from Legacy's own screens and re-entered (a G-DISP choice). S-RECOV never writes to Legacy | [I] |
| LGX-05 | **Route and summary pairing (AUD-C5).** A route point is `[lat (5 decimals), lon (5 decimals), epoch ms]` [V `core/timers-run.js:49`]. A run summary's `t` is the run's **end** (commit) time: `core/timers-run.js:121` passes `t: Date.now()` when saving, `features/runcalc.js:159`; it carries `s` seconds and `d` metres. The arrays are independent: `rsum` is pushed for every run and capped at 10 by `shift` (`timers-run.js:122`); `routes` gets a run only when it has at least 5 points (`saveRoute`). Pairing key: a route is paired with the unique summary of the same programme day whose `t` lies within 5 minutes after the route's last point time and whose `s` is within 20% of last minus first point time (candidate tolerances, [U] until RF1). Unpaired routes become route-only runs (summary derived and flagged); unpaired summaries become summary-only runs (`route_state = none`). **Never by index.** P1 M09, M10, AL14 and `T-MIG-07` are corrected: the "exactly 520 points" detector is withdrawn (Legacy-recorded routes cannot reach it) and every route is `legacy_decimated` (GPS-15) | [I] |
| LGX-06 | **Run identity and date (AUD-C5, C6).** `run ␟ planKey ␟ dayIdx ␟ endEpochMs` (end time from the summary, or the last route point when there is none), collisions broken by the canonical-content hash; the summary and the route share the run ID by pairing, not by ordinal. A run's classification date is the programme day it belongs to (`plan.start + dayIdx`, Legacy's own attribution); `rsum.t` only flags near-midnight disagreement. This corrects P1 7.3, which treated `rsum.t` as the start instant | [I] |
| LGX-07 | **Other identities (AUD-C6).** `rep_history ␟ exerciseNFC ␟ dayIdx ␟ n`, `n` = position among entries with the same `dayIdx` in file order; AT-only (ATX-11). `set_log` and `weight_log ␟ exerciseNFC ␟ dayIdx ␟ setIdx` unchanged (`wtLog` is `{exercise:{dayIdx:[kg per set]}}` [V `features/loads.js`, `features/progression.js:41`]). **Plan key:** Legacy's fallback is `"p"+n` with `n` still 0 inside the loop, so it is the constant `p0`, and a collision silently overwrites a plan (`doImport` in `data-io.js`) [V]; Native uses `sanitize16(rawId)` and, on an empty result or a collision, `p~<hash8 of the canonical plan>`, never an ordinal; collisions are reported, never overwritten. **`dayIdx` and rescheduling:** Legacy's `axShiftSt` renumbers keys for future days only (a past day cannot be rescheduled: `i < todayIdx()` is refused [V]), so pre-cutoff keys are stable; a `schedMap` difference between two exports marks future-day keys `legacy_changed` | [I] |
| LGX-08 | **Attribution evidence rule.** S-REAL (P3.12) counts, on RF1, the programmes with any progress or run. If exactly one, programme-index records attach to it. If more than one, R-ATTR (owner, Part 1) is raised with the counts. Legacy itself merges entries of different plans that share a `dayIdx` into one key (`PR.setLog[name][dIdx]`), so such data is already lost in Legacy; the loss disclosure says so | [I] |
| LGX-09 | **Schema reconciliation (AUD-C7).** `setting` rows use the deterministic ID `UUIDv5(setting ␟ nativeKey)` for every origin (the key is unique), PK `id`, `key` UNIQUE; PRV-03's UUIDv7 rule exempts `setting`. `import_meta` is an infrastructure table (no provenance block, append-only), ID `UUIDv5(import_meta ␟ importJobId ␟ legacyKey)`, listed in the export registry as EXPORTED. `T-PRV-05` is read: every non-infrastructure table has the provenance block and an `id` PK; the infrastructure tables are `import_job`, `import_meta`, `authority`, `at_attempt`, `at_post_commit`, `audit_event`, `backup_record`, `repair_job`, `repair_row_log` | [I] |
| LGX-10 | **Parity inputs (AUD-C8).** The oracle runs Legacy's engines with an injected fixed date `ORACLE_TODAY` (a `Date` shim in the Node `vm`), and `ParitySheet` and the goldens take the same `parityDate` from the injected `Clock`. Readiness (`features/readiness.js:40` reads `PR.ds` and the step goal) and the weekly review (`features/weekly.js:21` reads `PR.ds`) list steps (M18, K39, K40) as inputs. `DayStatusResolver` still takes no step value (STP-19) | [I] |
| LGX-11 | **Ledger data mapping (AUD-C9).** Each of the 34 rows below is either mapped to the Part 1 register rows that carry its persisted state, or marked stateless with the evidence. The phase table of section 15 and Part 3 section 17 say *when* a row is built; this table says *what data* it owns | [I] |
| LGX-12 | **Wording (AUD-C10).** "One historical migration" (D24) means the single global Authority Transfer baseline import. P10b recovery, STANDARD, POST_CUTOFF_ADOPT, route re-attach, repair and undo are add-only, per-item, owner-approved processes that never touch a Native-modified row; none is a second transfer | [I] |
| LGX-13 | **Triggers (AUD-C10).** S-TRIG also proves that the provenance triggers survive (a) `MigrationTestHelper` from v1 to current, (b) the restore file swap (staged database to live), and (c) restore of a `VACUUM INTO` snapshot (`T-LGX-06`) | [I] |

**LGX-11 table: persisted Legacy state per ledger row.**

| Row | Persisted state and evidence | Register rows |
|---|---|---|
| L1 Today | Derived. Only UI state `axHomeMore` (`ui/home.js:10,55,66`) | AL20 |
| L2 Readiness | Prefs; reads steps | K01, K29, K36, K37, K38, M16, M17; inputs K39, K40 (LGX-10) |
| L3 Plan and day view | Plan JSON, progress, schedule map, edits | M03, M05, M06, M07, M08, M22; `coach` AL19 |
| L4 Plan generator, onboarding | Profile, `gen`; onboarding draft and skip keys | M02, M04, AL11 |
| L5 Plan builder | Writes into the plan JSON only (`core/sheets-views.js:34-36`, then `setPlan`, `save`); no separate store | M03 |
| L6 Smart Week | Plan-level `coach` `{log, owned, last.undo}` (`features/coach.js:15`) not exported; effects in `schedMap` and `workoutEdits` exported | AL19 (new); M07, M08 |
| L7 Strength session and progression | Ticks, set log, weights, rep log; hands-free writes `setLog` too | M05, M12, M13, M14, K31, K32, K33 |
| L8 Timers | Settings only; live timer state is in memory | K02, K03 |
| L9 Hands-free player | Writes `setLog` only (`features/handsfree.js`, census) | K32; voice choice AL04 |
| L10 Exercise library | Static data; picture toggle | K06 |
| L11 Online library | IndexedDB `aryafit-lib` | AL08 |
| L12 Swap | `plan.swaps` (`features/swap.js:7`), not in backup v2 | M22, AL01 |
| L13 GPS run tracking | Prefs; live run keys `aryaRun1`, `aryaLast1` | K04, K11, K12, K17, K24, K26, K27; AL02 |
| L14 Run summary, PRs, route, GPX | Summaries, routes | M09, M10, M11, K30 |
| L15 All-day steps | `prefs.ds`; native `arya_steps` | K39, K40, K08; AL03 |
| L16 Progress, history | Derived from the rows above | M21, K34, K35 |
| L17 Body map and heat | Soreness; body-map mode | K29; UK02 |
| L18 Weekly review | **Stateless**: `features/weekly.js` has no `PR`, plan or storage write [S census]; reads `PR.ds` | K39 as input |
| L19 Streaks and goals | Goals in prefs; streak derived | K24, K40 |
| L20 Backup export and import | Backup markers | UK03 (`lbk`), UK01 (`bkz`) per the Part 1 register |
| L21 File sync | `arya_sync`; `axSync` | AL06, AL13 |
| L22 Storage safety | Safety copies and schema field | AL17 (`aryaApp2.bak`, `.bakts`, `.premig`, `.bad`, `.preimport`); M01 |
| L23 Notifications and nudges | Prefs | K08, K09, K15, K28 |
| L24 Widgets | `arya_widget` | AL05, K09 |
| L25 Voice cues | Pref and `arya_voice` | K10, AL04 |
| L26 App icon picker | localStorage `axIcon`, `axIconMatch` (`features/appicon.js`) | AL07 (amended) |
| L27 Run weather | `axWx` | AL09 |
| L28 Settings, glass, lite, skins | Prefs and `axLite`, `axLiteAuto` | K13, K14, K16, K18 to K23, K25; UK07 to UK09; AL12, AL15 |
| L29 Help layer | `axTips`; eligibility uses `born` | AL10; UK04, UK05, UK06 |
| L30 Loading gate | **Stateless**: no `PR`, plan or storage write in the boot-gate code [S census: `index.html` writes only `aryaApp2`, `axLite` reads; `core/lifecycle.js` reads `aryaRun1`, `aryaLast1`] | none |
| L31 Offline and PWA | Service-worker cache of the app shell (`web/sw.js`, `caches.open`), code not user data | none (cache only) |
| L32 Android shell | **Stateless** for user data (`core/native-ui.js`, census: no writes) | none |
| L33 Motion | Reduce-motion and FX prefs | K21, K23 |
| L34 Build and CI tooling | Not data | none |

Rows whose register IDs above are new (UK07 to UK09, AL19 to AL21) are proposals to Part 1; the census, not this table, is the evidence, and the table is regenerated by `legacy-census-diff` (LGX-02).

**Tests (proposed, none run).** `T-LGX-01` census coverage: every written key and storage key is in the registry or allow-list. `T-LGX-02` two-distinct-export idempotency: the second export (fixture pair F13) has runs appended, `rsum` shifted past 10 entries, the rep window shifted, a reschedule and a deleted run; the second import adds only genuinely new items, with zero duplicates and zero overwrites. `T-LGX-03` route pairing fixtures: route without summary, summary without route, more than 10 runs in a day, a run under 5 points, two runs in a day. `T-LGX-04` plan-key fixtures: empty, colliding and case-differing IDs; Legacy's constant `p0` behaviour reproduced as the oracle, Native keys distinct. `T-LGX-05` imported routes flagged `legacy_decimated`; no 520-point detector exists. `T-LGX-06` trigger survival (LGX-13). `T-LGX-07` readiness and weekly parity with steps at `ORACLE_TODAY`. `T-LGX-08` late-export classification: `undatable_late` is never auto-imported. `T-LGX-09` schema registry: `setting.key` unique and UUIDv5; `import_meta` in the registry and the export. `T-LGX-10` stale-document grep (LGX-01).

---

## 13. Quality assurance

**Objective.** Say what is tested, where, by whom, and what counts as evidence. **Why.** Much of AERUNO depends on the phone: location, step counting, permissions, background limits. CI cannot prove those, and a test that has not run proves nothing. **Unblocks.** Every stage gate (section 16). **Needed by.** The test stack (S4) before P1 closes; the step and GPS device protocols before P6, P7 and SG-AT.

### 13.1 Requirements

| ID | Requirement | Status |
|---|---|---|
| QA-01 | No artificial workout or run quotas. Use synthetic fixtures, GPX replay and controlled interruption tests. Normal real-world use is supplementary evidence only | [O] |
| QA-02 | [S] is used only for a test that was actually run, and the result is logged. A test that exists but has not run is not [S] | [O] (evidence rule) |
| QA-03 | Tests are deterministic: time, zone, sensors, Health Connect and location come from injected fakes | [I] |
| QA-04 | A test that needs a real device is labelled `device-required` and stays [U] until a result is logged | [I] |
| QA-05 | Each device result is PASS, FAIL or INCONCLUSIVE. INCONCLUSIVE means the ground truth was unreliable or the condition was not reproduced; it is repeated, not counted as a pass (V11 I9) | [I] |
| QA-06 | A failing test blocks the gate it belongs to. A waiver needs the owner's recorded decision | [I] |
| QA-07 | Every ledger row in scope at SG-R1C has at least one test or a named device protocol | [I] |
| QA-08 | A flaky test counts as failing until fixed. No retries to turn red into green | [I] |
| QA-09 | No real export or real route enters a public repository (P1 MIG-07). Fixtures are synthetic; the redacted real fixture stays private | [O] by D23/D24 intent, [I] |
| QA-10 | Each device run writes a log entry in `docs/log/` with: date, device model, Android version and patch, SDK extension, Health Connect version, build, procedure ID, ground truth, result, classification, attachments | [I] |
| QA-11 | A test that uninstalls, clears data or restores over the primary store runs only while the primary store holds no AUTHORITATIVE data; the harness refuses otherwise (BKX-09, `T-BKX-09`) | [I] |
| QA-12 | Counts that appear in plan prose or gate text (registry rows, tasks, tests, graph nodes) are generated by a script from the source tables and printed in the gate report; they are never typed by hand | [I] |

### 13.2 Layers, commands and CI jobs

The repository has no Gradle wrapper and no tests today [V V12P section 3]; CI installs Gradle. Commands below are proposals until P0.2 and P0.9 land them.

| Layer | What | Where it runs | Proposed command | CI job |
|---|---|---|---|---|
| Domain unit | Pure Kotlin: calendar, day status, progress, step policy, importer, authority classifier | CI | `./gradlew :domain:test` | `unit` |
| App unit | Repositories, view models, Room with in-memory database, export registry | CI | `./gradlew :app:testDebugUnitTest` | `unit` |
| Lint and guards | Android lint; `deprecated-fit-guard`; export completeness; permission list per job | CI | `./gradlew :app:lintDebug`; scripts under `tools/` | `unit`, `export-completeness`, `deprecated-fit-guard` |
| Oracle diff | Legacy engines produce goldens; Kotlin compares (P1 8.4) | CI | `node tools/oracle/run.js` then `./gradlew :domain:test` | `oracle-diff` |
| Legacy census | AST census of persisted-state writers and storage keys against the registry (LGX-02) | CI | `node tools/census/legacy_census.mjs --check` | `legacy-census-diff` |
| Instrumented | Room migrations, restore protocol, WorkManager helpers, Health Connect permission flow on an emulator image that has Health Connect | Emulator (API 31, 34, 36) [U infrastructure] | `./gradlew :app:connectedDebugAndroidTest` | `connected` (optional) |
| Device protocols | Steps, GPS, lifecycle, battery, backup | Owner phone (Android 16, V11 I8) | manual, logged (QA-10) | none |
| Real-use evidence | Normal days of use | Owner phone | none | none (supplementary) |

### 13.3 Step accuracy: device protocols (R2)

**What is and is not being tested.** Two things are separated, as in V11 F8. **Accounting** (does AERUNO store exactly what its source reported?) is tested for exactness. **Sensor and platform accuracy** (does the source match what the person really walked?) is **characterised, not graded**: AERUNO promises no accuracy (12.2.12). Candidate tolerances from V11 (median error 5%, worst 10%) are reported against, not guaranteed.

**Common method.** Tally counter or video as ground truth where a count is needed; the device in the same carry position for each repeat; for sensor candidates a diagnostic shadow reading (STP-15) kept in a spike build, never in `steps_day`; times from the phone clock with automatic time on. Spike builds use `<PROD>.spike` (IDN-05). All results are [U] until logged.

| ID | Topic (R2) | Procedure | Ground truth | Pass, or what is characterised | Maps to |
|---|---|---|---|---|---|
| T-STP-D01 | Availability and grant (S2h) | On the owner phone, in a spike build: record `SDK_INT`, `SdkExtensions.getExtensionVersion(34)`, `getSdkStatus`, Health Connect version; request `READ_STEPS` from the sideloaded build; walk 100 steps; read `aggregate()` | Tally; the Health Connect app's own screen | PASS if the grant can be obtained and `aggregate()` is non-null after walking. Records whether on-device counting is available | U-STP-01 to 03 |
| T-STP-D02 | **Normal walking** | 5 runs of 100 and 5 of 500 steps, steady pace, phone in a trouser pocket; repeat with the phone in the hand | Tally counter | Accounting: AERUNO stored total minus the source's `aggregate()` is exactly 0. Characterised: error of Health Connect and of the sensor shadow against the tally (median, worst) | S2-01 |
| T-STP-D03 | **Phone movement without walking** | (a) hold and shake the phone 60 s, three times; (b) ride in a car as passenger, phone on the seat, 10 min, three times; (c) bus or train 10 min; (d) seated typing with the phone in a bag 30 min; (e) push a trolley 100 m | No walking steps happened | Accounting exact. Characterised: steps counted per scenario by Health Connect and by the sensor shadow (false positives per minute); no pass or fail on accuracy | S2-13 (new), S2-03 |
| T-STP-D04 | **Screen-off tracking** | 100 steps; lock the screen and leave the phone 8 h with AERUNO closed; 100 steps. Repeat with the phone on the desk and in a pocket | Tally of 200 | Accounting exact. For a snapshot fallback (option C): PASS only if its total includes the steps taken while AERUNO had no listener (tests the premise in 12.2.3). Health Connect: characterised against the tally | S2-02 |
| T-STP-D05 | **Background operation** | 100 steps each under: app swiped from recents; `adb shell am force-stop`; battery saver on; Doze forced (`adb shell dumpsys deviceidle force-idle`); app never opened until evening. If OD-05 is yes: a Health Connect background read every hour | Tally | Accounting exact on reopening. Characterised: missed or late steps per condition | S2-07, S2-08 |
| T-STP-D06 | **Device restart** | 3 controlled restarts (`adb reboot`) and 3 uncontrolled (power-off hold) with steps before and after each; include a case where more steps are walked after the restart than the counter held before it | Tally | No negative, duplicated or lost day; Health Connect continues; for a sensor path the restart is detected by boot count (U03 on device) | S2-09 |
| T-STP-D07 | **Permission changes** | Never asked, grant, revoke in Health Connect settings mid-day, re-grant, deny twice; for a sensor fallback `ACTIVITY_RECOGNITION` grant and revoke | State table 12.2.10 | Each state and message as specified; no crash; no 0 written; the day freezes `partial` on revocation | R2 permissions |
| T-STP-D08 | Unavailable or update-required Health Connect | Producible only on a device with Android 13 or lower and no Health Connect app, or an API 33 emulator | State table 12.2.10 | State and message as specified. On Android 14 and up the framework module cannot be removed, so this is [U] on the owner phone | U-STP-09 |
| T-STP-D09 | **Duplicate data sources** | Install a second writer (a spike-only app with `WRITE_STEPS`, its own ID) that writes overlapping steps; read `aggregate()`; reorder app priority in Health Connect settings; read again | Known written values | `aggregate()` is the deduplicated total, not the sum; AERUNO stores the aggregate; after reordering the total follows the priority | U-STP-04 |
| T-STP-D10 | Never-sum on device | Sensor shadow and Health Connect on together for 3 days | Both readings | `steps_day` holds only the Health Connect value; the shadow never reaches `steps_day` | STP-05, STP-17 |
| T-STP-D11 | **Daily reset and time zone** | Idle across midnight for 5 nights; walk across midnight (start 23:55, end 00:05); change the device zone by +3 h and back; set a zone with a DST change day | Tally and clock | No duplicated or lost steps; each day keeps its `tz_id`; range bounds as STP-11. Characterised: attribution error near midnight in seconds | S2-04, S2-05, S2-10 |
| T-STP-D12 | Missing data | Clear step data in Health Connect; a day with the phone left at home | State table 12.2.10 | `no_data` shown, not 0; finalised days unchanged | U-STP-12 |
| T-STP-D13 | Battery | 24 h each: Health Connect only; each fallback candidate that exists; normal use; read `dumpsys batterystats` | Battery statistics | Characterised. A fallback qualifies only if its cost is acceptable to the owner (V11: C at most A) | S2-12 |
| T-STP-D14 | Timestamps and latency | Compare source timestamps with wall time during walks | Clock | Characterised: delivery delay; end-of-record time against the real stop | S2-11 |
| T-STP-D15 | Recording API on mobile (S2r) | Only if OD-03 allows the spike: `subscribe`, `readData`, reboot, permission revoke, 10-day window | Tally | Per the decision rule in 12.2.8. [U] | U-STP-10 |
| T-STP-D16 | Android 12 and 13 compatibility | D01 to D08 subset on a real device if one exists; otherwise emulator lifecycle only | As above | Result or "not testable" recorded | OD-10 |
| T-STP-D17 | AT arming rehearsal | Production build: grant, run the extended ATC-11 check, run a REHEARSAL-mode transfer (ATX-03, AUD-D2) with the cutoff at the next midnight | Cutoff time | The check passes; the first Native day is stored from Health Connect; a deliberately late arming stores `partial` | P1 ATC-11, 12.2.11 |
| T-STP-D18 | **AT-day retroactive read (AUD-D1)** | On the production build grant `READ_STEPS` at least 24 h before a REHEARSAL-mode transfer; walk before and after midnight; on the transfer day read `aggregate()` over `[local midnight, now]` | Tally and clock | Characterised: the read includes the early-hours steps, the stored day C equals the aggregate, and whether on-device counting had recorded those hours | U-STP-15, STP-23 |
| T-STP-D19 | **Late arming (AUD-D1)** | Revoke and re-grant `READ_STEPS` shortly before a REHEARSAL-mode transfer so that `armed_at_utc` falls after the cutoff | Clock | Day C stored `partial`; the uncovered interval equals `[cutoff, armed_at_utc)` and the wizard shows it | STP-25 |

**Owner time (planning).** D04 needs 8 idle hours; D11 needs 5 nights; D13 needs 24 h per path. The S2 series therefore takes at least 7 calendar days of the owner's phone [I]. It runs in parallel with P1 to P5 (section 14) and blocks only P7.

**Not promised.** Perfect accuracy; agreement between Health Connect and the raw sensor; identical results on other phones; behaviour on Android 12 and 13 without a device.

### 13.4 The other QA areas (carried forward)

| Area | Source | Notes |
|---|---|---|
| Settings, provenance, Authority Transfer, migration, backup | P1: `T-SET-01..08`, `T-PRV-01..09`, `T-ATR-01..08`, `T-MIG-01..10`, `T-BAK-A1..A11`, `T-BAK-B1..B8` | All proposed. The owner-run RF1 parity (`T-MIG-09`) and the independent restore tests are device-required |
| GPS and recovery | 12.1: `T-GPS-01..11` and spike S3 (V11 I2) | T1 to T4; spool and active-run block (GPS-09 to GPS-14) |
| Identity, CI | 10 and 11: `T-IDN-01..06`, `T-CI-01..11`, `T-CI-ENV-01..03` | CI plus owner checks |
| Authority Transfer execution, backup validity, Legacy contracts | 12.3 to 12.5: `T-ATX-01..11`, `T-BKX-01..10`, `T-LGX-01..10`, `T-LEG-D01..D02` | All proposed. `T-LEG-D01..D02` are owner-run and device-required; the others run in CI or instrumented tests |
| Lifecycle | V11 I4 (rotation, process death, kill and restore, language change, split-screen) | Emulators API 31, 34, 36 plus the owner phone |
| Performance, accessibility, upgrade | V11 I6 and I7 (budgets, TalkBack, large font, contrast, reduce motion); upgrade test: install a new build over the previous one with the same key, with a Room migration test | Thresholds unchanged from V11 [I] |
| Device matrix | V11 I8: the owner phone (Android 16) is the reference; other devices and API levels are compatibility notes, not gates | Android 12 and 13 stay "device-unverified" (OD-10) |
| Toolchain | V11 I10: first runs of Gradle 9.5.0, AGP 8.13.2, Kotlin 2.3.0, Compose BOM 2026.05.00 with the test stack and the Health Connect library (U-STP-14) | P0.2 |

### 13.5 Acceptance for this section

A logged result (QA-10) exists for every protocol a gate names; `unit` is green on every push; the list of `device-required` items still [U] is printed in each gate report. **Evidence.** `docs/log/` entries, CI run URLs, attachments. **Risks.** Owner time for S2 and S3; no Android 13 device; emulators lack a step counter. **Rollback.** A protocol can be re-run with a new log entry; no result is edited after the fact.

---

## 14. Dependency graph and critical path

**Objective.** Rebuild the whole dependency graph from the owner's decisions, show the critical path to Authority Transfer and beyond, and show what moved from v1.1 and why. **Why.** The v1.1 order put the data move (P10) after most features and had no place for provenance, backup, the Authority Transfer wizard or step sources. D24 requires that history needed for correct derived values arrive before AT. Numbering is preserved where the structure was sound; sequencing is not preserved for the sake of numbering. **Unblocks.** The phase and task detail in section 15 and the gates in section 16.

### 14.1 The graph

Nodes are phases, spikes, owner decisions and gates. An edge "A needs B" means A cannot close until B has. The ASCII diagram below predates the audit corrections and omits SDR (between P1 and P3), P3.12 and the S-REAL timing; **the table is authoritative** (AUD-F1, AUD-F2).

| Node | Needs | Notes |
|---|---|---|
| P0 Engineering baseline | none | Includes the pipeline split (section 11), spike builds and the Legacy census (P0.11) |
| **SG-PRE** | P0 | Stage gate: disposable pre-AT builds |
| S4 test stack | P0 | Closes inside P0.2 and P3 |
| S1 glass and blur spike | P0 | V11 S1, inside P2a |
| S2, S2h steps spikes | P0 | S2 sensor candidates, S2h Health Connect (13.3). Owner time of at least 7 days; run in parallel |
| S3 GPS and run recovery spike | P0 | V11 S3 |
| S3-core | P0 | First measurement of the spool write cost (part of S3; AUD-F1) |
| S2h-core | P0 | `T-STP-D01` and `T-STP-D02` on the owner phone (part of S2h; AUD-F1) |
| SDR schema decision record (P3.11) | P1, S3-core, S2h-core | Fixes the stable import identities, the steps and arming fields, the spool format, `at_attempt` and `at_post_commit`, the attribution fields and the `setting` and `import_meta` shapes before the first schema. It needs the first measurements, not the whole S2 and S3 series (AUD-F1) |
| S5 navigation and predictive back spike | P0 | V11 S5 |
| P1 Domain core | P0 (P1.8 and P1.9 also need P0.11) | Calendar, day status, settings registry, importer pure functions, authority classifier and AT state machine (P1.13), export format, steps domain |
| P2a Shell and visual foundation | P0, S1 | |
| P2b Plan tracer | P1, P2a | |
| P3 Persistence and data foundation | P1, S4, SDR | Room with provenance, snapshots (A1), export writer and reader, completeness guard. **P3.1 and P3.3 also need the SDR (P3.11).** P3.12 (S-REAL parser-only dry run) needs RF1 from the owner |
| G-ID, G-KEY | none (owner) | Package name and key custody |
| P4 Plan slice | P2b, P3, S5 | Includes the first importer (REHEARSAL) |
| P4.8 Production identity in use | P4, G-ID, G-KEY | Before any real data (IDN-01) |
| P5 Workout session | P3, P4 | |
| P6 Running | P2a, P3, S3 | Independent of P5 |
| P7d Steps data layer | P1, P3, S2h | Sources, policy, `steps_day`, permissions |
| OD-03 Step fallback decision | S2, S2h | Owner decision; evidence-gated |
| P7t Today screen | P4, P5, P6, P7d | |
| P8 Progress and history | P5, P6, P7d | |
| P9 Profile, settings, onboarding, engines | P1, P2a, P3, P4, P7d | Engine ports need only P1 and the oracle and can start early; only P9.9 (steps settings UI) needs P7d (P7.3) |
| S-REAL, S-RECOV | P3, P0 | Part 1 spikes on the redacted export and Legacy storage. S-REAL's parser-only dry run is P3.12 (needs P3.7 and the owner's RF1); S-RECOV's scope is LGX-04 (AUD-C3, AUD-F2) |
| P10a-core (P10a.1 to P10a.7) | P3, P5, P6, P7t, P8, P9, P4.8, S-RECOV, P3.12 | Importer, oracle harness, fixtures and RF1 tooling, loss disclosure, AT wizard, undo and repair, restore protocol |
| **SG-BETA** | SG-PRE, P10a-core, P4.8, P7t, P8, P9 | Stage gate: Beta readiness, including a rehearsal on the production build |
| P10a-final (P10a.8 to P10a.12) | SG-BETA, S-REAL, usage-inventory pass (G-USE), S-RECOV | Layer B, independent restore evidence, usage inventory closed, final REHEARSAL-mode transfer with RF1, Legacy shutdown checklist and positive control |
| G-DISP, G-USE, G-PRIV | S-RECOV and S-REAL (G-DISP); P4 (G-USE); none (G-PRIV) | Owner decisions and the usage inventory |
| **SG-AT** | P10a-final, G-DISP, G-PRIV, OD-12 recorded (or the scheduled-export deferral recorded) | Stage gate (section 16); G-USE is closed inside P10a.10 |
| G-AT | SG-AT | Owner decision with the cutoff date |
| **PAT** Authority Transfer (owner event) | G-AT | P1 section 7 as amended by 12.3 (ATX-08); PAT.0 can run days earlier |
| P10b Post-AT add-only supplements | PAT | P1 8.5 |
| SG-NB | PAT, P10b | Post-AT Native-only Beta |
| P11 Optional extras | SG-NB | Ledger LATER rows the owner chooses (D7) |
| P12 Hardening and Release 1 candidate | SG-NB, P11 | |
| SG-R1C, SG-CUT, SG-RET | P12; SG-R1C; SG-CUT | Release 1 candidate, cutover acceptance, Legacy retirement (D25) |

```
P0 ─┬─ S1 ── P2a ─┐
    ├─ S4 ──┐     ├─ P2b ──┐
    ├─ S3 ──┼─ P6 │        │
    ├─ S2/S2h ─ P7d        │
    └─ P1 ──┬──────────────┴─ P3 ── P4 ── P4.8 (needs G-ID, G-KEY)
            │                       ├─ P5 ──┐
            │                       ├─ P6   ├─ P7t ── P8 ──┐
            └─ P9 (engines early; P9.9 needs P7d) │              │
                                  P7d ──────┘              ▼
                               P10a-core ◄── S-RECOV
                                      │
                                  SG-BETA (also needs SG-PRE)
                                      │
                               P10a-final ◄── S-REAL
                                      │
                       SG-AT ◄── G-DISP, G-PRIV
                          │
                    G-AT ─ PAT ─ P10b ─ SG-NB ─ P11 ─ P12 ─ SG-R1C ─ SG-CUT ─ SG-RET
```

### 14.2 Checks

- **Acyclic.** A script that parses the node table of 14.1 (**44 nodes**: the 41 of the draft plus S3-core, S2h-core and SDR) and runs a topological sort found no cycle, and a second pass over the task tables of section 15 (**145 tasks**: the 137 of the draft plus P0.11, P1.13, P3.11, P3.12, P9.12, P10a.12, PAT.0 and PAT.5) found every `Needs` reference resolving to a defined task and no cycle [S: Python 3, run 6 Dec 2026 on this file; the script is part of the correction pass, not of the repository]. The same check is repeated at integration against the final task table.
- **Critical path (unweighted, by dependency depth) [S: same script].** To SG-BETA: 9 nodes (P0, S1, P2a, P2b, P4, P5, P7t, P10a-core, SG-BETA). To SG-AT: 11 nodes (the same chain, then P10a-final, SG-AT). To Legacy retirement: 20 nodes (the same chain, then G-AT, PAT, P10b, SG-NB, P11, P12, SG-R1C, SG-CUT, SG-RET). The depths equal the draft's. P3 now needs the SDR, and its depth (4) ties P2b's depth into P4, so the schema decision record can become the longest branch if S3-core or S2h-core slip; they need only P0 and should start in P0.
- **Weights are not estimated here.** The unweighted path ranks dependency depth only. Three heavier branches run beside it and can become the real critical path: the engine ports in P9 (plangen, level, retest, Smart Week, readiness, streak, loads), which need only P1 and the oracle and should start as soon as P1 closes; the step spikes S2 and S2h, which need at least 7 days of the owner's phone; and the owner's own long poles below. Effort estimates belong to the milestone plan (section 16).

### 14.3 Owner-side long poles

| Item | Why it is long | Needed by |
|---|---|---|
| G-ID and G-KEY decisions, key generation, two offline copies | Waiting on the owner; a computer is needed once | P4.8 |
| S2, S2h device series | 8 idle hours, 5 nights, 24 h battery runs | P7d |
| S3 GPS and recovery protocol | Walks and controlled kills | P6 |
| Usage inventory against all 34 ledger rows (G-USE) | The owner has to go through each row | SG-AT |
| Disposition approvals for all K, UK and AL rows (70 at the 6 Dec census, G-DISP) | Reading and agreeing item by item | SG-AT |
| Redacted real export and its parity run (RF1) | Owner PC or phone, private storage | SG-AT |
| REHEARSAL-mode transfer, then the real AT | Two sessions; the real one on a morning with no Legacy activity (ATX-06a) | PAT |
| Observation period, ledger closure | Real use over time (D25) | SG-CUT, SG-RET |

### 14.4 What moved from v1.1, and why

| Change | Reason |
|---|---|
| P10 split into P10a (before AT) and P10b (after AT) | Owner requirement D24 |
| Provenance, deterministic IDs, snapshots, export format and the completeness guard moved into P1 and P3 | The first importer already needs them (P1 sections 5 to 6) |
| Settings registry, importer pure functions, authority classifier and steps domain added to P1 | Pure logic with golden tests, before any Android code depends on it |
| Production identity (P4.8) before any real data, with G-ID and G-KEY as explicit nodes | IDN-01 |
| Pipeline split, Environment check and `deprecated-fit-guard` moved to P0 | Safe ZIP updates from the first day (section 11) |
| P7 split into a data layer (P7d) and the Today screen (P7t); new spike S2h and decision OD-03 | Health Connect is the preferred source [OR]; fallback is evidence-gated |
| Engine ports (P9) allowed to start after P1 | They are needed for history parity before AT |
| P8 (progress and history) before P10a | History-dependent screens must be correct before AT |
| AT wizard, undo, repair and the restore protocol inside P10a; scheduled export (A3) in P9; Layer B in P10a (not P12) | They are AT preconditions (P1 section 7.4, ATC-09; P1 section 9 "Layer B before SG-AT"). P1's hand-off block listed Layer B under P12; this corrects it |
| SG-PRE and SG-BETA placed inside the chain; P10a split into core and final in the graph | SG-BETA needs the transfer tooling and a rehearsal, so it falls after P10a.1 to P10a.7 and before the final rehearsal |
| Stages: seven gates replace the single "beta" and "release" milestones | Owner requirement; section 16 |
| Authority Transfer execution contract (12.3), P1.13, PAT.0 and PAT.5 | Audit findings AUD-D1 to AUD-D7: step baseline before the commit, rehearsal that cannot commit, ordered cutoff, post-commit recovery, late records and Legacy services |
| Schema decision record P3.11 and the spike cores S3-core and S2h-core | AUD-F1: steps, GPS spool and identities are fixed before the first schema |
| P0.11 census, P3.12 S-REAL parser dry run, fixture pair F13 | AUD-C4, AUD-C6, AUD-F2: census and two-export test precede the importer |
| P9.12 privacy gate and the BKX contract | AUD-E1, AUD-E2: no scheduled export before the policy; validity independent of file names |
| P10a.12, explicit Layer B conditions in SG-AT-06, QA-11 | AUD-D6, AUD-F5, AUD-F6 |

---

## 15. Phases and tasks (P0–P12, with P10a, PAT and P10b)

**Objective.** Give every phase and task an unambiguous scope, order, check and exit. **Why.** The roadmap is the contract between the plan and the work. **Unblocks.** Each phase unblocks what section 14 shows; each stage gate (section 16) is built from phase exits.

**Conventions.**
- **Task IDs** are stable: `P<phase>.<n>`; `P10a.n`, `P10b.n`; `PAT.n` for the owner-run transfer. Renumbering is forbidden after freeze; a retired task keeps its ID.
- **Paths.** `D/` = `domain/src/main/kotlin/com/aeruno/domain/` and `A/` = `app/src/main/java/com/aeruno/nativeprototype/` (the existing app path [V]). Test folders: `domain/src/test/`, `app/src/test/`, `app/src/androidTest/`, `app/src/spike/`. All paths are **proposed** unless they already exist [V].
- **Task table columns.** Needs (prerequisites) · Steps in order, with paths · Tests, commands, owner device checks · Acceptance (measurable) and evidence.
- **Task Definition of Done (applies to every task).** Acceptance met; tests green in CI, or the device result logged (QA-10); evidence in `docs/log/`; no [U] the task was meant to settle left unlogged; no approved decision changed.
- **Phase blocks** state: objective, why, prerequisites, unblocks, ledger rows, contracts, tests and CI jobs, owner device checks, acceptance, evidence, risks and rollback, Definition of Done, and what blocks the next phase.
- **Decision tags** as in the front matter. A task never resolves an [OPEN] decision; it names the decision it waits for.

### P0. Engineering baseline and gates

- **Objective.** A trustworthy repository, pipeline and test stack before feature code. **Why.** Everything later depends on safe updates, tests and facts about the real repository. **Prerequisites.** None. **Unblocks.** P1 to P3 and every spike. **Ledger rows.** L34 (build and CI tooling), L32 (Android shell, partly).
- **Contracts.** Build types `debug`, `spike`, `release` (IDN-05); trust zones (11.2); module graph per V12P section 4.
- **Tests and CI.** `unit` (new), `legacy-census-diff` (new), `build.yml` assertions, `T-CI-01..11`, `T-CI-ENV-01..03`, `T-IDN-01`.
- **Owner device checks.** N04 blur check (P0.7); Environment approval click (P0.9).
- **Acceptance.** `unit` green on a trivial test; preflight and apply split working on a crafted ZIP set; Environment check recorded; spike APK installs beside the prototype; `docs/CURRENT_STATE.md` written.
- **Evidence.** CI run URLs; `docs/log/` entries. **Risks and rollback.** Pipeline change locks the owner out of updates; the old single-job workflow stays pasteable (11.7). **Definition of Done.** All P0 tasks done.
- **Blocks the next phase until.** P0.2, P0.3, P0.4 are done (P1 may start on P0.3). P0.9 and P0.10 can finish during P1 but must finish before P3. P0.11 must finish before P1.8 and P1.9 start (AUD-F2).

| ID | Task | Needs | Steps and paths | Tests, commands, device | Acceptance and evidence |
|---|---|---|---|---|---|
| P0.1 | Snapshot diff and repository facts | Owner gives `git rev-parse HEAD` of the default branch, or a fresh ZIP | Compare with commit `f96535a1d9c10e1f6a95aa979db76d7d0804e8bf`; record visibility, default branch, plan, secret-scanning availability, whether `ARYA_PAT` exists; write `docs/CURRENT_STATE.md` | none | Identical, or a list of changed paths; V12P section 3 [U] items closed or restated |
| P0.2 | Test stack and toolchain (S4) | P0.1 | Add test dependencies in `gradle/libs.versions.toml` (JUnit, coroutines-test; Turbine, Robolectric and Konsist only if justified [U]); first run of Gradle 9.5.0, AGP 8.13.2, Kotlin 2.3.0, Compose BOM 2026.05.00; compile-only `androidx.health.connect:connect-client` 1.1.0 or a newer stable; add job `unit` | `./gradlew :app:testDebugUnitTest` on a trivial test | Green; U-STP-14 settled; versions pinned; log entry |
| P0.3 | `:domain` module | P0.2 | `domain/build.gradle.kts` (Kotlin JVM); `include(":domain")` in `settings.gradle.kts`; a build check that rejects any Android import | `./gradlew :domain:test` | Builds; zero Android imports |
| P0.4 | Pipeline split and ID assertions | P0.2 | Write `tools/update/preflight.py` and `tools/update/apply.py`; workflows for Zones 1 and 2 (owner pastes `.github/workflows/*.yml`); per-build-type package assertions; build types with placeholder IDs until OD-01; `DELETE.txt` if OD-07 is yes; ZIP caps; concurrency group; triggers restricted to `main` and the protected-path list enforced in both zones (CI-17); BUILD-AFFECTING labelling and dependency verification metadata (CI-19) | `T-CI-01..05`, `T-CI-09..11`, `T-IDN-01` | All pass on a throwaway branch; criteria in 11.7 |
| P0.5 | Spike builds | P0.2 | `spike` build type; `app/src/spike/` with a Health Connect diagnostic screen (D01), a sensor shadow reader, a GPS harness for S3; a separate module `spikewriter/` with its own ID and `WRITE_STEPS` for D09; CI check that the release APK has no spike code | `./gradlew :app:assembleSpike`; `T-IDN-01` | Spike APK installs beside the prototype; release has no spike code |
| P0.6 | Documentation fixes | P0.1 | Supersede, with dated notes, every rule that conflicts with D23 to D26 (LGX-01): `AGENTS.md` Part 2 sections 3.3, 3.4, 3.5; `START_HERE.md` (temporary app ID); `AERUNO_HANDOFF/IMPLEMENTATION_PATH_A_PLAN_2026-11-23.md:81` (DataStore for settings); the matching lines of `AERUNO_HANDOFF/ARCHITECTURE_DECISIONS.md`; the other stale items in V12P section 3; `docs/VERSIONS.md`; create `docs/ENGINEERING_DECISION_LOG.md` | review; `T-LGX-10` | The listed rules are superseded; the grep test finds none outside `historical/`; log exists |
| P0.7 | N04 owner check (carried from V11 P0.7) | prototype APK | Owner runs the N04 blur test on the phone and records GO or NO-GO | owner device | Decision recorded in `docs/log/` |
| P0.8 | Ledger and evidence templates | P0.1 | Create `AERUNO_HANDOFF/FEATURE_LEDGER.md` (34 rows, v1.2 form, section 17), `docs/log/_TEMPLATE.md` with the QA-10 fields | none | 34 rows present; template used by the first log |
| P0.9 | Gradle wrapper and Environment verification | P0.4 | Add `gradlew` and `gradle/wrapper/`; create environment `production-signing`; run `T-CI-ENV-01..03` (owner approves once) | the three tests | Outcome recorded; OD-08 can be decided |
| P0.10 | Guards | P0.4 | `tools/ci/deprecated_fit_guard.py`, `tools/ci/job_permissions_check.py` (T-CI-08); keep the key-file guard | `T-CI-06`, `T-CI-08` | Guards fail on seeded violations |
| P0.11 | Legacy census and S-RECOV scope (AUD-C3, C4, C10) | P0.1, P0.2 | `tools/census/legacy_census.mjs` and the `legacy-census-diff` job (LGX-02); `docs/census/LEGACY_CENSUS.json`; pin one exact Node version (CI-18); write the S-RECOV scope note (LGX-04); record the register size (K, UK, AL) | `T-LGX-01` | Every written key and storage key is in the registry or a reviewed allow-list; counts are generated (QA-12); Node version recorded |

### P1. Domain core

- **Objective.** All rules that must be right independent of Android, as pure Kotlin with golden tests. **Why.** The most tested code in the project is the code that decides what the owner's data means. **Prerequisites.** P0.3. **Unblocks.** P2b, P3, P9 engines, everything that reads the day model, settings, import rules, authority or steps. **Ledger rows.** L3, L19, L15 (steps domain), L20, L22, L28.
- **Contracts.** The E12 day model (kept exactly: priority 1 closed `x=2`; 2 rest `x=1`, template or inserted; 3 completed run; 4 completed strength; 5 in progress; 6 ready; scheduled denominator excludes rest; concluded means scheduled and complete, or closed; closed stays in numerator and denominator; weeks are 7 programme-day indexes). Ports: `Clock`, `ZoneProvider`, repositories, `LocationSource`, `StepSource`. P1 sections 5 to 9 contracts for settings, IDs, classification, authority, export.
- **Tests and CI.** `./gradlew :domain:test` in `unit`; goldens from `tools/oracle/`. **Owner device checks.** None. **Acceptance.** E12 fixtures reproduce the approved numbers: 3 of 5 gives 15% (3/20), 4 of 5 completed strength 20% (4/20), a closed 4 of 5 day 20%, a manual rest 3 of 4 gives 16% (3/19); `MonthGrid` passes the cases in P1.6; every K row validator passes its boundary fixtures; ID vectors fixed. **Evidence.** CI run URLs; golden files. **Risks and rollback.** A wrong rule is fixed in one place and re-goldened; no UI depends on it yet. **Definition of Done.** P1.1 to P1.13 done. **Blocks the next phase until.** P1.1 to P1.4 for P2b; P1.8 to P1.11 and P1.13 for P3's provenance, settings and authority tasks.

| ID | Task | Needs | Steps and paths | Tests, commands | Acceptance and evidence |
|---|---|---|---|---|---|
| P1.1 | `ProgrammeCalendar` | P0.3 | `D/calendar/`: programme day index to date (`plan.start + i`, P1 A7), weeks of 7 indexes, inserted rest handling | goldens vs Legacy for 12 plan shapes | Equal to the oracle on F01 to F04 |
| P1.2 | `DayStatusResolver` (E12) | P1.1 | `D/progress/`: the six-level priority above | fixtures from the approved G01 status | The four approved percentages reproduce; `T-STP-U20` dependency test |
| P1.3 | `ProgressMetrics` and streak | P1.2 | `D/progress/`: percentage, days done, streak per Legacy `stats()` and `streakNow()` (P1 8.4), injected `Clock` | oracle parity T-MIG-02 (part) | Exact on F04 |
| P1.4 | Models and ports | P0.3 | `D/model/`, `D/ports/`: `Clock`, `ZoneProvider`, repository interfaces, `LocationSource`, `StepSource` | compile and fake tests | No Android import |
| P1.5 | `Reschedule` | P1.1 | `D/calendar/`: insert and move rest days, `schedMap` rules | goldens | Equal to Legacy on F03 |
| P1.6 | `MonthGrid` | P1.1 | `D/calendar/`: Sunday to Saturday grid, real months, 29 Feb 2028, all 7 start weekdays, mid-month start, month and year crossing, dates outside the programme, DST in three zones | unit | All cases pass |
| P1.7 | Golden generator skeleton | P0.2 | `tools/oracle/run.js` loads Legacy engines in a Node `vm`, writes `domain/src/test/resources/golden/` | `node tools/oracle/run.js` | Reproducible output; `oracle-diff` job |
| P1.8 | Settings registry | P1.4, P0.11 | `D/settings/`: `SettingDef`, the 16 typed keys, NS-01 to NS-08 (including NS-08 `backup.privacy.recorded`), DL keys including DL-15 (pending-document URIs), validators (P1 5.3 to 5.7) | `T-SET-01`, `T-SET-05` | Every K row validator tested at its boundaries |
| P1.9 | Importer pure functions | P1.4, P0.11 | `D/importer/`: `planKey`, UUIDv5 IDs, canonical form and hashing, item classifier (P1 6.3, 6.5), natural-key identities with no ordinals (LGX-05 to LGX-07), `setting` and `import_meta` identities (LGX-09) | `T-PRV-01` golden vectors, `T-LGX-04`, `T-LGX-09` | Vectors fixed and committed |
| P1.10 | Authority classifier | P1.1 | `D/authority/`: `CutoffClassifier`, no-split check with dry-run mode (ATX-07) and the clean-day rule that excludes step totals (ATX-06a), restore matrix with ID, certificate, lineage and WAL rules (P1 7.3, 7.7, ATX-17) | `T-ATR-01`, `T-ATR-02`, `T-ATR-05`, `T-ATX-09`, `T-ATX-11` | DST and midnight tables pass |
| P1.11 | Export format domain | P1.8, P1.9 | `D/exportfmt/`: manifest, DTOs, completeness registry, `formatVersion` readers (P1 9.3) | `T-SET-02`, `T-BAK-A4`, `T-BAK-A5` | Round-trip on fixtures |
| P1.12 | Steps domain | P1.4 | `D/steps/`: `StepSourcePolicy`, `StepSourceState`, `StepDayWriter` rules (replace-only, finalisation, write protection), sensor accounting by boot count and elapsed time, day ranges for any zone, arming ordering and AT-day policy (12.2.6, 12.2.7, STP-22 to STP-26) | `T-STP-U01..U23` | All 23 green |
| P1.13 | AT state machine and invariants (pure) | P1.10, P1.12 | `D/authority/AtStateMachine.kt`: `at_attempt` and `at_post_commit` models, forward-only transitions, INV-1 to INV-4, the rehearsal-mode flag, the post-commit task model, the attribution classifier (ATX-01 to ATX-12) | `T-ATX-01`, `T-ATX-02`, `T-ATX-07`, `T-STP-U21`, `T-STP-U22`, `T-LGX-08` | All green; no Android import |

### P2a. Shell and visual foundation

- **Objective.** The app shell, theme roles and visual components needed by every screen. **Why.** Design decisions already approved (Forest palette D9, G01) must be encoded once. **Prerequisites.** P0; S1 spike. **Unblocks.** P2b, P6, P9. **Ledger rows.** L28, L33, L30, L34.
- **Contracts.** Theme roles, Forest production palette, one test palette, FX levels (auto, full, lite, solid); navigation fixed (D11).
- **Tests and CI.** Compose UI tests; S1 harness; screenshot checks [U tool]. **Owner device checks.** S1 glass and blur on the owner phone. **Acceptance.** Components render on the owner phone at 60 fps in the S1 harness at the budget V11 I6 states [I]; fallback FX levels work. **Evidence.** Screenshots in `docs/log/`. **Risks and rollback.** Blur cost; fall back to `solid`. **Definition of Done.** P2a.1 to P2a.7 done. **Blocks the next phase until.** P2a.1 to P2a.3 for P2b.

| ID | Task | Needs | Steps and paths | Tests, device | Acceptance and evidence |
|---|---|---|---|---|---|
| P2a.1 | Theme roles and palettes | P0.3 | `A/ui/theme/`: roles, Forest, test palette | unit and preview | Both palettes switch by one flag |
| P2a.2 | `DisplayHero` | P2a.1 | `A/ui/components/` | Compose test | Matches G01 reference |
| P2a.3 | Glass and FX levels | S1 | `A/ui/fx/`: full, lite, solid, auto; Haze usage per S1 | S1 harness on the phone | Frame budget met per level |
| P2a.4 | `FloatingNav` | P2a.1 | `A/ui/nav/` | Compose test, S5 | Predictive back works |
| P2a.5 | `SessionPill` and `VoiceCue` | P2a.1 | `A/ui/components/` | Compose test | States render |
| P2a.6 | S1 harness | P0.5 | `app/src/spike/` | owner device | Result logged |
| P2a.7 | Move N02 to N04 test screens | P0.4 (`DELETE.txt` or replacement) | Move to the debug source set; remove from release | CI | Release APK has no test screens |

### P2b. Plan tracer

- **Objective.** One end-to-end Plan screen on seeded fake data. **Why.** It proves the UI architecture and the E12 rules together before persistence. **Prerequisites.** P1.1 to P1.4; P2a.1 to P2a.3. **Unblocks.** P4. **Ledger rows.** L3.
- **Contracts.** Unidirectional data flow; view model over ports; Weekly Rhythm (7 columns, trailing placeholders 0, 6 and 4 for 28, 29 and 31 day plans, D22); Task 1 and Task 2 as approved (O7).
- **Tests and CI.** View-model unit tests; Compose semantics tests. **Owner device checks.** Owner reviews the screen against the G01 HTML. **Acceptance.** Screen equals the approved Task 1 and 2 reference on three fixtures. **Evidence.** Screenshots; the owner's approval line. **Risks and rollback.** UI debt; the screen is replaceable behind the view model. **Definition of Done.** P2b.1 to P2b.6 done. **Blocks the next phase until.** The owner approves the tracer.

| ID | Task | Needs | Steps and paths | Tests, device | Acceptance and evidence |
|---|---|---|---|---|---|
| P2b.1 | `WeeklyRhythm` | P1.1, P2a.1 | `A/ui/plan/` | Compose | Placeholders 0, 6, 4 |
| P2b.2 | `SessionCard` | P1.2 | `A/ui/plan/` | Compose | Six statuses render |
| P2b.3 | `ProgressCard` | P1.3 | `A/ui/plan/` | Compose | Percentages from P1.2 |
| P2b.4 | Seeded fake ports | P1.4 | `app/src/test/…/fakes/` | unit | Used by view model |
| P2b.5 | Plan view model | P2b.4 | `A/ui/plan/PlanViewModel.kt` | view-model tests | State covers all days |
| P2b.6 | Owner review | P2b.1 to P2b.5 | Owner compares with G01 | owner device | Approval recorded |

### P3. Persistence and data foundation

- **Objective.** Room, DataStore, the single write path, snapshots and the export format, built to P1 sections 5 to 9. **Why.** Provenance, add-only import and backup cannot be retrofitted. **Prerequisites.** P1.4, P1.8 to P1.11, P1.13, S4, P3.11. **Unblocks.** P4, P5, P6, P7d, P9, P10a. **Ledger rows.** L22, L20 (format), L28.
- **Contracts.** P1 6.1 to 6.4 tables and provenance block; `aeruno.db` and `aeruno_routes.db`; cross-database protocol; `BackupBarrier`; manifest format.
- **Tests and CI.** `T-PRV-01..09`, `T-SET-01..04`, `T-BAK-A1..A5`, `T-BAK-A10`, `T-BAK-A11`; `export-completeness` job. **Owner device checks.** S-VAC and S-BOOT results on the owner phone. **Acceptance.** All listed tests green; schema JSON committed; no destructive migration; S-VAC, S-TRIG, S-BOOT outcomes recorded. **Evidence.** CI URLs; spike logs. **Risks and rollback.** A schema mistake is cheap now and expensive after AT; migrations tested from v1. **Definition of Done.** P3.1 to P3.12 done. **Blocks the next phase until.** P3.1, P3.2, P3.4 for P4; P3.3 before P5, P6, P7d.

| ID | Task | Needs | Steps and paths | Tests, device | Acceptance and evidence |
|---|---|---|---|---|---|
| P3.1 | Room v1: programme domain and infrastructure tables | P1.9, P3.11 | `A/data/db/`: `programme`, `day_progress`, `day_edit`, `day_swap`, `import_job`, `import_meta`, `authority` (immutable, ATX-02), `at_attempt`, `at_post_commit` (ATX-01), `audit_event`, `backup_record`, `repair_job`, `repair_row_log`; provenance block; `exportSchema` | `MigrationTestHelper` | Schema JSON committed |
| P3.2 | Repositories and single write path | P3.1 | `A/data/repo/`; DAOs `internal`; architecture test (PRV-06) | `T-PRV-05` | Zero direct writes outside repositories |
| P3.3 | Remaining domain tables and routes DB | P3.1, P3.11 | `set_log`, `rep_history`, `weight_log`, `body_log`, `fitness_test`, `daily_checkin`, readiness tables, `soreness`, `run_level_state`, `run`, `run_summary`, `run_event`, `steps_day` (12.2.9); the run spool layer `A/data/spool/` (GPS-09 to GPS-12); `aeruno_routes.db` (`run_point`); cross-database protocol (P1 6.4) | `T-PRV-08`, `T-GPS-08`, `T-GPS-09` | Kill-between-steps recovery passes; spool replay idempotent |
| P3.4 | DataStore and settings repository | P1.8 | `A/data/device/`: DL keys; `setting` table repository; bootstrap mirror only if S-BOOT says so | `T-SET-03`, `T-SET-06` | No portable key read from DataStore |
| P3.5 | `BackupBarrier` and snapshots (A1) | P3.3 | `A/backup/`: barrier that pauses the drainer and never the spool (GPS-11), `VACUUM INTO` with fallback, SQLite version probe (BKX-10), retention (P1 9.2, 9.7) | `T-BAK-A2`, `T-BAK-A3`, `T-BAK-A11`, `T-GPS-07`, `T-BKX-10` | Pair consistent under writes |
| P3.6 | Export writer and reader, completeness guard | P1.11, P3.3 | `A/backup/export/`: validity contract V1 to V5, `COMPLETE.json`, manual and tree write protocols, cleanup (BKX-01 to BKX-04), manifest `app_id` and `signing_cert_sha256` (BKX-11); CI job `export-completeness` | `T-SET-02`, `T-BAK-A1`, `T-BAK-A4`, `T-BAK-A5`, `T-BKX-01..05` | Round trip equals; guard fails on a seeded omission |
| P3.7 | Legacy parser dry run and fixtures | P1.9 | `D/importer/LegacyParser.kt` (read-only, counts and validation); `tools/fixtures/` generator for F01 to F12 and the pair F13 (two exports of one history: appended runs, `rsum` past 10, shifted rep window, a reschedule, a deleted run); route and summary pairing (LGX-05) | `T-MIG-01`, `T-LGX-02`, `T-LGX-03`, `T-LGX-05` | Hostile fixtures refused or sanitised; the second export of F13 adds only new items |
| P3.8 | Clock and midnight rollover | P1.4 | `A/platform/clock/`: injected `Clock`, local-midnight signal, zone-change signal | unit | Signals tested with fakes |
| P3.9 | Spikes S-VAC, S-TRIG, S-BOOT | P3.3 | `app/src/spike/`; owner phone | owner device | Outcomes in `docs/log/`; PRV-07 decided |
| P3.10 | Migration harness | P3.1 | `app/src/androidTest/…/MigrationTest.kt` | instrumented | v1 to current passes |
| P3.11 | Schema decision record and freeze checkpoint (AUD-F1) | P1.9, P1.10, P1.12, P1.13, S3-core, S2h-core | `docs/SCHEMA_DECISIONS.md`: stable import identities (LGX-05 to LGX-09), `steps_day` and arming fields (STP-22 to STP-26), spool format and run tables (GPS-09 to GPS-12), `at_attempt` and `at_post_commit` (ATX-01), attribution fields (ATX-09), `setting` and `import_meta` shapes. S3-core is the first measurement of the spool write cost; S2h-core is `T-STP-D01` and `T-STP-D02` | review; `T-PRV-05` shape rules | Each item decided, or marked [OPEN] with the owner decision it waits for; no table is created before this record |
| P3.12 | S-REAL parser-only dry run on RF1 (AUD-F2) | P3.7 | The owner creates RF1 privately; the read-only parser reports counts, the key census against the registry, programmes with activity (LGX-08), routes under 5 or over about 501 points, `rsum` lengths and reschedule evidence; nothing is imported | `T-MIG-10` (counts), `T-LGX-01` on RF1 | `rf1.expected.json` (counts only); R-ATTR raised or closed with the numbers; the owner's result logged |

### P4. Plan slice

- **Objective.** A real Plan on real persistence, the first importer (rehearsal only), and the production identity. **Why.** It proves the stack end to end and lets the owner start the usage inventory (G-USE). **Prerequisites.** P2b, P3.1 to P3.4, S5. **Unblocks.** P5, P7t, P9, P4.8's consumers. **Ledger rows.** L3, L10, L12 (if used), L20 (importer part), L22.
- **Contracts.** Programme domain tables (P1 6.1); importer REHEARSAL mode only (P1 6.5); identity per section 10; D11 navigation.
- **Tests and CI.** Repository tests, importer tests `T-MIG-01`, `T-PRV-01..04`, `T-IDN-02..05`. **Owner device checks.** Plan, Day Actions and Calendar on the phone; first release APK install (P4.8). **Acceptance.** The Plan shows an imported redacted fixture exactly as Legacy shows it (programme percentage and day statuses equal, T-MIG-02 part); production-ID release APK installs and the identity screen shows the production digest. **Evidence.** CI URLs; screenshots; the owner's OD-01 and OD-02 records. **Risks and rollback.** Importer defects are contained by REHEARSAL mode (disposable data). **Definition of Done.** P4.1 to P4.9 done. **Blocks the next phase until.** P4.3 and P4.4 for P5 and P6; P4.8 before any real data and before P10a.

| ID | Task | Needs | Steps and paths | Tests, device | Acceptance and evidence |
|---|---|---|---|---|---|
| P4.1 | Exercise database port | P3.1 | `D/exdb/` port of the Legacy exercise database with goldens | `LEG/tests/exdb.test.js` goldens | Equal on all entries |
| P4.2 | Default plan seed | P4.1 | `A/data/seed/` | unit | Default plan present on first run |
| P4.3 | Plan screen on Room | P2b, P3.2 | `A/ui/plan/` wired to repositories | UI test | Same output as the tracer on the same data |
| P4.4 | Day Actions | P4.3 | `A/ui/plan/actions/`: mark, rest, close day (E12), swap entry point (L12 only if used) | UI and unit | Statuses obey P1.2 |
| P4.5 | Manage Plan | P4.4 | `A/ui/plan/manage/`. Form per D12 when decided; until then the minimal V11 P4.5 version | UI | Reschedule per P1.5 |
| P4.6 | Full Plan Calendar | P1.6, P4.3 | `A/ui/plan/calendar/` | UI and MonthGrid tests | All P1.6 cases render |
| P4.7 | First importer path (REHEARSAL) | P3.7, P1.9, P4.3 | `A/data/importer/`: SAF file pick, dry run, preview, programme-domain import in REHEARSAL mode, "TEST DATA" marker (ATR-02) | `T-MIG-01`, `T-PRV-01..04` | Imported fixture equals Legacy view; re-import writes 0 rows |
| P4.8 | **Production identity in use** | P4.7, OD-01, OD-02, P0.9 | Set the production ID and key (section 10); `release.yml` Zone 4; `A/platform/identity/IdentityGuard.kt`; `docs/IDENTITY.md`; first signed release APK installed on the phone | `T-IDN-02..05`, `T-CI-07` | Digest equals the registry; `AT_ALLOWED` true only in release. **Waits for OD-01 and OD-02** |
| P4.9 | Usage inventory, first pass (G-USE) | P4.3 | Owner marks each of the 34 ledger rows used, unused or unsure in `AERUNO_HANDOFF/FEATURE_LEDGER.md` | owner | Every row has a mark; used-but-missing rows listed |

### P5. Workout session

- **Objective.** Log a strength session end to end, with correct progression. **Why.** It is the most used feature and feeds progression and PRs. **Prerequisites.** P4.3, P4.4, P3.3. **Unblocks.** P7t, P8, P9 engines' consumers, P10a. **Ledger rows.** L7, L8, L10, L12, L33.
- **Contracts.** `SessionEngine` state machine; `set_log` rows with provenance; progression engine ported with goldens (`LEG/web/js/features/loads.js`).
- **Tests and CI.** `LEG/tests/loads.test.js` goldens in the oracle; session recovery tests. **Owner device checks.** A full session with the screen off, an incoming call, and process death. **Acceptance.** Progression output equals the oracle on F06; a session survives process death with every set logged. **Evidence.** CI URLs; device log. **Risks and rollback.** Timer reliability across Doze; mitigation in P5.4. **Definition of Done.** P5.1 to P5.8 done. **Blocks the next phase until.** P5.1 to P5.3 for P7t and P8.

| ID | Task | Needs | Steps and paths | Tests, device | Acceptance and evidence |
|---|---|---|---|---|---|
| P5.1 | `SessionEngine` | P1.2 | `D/session/` | unit | States and transitions tested |
| P5.2 | Set logging | P3.3, P5.1 | `A/data/repo/SetLogRepository.kt`; UI | UI and repository tests | Rows carry provenance |
| P5.3 | Progression, loads, PRs | P1.7 | `D/loads/` port of `AxLoads` | oracle goldens | Equal on F06 |
| P5.4 | Timers, rest cues, wake lock; foreground-service decision | P5.1 | `A/platform/timer/`; use inexact, allow-while-idle alarms (V11 F6); a service only if Doze testing shows lateness [U] | device: screen-off 10 min rest timer | Rest cue within a stated tolerance logged |
| P5.5 | `SessionPill` integration | P2a.5, P5.1 | `A/ui/session/` | UI | Pill visible across tabs |
| P5.6 | Session recovery | P5.2 | Restore an unfinished session after process death | instrumented | No set lost |
| P5.7 | Exercise library UI | P4.1 | `A/ui/library/` | UI | Search and detail work |
| P5.8 | Swap exercise (only if G-USE says used) | P4.4 | `day_swap` rows; `A/ui/plan/swap/` | UI | Swap survives restart; AL01 disposition applied |

### P6. Running

- **Objective.** Record, recover, summarise and export a run, within T1 to T4. **Why.** It carries the highest data-loss risk. **Prerequisites.** P3.3, P2a, S3. **Unblocks.** P7t, P8, P10a. **Ledger rows.** L13, L14, L25.
- **Contracts.** 12.1; event-sourced run; `run`, `run_summary` in `aeruno.db`, `run_point` in `aeruno_routes.db`; privacy per P1 9.3.
- **Tests and CI.** `T-GPS-01..11`, goldens from `LEG/tests/gps_sim.js`. **Owner device checks.** The S3 protocol (V11 I2). **Acceptance.** T1 to T4 met for the classes they apply to; a 30 minute screen-off run without gaps; recovery sheet for every class. **Evidence.** CI URLs; S3 logs; screenshots. **Risks and rollback.** OEM kills; gaps are shown, never hidden. **Definition of Done.** P6.1 to P6.10 done. **Blocks the next phase until.** P6.1 to P6.6 for P7t.

| ID | Task | Needs | Steps and paths | Tests, device | Acceptance and evidence |
|---|---|---|---|---|---|
| P6.1 | `RunTrackFilter` port | P1.7 | `D/run/` from `RunTrack.java` | goldens | Within 1e-6 on gps_sim tracks |
| P6.2 | `RunMath`: splits, best efforts, PRs | P6.1 | `D/run/`; best-effort distances as `axCleanRsum` (P1 8.4) | goldens | Equal to the oracle |
| P6.3 | `LocationSource` and GPX replay | P1.4 | `A/platform/location/`, `app/src/test/…/GpxReplaySource.kt` | unit | Deterministic replay |
| P6.4 | Event log, checkpoints, heartbeat | P3.3, P6.3 | `D/run/`, `A/data/repo/RunRepository.kt`, `A/data/spool/RunSpool.kt` and the drainer (GPS-09 to GPS-12) | `T-GPS-02`, `T-GPS-05`, `T-GPS-07..09` | T1 and T4 met |
| P6.5 | `RunService` | P6.4 | `A/platform/run/`: foreground service type `location`; manifest permissions; active-run block hooks (GPS-13) | instrumented; `T-GPS-10`, `T-GPS-11` | Starts only from visible UI |
| P6.6 | Interruption classes 1 to 10 and recovery sheet | P6.5 | `A/ui/run/recovery/` | `T-GPS-06`, S3 | F7a table filled with observed behaviour |
| P6.7 | Run UI | P2a, P6.5 | `A/ui/run/` | UI | All states render |
| P6.8 | Summary, route, GPX export | P6.2, P6.4 | `A/ui/run/summary/`; GPX out | UI, `T-GPS-05` | Export equals persisted points |
| P6.9 | Voice cues (L25) | P6.5 | `A/platform/voice/` | device | Cues at each km (K10) |
| P6.10 | S3 device protocol and T1 to T4 evidence | P6.6 | Owner runs the protocol | owner device | Results logged; T1 to T4 reported |

### P7. Steps and Today

- **Objective.** Daily steps from Health Connect, with a fallback only if evidence supports one, and the Today screen. **Why.** Owner requirement [OR] and the lowest-risk path to accurate totals without an always-on service. **Prerequisites.** P0.5, P0.10, P1.12, P3.3. **Unblocks.** P8, P10a (history and arming), widgets later. **Ledger rows.** L1, L15, L19 (step goal), L23 (goal alert).
- **Split for the graph (section 14).** **P7d** = P7.1 to P7.6 and P7.9 (data layer). **P7t** = P7.7, P7.8, P7.10 (Today and evidence).
- **Contracts.** Section 12.2: `StepSource` port, `StepSourcePolicy`, rules STP-04 to STP-21, `steps_day` (12.2.9), permissions (12.2.5), failure table (12.2.10), AT extension (12.2.11). **No deprecated Google Fit API** (STP-01 to STP-03).
- **Tests and CI.** `T-STP-U01..U23`, `deprecated-fit-guard`. **Owner device checks.** `T-STP-D01..D19` (13.3). **Acceptance.** The nine criteria in 12.2.14. **Evidence.** CI URLs; device logs per QA-10; the S2 summary and the owner's OD-03, OD-04, OD-05 records. **Risks and rollback.** Sideloaded builds may not obtain the Health Connect grant (U-STP-03): then Health Connect is unusable for this distribution and OD-03 becomes urgent; the adapters sit behind a port and a preference (12.2.14). **Definition of Done.** P7.1 to P7.10 done, or explicitly recorded "not built" with the evidence (P7.5, P7.6). **Blocks the next phase until.** P7.1 and P7.2 for P7.4; P7.4 for P8; P7.9 before P10a.11.

| ID | Task | Needs | Steps and paths | Tests, device | Acceptance and evidence |
|---|---|---|---|---|---|
| P7.1 | Run S2 and S2h; decision record | P0.5, P1.12 | Owner runs `T-STP-D01` to `D14` on the spike build; summary in `docs/log/S2-summary.md`; owner decides OD-03, OD-04 and OD-05 | device | All logged with classification; decisions recorded or Health-Connect-only interim recorded. **Waits for the owner** |
| P7.2 | Health Connect adapter | P1.12, P0.2 | `A/platform/steps/HealthConnectGateway.kt` (thin interface) and `HealthConnectStepSource.kt`: `getSdkStatus`, extension check, permission contract, `aggregate()` per day; manifest `<queries>`, `READ_STEPS`, rationale activity and alias; no `readRecords` sum, no write | `T-STP-U08`, `T-STP-U16`, `T-STP-U17`; emulator API 34 permission flow [U] | Adapter equals the fake's contract; guard green |
| P7.3 | Permission, rationale and status UI | P7.2 | `A/ui/steps/`: explanation sheet, rationale screen, Me status row, every message of 12.2.10, link to Health Connect settings | UI tests; `T-STP-D07` | Each state renders; text states what is read, why, that it stays on the device, how to revoke |
| P7.4 | `steps_day` repository and `StepsCoordinator` | P3.3, P7.2, P3.8 | `A/data/repo/StepsRepository.kt`, `A/platform/steps/StepsCoordinator.kt`: foreground, day-change and permission-change reads; STP-05 to STP-12, STP-16 | `T-STP-U09..U15`; device `T-STP-D11` | Replace-only, finalisation and write protection proven |
| P7.5 | Fallback adapter (**conditional on OD-03**) | P7.1, OD-03 | Build only the chosen path: `SensorStepSource` with `StepService` (option A) or snapshot reads (option C), or none. STP-21 boot detection. If OD-03 is "none", record "not built" | `T-STP-U01..U07`; device `D04` to `D06`, `D13` | Evidence meets the decision rule in 12.2.8, or the task is closed "not built" |
| P7.6 | Recording API spike S2r (**conditional**) | P7.1, OD-03 allows the spike | `app/src/spike/` only; `T-STP-D15`; no production code unless approved and `docs/log/OD-03-approved.md` exists (STP-02) | device | Evidence logged; nothing ships |
| P7.7 | Today screen | P4.3, P5.2, P6.7, P7.4 | `A/ui/today/` with the step card, source label (STP-20), no-data state | UI | All states render; "no data" is never shown as 0 |
| P7.8 | Goal-reached alert | P7.4, P3.4 | Notification when the goal (K40) is crossed on a foreground refresh; background read only if OD-05 is yes | unit; device | Alert once per day; permission denial handled |
| P7.9 | AT arming probe and `arming_json` (STP-22 to STP-26) | P7.4, P1.13 | `D/authority/` arming fields; `A/platform/steps/ArmingCheck.kt` (ATC-11 extended): runs during STAGE, result frozen in `at_attempt.arming_json`, computes `uncovered_intervals`; no write to `authority` after the commit | unit; `T-STP-U21..U23`; `T-STP-D17..D19` | Check passes in a REHEARSAL-mode transfer; late arming stores `partial` with the interval shown |
| P7.10 | Device protocols logged; gate report | P7.1 to P7.9 | Complete `T-STP-D01..D19` log; list remaining [U] (U-STP-01 to 16) | owner device | Report attached to the gate; acceptance 1 to 9 of 12.2.14 |

### P8. Progress and history

- **Objective.** History-dependent screens whose values are correct before AT. **Why.** D24 and the prompt: PRs, progression, readiness, streaks and trends must be right before the transfer. **Prerequisites.** P5.3, P6.2, P7.4. **Unblocks.** P10a, ATC-07. **Ledger rows.** L16, L19, L14 (PR lists); L17 and L18 only if G-USE says used.
- **Contracts.** Derived values come from `:domain` engines (P1 8.4); nothing is stored as authoritative (PRV-08).
- **Tests and CI.** Oracle parity `T-MIG-02` on F01 to F09. **Owner device checks.** Compare the parity sheet with Legacy's screens (P8.5). **Acceptance.** Integers exact, floats within 1e-9 relative on all fixtures. **Evidence.** Oracle diff output. **Risks and rollback.** A wrong derivation is fixed in the engine and re-goldened; no data changes. **Definition of Done.** P8.1 to P8.5 done. **Blocks the next phase until.** P8.5.

| ID | Task | Needs | Steps and paths | Tests, device | Acceptance and evidence |
|---|---|---|---|---|---|
| P8.1 | History list and detail | P5.2, P6.8 | `A/ui/history/` | UI | Entries match the fixtures |
| P8.2 | Trends | P6.2, P7.4, P5.3 | `A/ui/progress/`: runs, body, fitness, steps, loads | oracle parity | Equal to the oracle |
| P8.3 | Streaks and goals | P1.3, P7.4 | `A/ui/progress/` using `ProgressMetrics`; step goal K40 | `T-MIG-02` | Streak equals Legacy on F04 |
| P8.4 | PR screens | P6.2, P5.3 | `A/ui/progress/prs/` | oracle parity | PR list equals the oracle |
| P8.5 | Parity sheet | P8.1 to P8.4 | `A/ui/data/ParitySheet.kt` with an injected `parityDate` (LGX-10): programme percentage, streak, PRs, readiness today (steps are an input), weekly review inputs, step totals (ATC-07) | owner device | The sheet equals Legacy's screens on the redacted export |

### P9. Profile, settings, onboarding and engines

- **Objective.** Everything the owner configures, plus the Legacy engines that shape plans, level and readiness, plus the Layer A manual and scheduled export screens. **Why.** These engines and settings determine history parity and are needed before AT. **Prerequisites.** P1 (engines need only P1.7), P3, P4, P2a; P7.3 for P9.9 only. **Unblocks.** P10a. **Ledger rows.** L2, L4, L5, L6, L20, L23, L28 (L29 later).
- **Contracts.** Settings registry (P1 5.5, 5.7); engines with goldens: `plangen`, `levelcalc`, `retest`, `coachcalc`, `readiness`, `nudges`; profile ranges `ht` 100–230 cm, `wt` 30–250 kg, `levels` 0–5, `days` 2–6, `mins` 20–90, `weeks` 4–12 [V `LEG/docs/onboarding/02_DATA_MODEL.md`]; backup contracts P1 9.3 and 9.4.
- **Tests and CI.** `T-SET-04`, `T-SET-07`, `T-BAK-A1`, `T-BAK-A6`, `T-BAK-A7`, `T-BAK-A8`, oracle goldens. **Owner device checks.** Change every setting, export, clear data, restore, compare (P1 5.11); scheduled export on the phone. **Acceptance.** Every K setting round-trips; engines equal the oracle on F01 to F09; at least one verified complete export from a production-ID build. **Evidence.** CI URLs; device log. **Risks and rollback.** Engine drift; goldens catch it. **Definition of Done.** P9.1 to P9.12 done. **Blocks the next phase until.** P9.3 to P9.6 and P9.10 to P9.12 for P10a.

| ID | Task | Needs | Steps and paths | Tests, device | Acceptance and evidence |
|---|---|---|---|---|---|
| P9.1 | Profile validation and repository | P1.8, P3.3 | `D/profile/` port of the profile cleaner; `A/data/repo/ProfileRepository.kt` | `LEG/tests/profile.test.js` goldens | Ranges enforced |
| P9.2 | Onboarding wizard | P9.1, P2a | `A/ui/onboarding/`; sets NS-01 | UI | Completes once; restores without repeating |
| P9.3 | Plan generator, level and retest engines | P1.7 | `D/plangen/`, `D/levelcalc/`, `D/retest/` | `plangen`, `levelcalc`, `retest` goldens; `T-MIG-06` | Equal to the oracle |
| P9.4 | Plan builder and `vplan` | P9.3, P4.3 | `A/ui/plan/builder/`; `D/plan/Vplan.kt` | UI, goldens | Valid plans only |
| P9.5 | Smart Week | P9.3 | `D/coach/` port of `coachcalc` | `LEG/tests/coachcalc.test.js` | Equal to the oracle |
| P9.6 | Readiness and check-in | P9.3, P3.3 | `D/readiness/`; `A/ui/readiness/`; K01, K29, K36 to K38 | oracle | Equal on F07 |
| P9.7 | Reminders and nudges | P3.4 | `A/platform/reminder/`: K28, K15; re-arm per P1 5.8; alarm kind chosen by device test [U] | `nudges` goldens; device | Fires once at `reminder.time`; re-armed after restore |
| P9.8 | Me settings UI | P3.4, P2a.3 | `A/ui/me/settings/` for K02 to K24, K28, FX level, reduce motion | UI; `T-SET-04` | Round trip equal |
| P9.9 | Steps settings UI | P7.3, P3.4 | `A/ui/me/steps/`: `steps.source_preference` (NS-07), state, actions | UI | Preference changes the policy result (`T-STP-U18`) |
| P9.10 | Me, Data: manual export, import and restore preview | P3.6, P4.7 | `A/ui/me/data/`: export with the route choice (NS-04) and the plain privacy statement (BKX-05), verified by BKX-01 and BKX-02, import (REHEARSAL until AT), restore preview, backup card | `T-BAK-A1`, `T-BAK-A8` | Export "Verified" with hash |
| P9.11 | Scheduled export (A3) | P3.5, P3.6, P9.12 | `A/backup/schedule/`: SAF folder, WorkManager, freshness, retention, G-PRIV choice screen (NS-05); refused until OD-12 is recorded (BKX-05); tree protocol BKX-03 | `T-BAK-A6`, `T-BAK-A7`, `T-BKX-02`, `T-BKX-06`; device | Three verified files on the phone over normal use once OD-12 is recorded (supplementary); none before |
| P9.12 | Privacy gate for scheduled export and encryption option (AUD-E2) | P3.6, OD-12 | `A/backup/privacy/`: NS-08 `backup.privacy.recorded`; the policy screen (D-ENC, G-PRIV per channel, folder class stated by the owner); the repository refuses any `frequency` other than `off` until it is recorded; if D-ENC chose encryption, a passphrase-based encrypted export and restore, built here | `T-BKX-06`, `T-BKX-07`; encrypted round trip if chosen | Scheduled export cannot start before the policy is recorded; if encryption was chosen it round-trips and a wrong passphrase fails cleanly |

### P10a. Data complete before Authority Transfer

- **Objective.** Import every required entity and setting with proven fidelity, build the transfer tooling, and prove restore. **Why.** D24: all data and derived history needed for correct PRs, progression, readiness, streaks, trends and history-dependent screens must move before AT. **Prerequisites.** P3, P5, P6, P7t, P8, P9, P4.8, S-REAL, S-RECOV. **Unblocks.** SG-AT and PAT. **Ledger rows.** L20, L22, L28 and every row whose data is imported (L2, L7, L13 to L16, L19).
- **Contracts.** P1 sections 6 to 9 in full as amended by 12.3 to 12.5; P1 M01 to M21 (M22 only if G-USE says swaps are used) and the K, UK and AL registers as extended by LGX-03; ATC-01 to ATC-14 (ATC-11 extended, ATC-14 new: no active run, GPS-13); steps import of K39 (12.2.11).
- **Tests and CI.** `T-MIG-01..10`, `T-PRV-01..09`, `T-ATR-01..08`, `T-ATX-01..11`, `T-LGX-01..10`, `T-BKX-01..10`, `T-BAK-A1..A11`, `T-BAK-B1..B8`, `T-STP-U19`, `T-STP-U21..U23`, `oracle-diff`, `legacy-census-diff`. **Owner device checks.** RF1 parity; REHEARSAL-mode transfer on the production build; independent restore tests; Legacy shutdown positive control. **Acceptance.** All listed tests green or logged; all K, UK and AL rows (generated count, 70 at the 6 Dec census, LGX-03) have approved dispositions (G-DISP); RF1 report shows zero invalid items and zero silent drops; a full REHEARSAL-mode transfer passes every checklist item and leaves the primary `authority` table empty; re-import writes zero rows. **Evidence.** Oracle diffs; RF1 counts report; the G-DISP record; the audit export from the rehearsal. **Risks and rollback.** Real data differs from fixtures (R-REAL); before AT everything is disposable and can be reset. **Definition of Done.** P10a.1 to P10a.12 done and SG-AT conditions (section 16) green. **Blocks the next phase until.** SG-AT and G-AT.

| ID | Task | Needs | Steps and paths | Tests, device | Acceptance and evidence |
|---|---|---|---|---|---|
| P10a.1 | Complete importer | P3.7, P3.12, P4.7 | `A/data/importer/`, `D/importer/`: M01 to M21, K and UK rows, unknown keys to `import_meta`, **K39 to `steps_day`** (`origin = legacy_import`); modes REHEARSAL, AT_BASELINE, STANDARD; natural-key identities (LGX-05 to LGX-07); routes paired by evidence and flagged `legacy_decimated` (GPS-15, GPS-16); attribution watermark and the `undatable_late` class (ATX-09 to ATX-12) | `T-MIG-01`, `T-MIG-04`, `T-MIG-08`, `T-STP-U19`, `T-LGX-02..05`, `T-LGX-08` | Every key typed, raw-preserved or reported |
| P10a.2 | Oracle harness complete | P1.7, P8 | `tools/oracle/`: goldens for all derived values (P1 8.4), run with the fixed `ORACLE_TODAY` date and with steps as readiness and weekly inputs (LGX-10) | `T-MIG-02`, `T-MIG-06`, `T-LGX-07` | Parity on F01 to F09 |
| P10a.3 | Fixtures F01 to F13, RF1 tooling, RF1 parity (S-REAL's parser dry run is P3.12) | P3.7 | `tools/fixtures/`, `tools/redact/`; owner creates RF1 privately and runs the parity | `T-MIG-07` (as corrected by LGX-05: no 520-point detector, decimation flag), `T-MIG-09`, `T-MIG-10` | `rf1.expected.json` committed (counts only); owner's parity result logged |
| P10a.4 | Loss disclosure and G-DISP | P10a.1, S-RECOV | `A/ui/me/data/LossPreview.kt` lists each K, UK, AL row and requires acknowledgement; S-RECOV outcome fixes the RECOVERY options | `T-MIG-05` | The owner's recorded approvals cover all K, UK and AL rows (70 at the 6 Dec census, generated) |
| P10a.5 | AT wizard, baseline importer, receipt, state machine | P10a.1, P4.8, P1.10, P1.13, P7.9 | `A/ui/me/authority/`, `A/data/authority/`: ATC-01 to ATC-14, `at_attempt` and `at_post_commit`, STAGE, VERIFY, COMMIT, post-commit tasks and `AT_COMPLETE` (ATX-01 to ATX-02d, ATX-06 to ATX-08), REAL and REHEARSAL modes with the separate rehearsal store (ATX-03, ATX-04), active-run block (GPS-13) | `T-ATR-03`, `T-ATR-04`, `T-ATR-07`, `T-ATX-01..08`; owner REHEARSAL-mode transfer with F01 to F09 on the production build (feeds SG-BETA-05) | Injected failures before the commit roll back to PRE_AT; after the commit the tasks resume; the rehearsal leaves the primary `authority` table empty; every checklist item that applies to fixtures passes |
| P10a.6 | Undo and controlled repair | P10a.1 | `A/data/importer/Undo.kt`, `Repair.kt` (REP-01 to REP-11; repair never inserts, route re-attach is P10b.3, ATX-02d) | `T-PRV-02..04`, `T-PRV-07` | Native edits survive |
| P10a.7 | Restore protocol and authority matrix | P1.10, P3.5, P3.6 | `A/backup/restore/`: staging, validation, journalled swap, matrix (P1 7.7, ATX-17: ID, certificate, lineage, WAL and SHM) | `T-ATR-05`, `T-ATR-06`, `T-BAK-A9`, `T-BAK-A10`, `T-ATX-09`, `T-ATX-10` | Blocked and allowed cases exact |
| P10a.8 | Layer B payload and rules | P3.6, P10a.7, P4.8, P9.12 | `A/backup/auto/`: payload writer, `res/xml/data_extraction_rules.xml`, manifest `allowBackup="true"` **only together with the rules**, first-launch restore offer (P1 9.5); payload carries `authority_state`, manifest `app_id` and `signing_cert_sha256` (BKX-11) and the `shed` list (BKX-07) | `T-BAK-B7`, `T-BKX-08`; device B1 to B8, S-QUOTA | Payload within the size budget; outcomes recorded |
| P10a.9 | Independent restore evidence | P10a.7, P10a.8, P4.8 | Run `T-BAK-A1..A11`, `T-BKX-01..05` and `T-BAK-B1..B8` on the **Zone-4-signed production build**, on a store without AUTHORITATIVE data (BKX-08, BKX-09); each layer with the other removed; the `T-BAK-B8` second-key build comes from the Zone 4 dry run with a test key (IDN-12) | owner device | Every test logged PASS, FAIL or INCONCLUSIVE; Layer B labelled unproven if B3 fails; S-QUOTA recorded |
| P10a.10 | Usage inventory closed (G-USE); ledger classification | P4.9 | Owner finishes the 34-row inventory; used-but-missing capabilities are built, or the owner agrees to pause them | owner | No unresolved used-but-missing row |
| P10a.11 | REHEARSAL-mode transfer with RF1 and step arming on the production build | P10a.5 to P10a.10, P7.9 | Run steps 1 to 9 of the corrected procedure (ATX-08) in REHEARSAL mode with RF1: the extended ATC-11 check, STAGE, VERIFY, rehearsal COMMIT and post-commit tasks against the rehearsal store; then "Reset rehearsal" (delete the rehearsal files). The primary store stays PRE_AT, so there is nothing to reverse | owner device; `T-STP-D17..D19`, `T-ATX-04` | Every ATC item recorded; the audit export attached; the primary `authority` table verified empty |
| P10a.12 | Legacy shutdown checklist and positive control (AUD-D6) | P0.1 | `docs/LEGACY_SHUTDOWN.md` (ATX-13 to ATX-15) and the `T-LEG-D01` log template; the owner runs the observation commands while Legacy is still running and sees its service | owner device | Positive control logged; the checklist is attached to SG-AT |

### PAT. Authority Transfer (owner-run event)

Not a development phase. It runs only after SG-AT is green and the owner has decided G-AT with the cutoff date. The procedure is ATX-08 (12.3.2), which amends P1 section 7.5. **Objective.** Move the system of record once. **Prerequisites.** SG-AT, G-AT. **Unblocks.** SG-NB, P10b. **Acceptance.** `AT_COMPLETE` (ATX-02c), zero split items, parity sheet equals Legacy, receipt and two Legacy copies archived. **Rollback.** Before the commit: nothing to undo (P1 7.8). After: fix forward.

| ID | Task | Needs | Steps | Evidence |
|---|---|---|---|---|
| PAT.0 | Preflight no-split dry run on a non-final export (ATX-07; AUD-D3) | G-AT | At least one day before the transfer: the wizard's dry-run mode on a non-final export; the owner fixes in Legacy whatever it reports | Report logged |
| PAT.1 | Freeze Legacy; final export; two independent copies | PAT.0, G-AT | ATX-08 steps 1 to 3 on a chosen day with no Legacy activity; record SHA-256 | Two locations and the hash |
| PAT.2 | Run the wizard on the production build | PAT.1 | ATX-08 steps 4 to 7: file, hash, dry run, STAGE, VERIFY, typed confirmation, COMMIT | `at_attempt` COMMITTED; receipt task PENDING or DONE |
| PAT.3 | Post-commit tasks and verification | PAT.2 | Wait for `AT_COMPLETE` (every `at_post_commit` task DONE: receipt, first snapshot, verified audit export, routes verified, step arming verified, schedule state, backup marker); parity sheet again at the injected `parityDate`; steps counting from the cutoff | `AT_COMPLETE` shown; log entry |
| PAT.4 | Record | PAT.3, PAT.5 | Decision log, ledger update, G-AT note | `docs/ENGINEERING_DECISION_LOG.md` |
| PAT.5 | Legacy background shutdown and verification (AUD-D6) | PAT.3 | The operating-system procedure of ATX-13 and the `T-LEG-D01` evidence, repeated after the next reboot | Evidence logged; ATC-12 attested |

### P10b. Post-AT add-only supplements

- **Objective.** Import only late or non-essential items, add-only. **Why.** P1 section 8.5: some items are genuinely later, and none may overwrite Native data. **Prerequisites.** PAT. **Unblocks.** SG-NB. **Ledger rows.** Those named by each item. **Tests.** `T-PRV-02`, `T-ATR-08`, `T-BAK-A8`. **Acceptance.** Every item meets all five entry criteria PB-1 to PB-5 and its own fixtures; zero Native rows change. **Rollback.** Undo by batch (REP-08 to REP-11). **Definition of Done.** Items approved by the owner are done; items not approved stay in the catalogue.

| ID | Task | Needs | Steps | Acceptance |
|---|---|---|---|---|
| P10b.1 | Recovery imports (AL01 history, AL03 day totals) | S-RECOV yes, G-DISP approval | `A/data/importer/Recovery.kt`, add-only | PB-1 to PB-5 met |
| P10b.2 | `POST_CUTOFF_ADOPT` tooling | PAT | Per-item approval, preconditions (P1 7.6); `undatable_late` items are listed for per-item adoption (ATX-10) | `T-ATR-08`, `T-LGX-08` |
| P10b.3 | Route re-attach | PAT | From the archived Legacy export or a Layer A complete export, by deterministic run ID and the pairing of LGX-05 (P1 9.6); serves late routes and routes lost after the commit (ATX-02d); add-only, never a repair | `T-BAK-A8`, `T-ATX-06`, `T-LGX-03` |
| P10b.4 | Typed adoption of raw values | the feature exists | K15, K09, K13, K20, UK02 into settings only where no Native row exists | No Native row changed |

### P11. Optional extras (owner choice, D7)

Each row is built, or dropped, only if the owner approves it ([OPEN], D7; D14 forbids silent drops) after SG-NB. A row that needs data uses data already imported (no new import).

| ID | Candidate | Ledger | V11 proposal | Depends on |
|---|---|---|---|---|
| P11.1 | Hands-free player | L9 | LATER | P5, P6.9 |
| P11.2 | Online library | L11 | LATER | P5.7; AL08 |
| P11.3 | Body map and heat | L17 | LATER | P9.6, UK02 |
| P11.4 | Weekly review card | L18 | LATER | P8 |
| P11.5 | Widgets (read `steps_day`, never a step source) | L24 | LATER | P7.4, K09 |
| P11.6 | App icon picker | L26 | DROP proposed | none |
| P11.7 | Run weather | L27 | LATER | P6 |
| P11.8 | Help layer | L29 | LATER | P9 |
| P11.9 | File sync | L21 | DROP proposed (replaced by Layer A) | none |
| P11.10 | Offline and PWA behaviour of the Legacy web app | L31 | DROP proposed (Native is offline-first by design) | none |

### P12. Hardening and Release 1 candidate

- **Objective.** Make the product dependable and prove it. **Why.** The release candidate is the last build before Legacy cutover acceptance. **Prerequisites.** SG-NB, P11 decisions. **Unblocks.** SG-R1C, SG-CUT, SG-RET. **Ledger rows.** All 34 (closure).
- **Contracts.** Disclosures for health data, location and notifications; Android 12 and 13 support statement (OD-10).
- **Tests and CI.** Accessibility, performance, lifecycle, upgrade (13.4); full device protocols re-run on the release build. **Owner device checks.** Two-week observation on the release candidate (D25 requires an observation period before cutover acceptance). **Acceptance.** Section 16 conditions for SG-R1C. **Evidence.** Logs; ledger with 34 dispositions. **Risks and rollback.** A late finding is fixed forward; the decision log records it. **Definition of Done.** P12.1 to P12.10 done. **Blocks the next phase until.** SG-R1C.

| ID | Task | Needs | Steps | Acceptance |
|---|---|---|---|---|
| P12.1 | Accessibility | P9 | TalkBack, large font, contrast, reduce motion (V11 I7) | Checklist passes |
| P12.2 | Performance and battery | P7, P6 | V11 I6 budgets; `T-STP-D13` on the release build | Within budgets |
| P12.3 | Lifecycle and upgrade tests | P10a | Install over the previous build with the same key; Room migration from v1 | Data intact |
| P12.4 | Privacy and permission disclosures | P7.3, P6.5 | In-app text for steps, location, notifications, backup; no background location | Reviewed by the owner |
| P12.5 | Android 12 and 13 support statement | OD-10 | Record "supported, device-unverified" or the tested result | Statement in `docs/` |
| P12.6 | Release pipeline dry run | P4.8 | Zone 4 on the candidate; digest check | `T-CI-07` |
| P12.7 | Ledger closure | P10a.10 | All 34 rows with a disposition and parity evidence (D25) | No open row |
| P12.8 | Cutover plan and observation protocol | P12.7 | Written protocol; owner uses Native only | Observation log |
| P12.9 | Retirement checklist | P12.7 | Two independent archives of the final Legacy exports; Native backup and restore verified; golden oracle kept | Checklist complete |
| P12.10 | Freeze | all | Freeze v1.2; later findings go to `docs/ENGINEERING_DECISION_LOG.md` unless architecture, safety, data integrity, authority or the critical path changes | Freeze note |

---

## 16. Stages and gates

**Objective.** Turn the four product stages of V12P section 1 into seven separate, measurable gates, so that nothing moves forward on a hope. **Why.** D24 and D25 make the data move and the Legacy retirement separate, irreversible-in-practice events. Each needs its own evidence. **Unblocks.** Every owner decision that waits for a gate, and the milestone plan. **Needed by.** SG-PRE as soon as P0 closes.

### 16.1 Four stages and seven gates

| Product stage (V12P section 1) | Gates in that stage | Data authority |
|---|---|---|
| 1. Native Beta with Authority Transfer | **SG-PRE** disposable pre-AT builds, **SG-BETA** Beta readiness, **SG-AT** Authority Transfer, **SG-NB** post-AT Native-only Beta | Legacy is authoritative and Native data is disposable until the transfer. After PAT, Native owns all new data |
| 2. Release 1 candidate | **SG-R1C** | Native authoritative |
| 3. Cutover acceptance | **SG-CUT** | Native authoritative; Legacy frozen |
| 4. Legacy retirement | **SG-RET** | Native authoritative; Legacy archived, then removed |

**Rules.** A gate passes only when every condition is met and evidenced (QA-02, QA-10). There are no partial passes and no waivers except by the owner's recorded decision (QA-06). A failed gate returns to the phase that owns the failing condition. Gate reports live in `docs/log/` and list every [U] still open. **No gate contains a workout or run quota** (QA-01). Owner decisions marked [OPEN] are never resolved by a gate; the gate names the decision it waits for.

### 16.2 Gate conditions

**SG-PRE: disposable pre-AT builds** (after P0).

| ID | Condition |
|---|---|
| SG-PRE-01 | P0.1 to P0.8, P0.10 and P0.11 done, including P0.7 N04 owner GO/NO-GO or a dated owner waiver; P0.9 recorded (Environment works, or the approved Option B fallback is recorded) |
| SG-PRE-02 | `unit` green on `main`; `deprecated-fit-guard` and the job-permission check green; `legacy-census-diff` green |
| SG-PRE-03 | Build types exist; `AT_ALLOWED` is false outside `release` (`T-IDN-03`) |
| SG-PRE-04 | Every phone build holds disposable data and shows "PRE-AT · TEST DATA" once the importer exists (ATR-02); no real export is imported before the production-ID build (P4.8) exists |
| SG-PRE-05 | The open-decision list (front matter and section 19) has been reviewed; none was resolved by default |

**SG-BETA: Beta readiness** (inside P10a, after P10a.1 to P10a.7).

| ID | Condition |
|---|---|
| SG-BETA-01 | P1 to P9 done for the Beta scope: Plan, strength session, run with GPX and recovery, steps, Today, progress basics, Me basics, reminders, manual export and restore. LATER rows only if the owner chose them |
| SG-BETA-02 | Production identity in force (P4.8); `T-IDN-01..06` pass; OD-01 and OD-02 recorded |
| SG-BETA-03 | Green: `T-SET-01..08`, `T-PRV-01..09` (`T-PRV-06` only if S-TRIG passed), `T-ATR-01..08`, `T-ATX-01..11`, `T-LGX-01..10` (`T-LGX-06` only if S-TRIG passed), `T-MIG-01..08`, `T-GPS-01..11`, `T-STP-U01..U23`, `T-BKX-01..10`, `T-IDN-01..06`, `T-CI-01..11`, `T-CI-ENV-01..03` |
| SG-BETA-04 | Layer A snapshots and manual export with restore verified on the production build: `T-BAK-A1..A5`, `A9..A11`, `T-BKX-01..05` |
| SG-BETA-05 | One full REHEARSAL-mode transfer (ATX-03) on the production build with fixtures F01 to F09: every checklist item that applies passes; the primary `authority` table is still empty and PRE_AT (`T-ATX-04`); "Reset rehearsal" works, and "Reset test data" works on the primary PRE_AT store |
| SG-BETA-06 | Device protocols logged: S3 (T1 to T4) and `T-STP-D01..D14`. OD-03 decided, or the Health-Connect-only interim recorded with the evidence (P7.1, P7.10) |
| SG-BETA-07 | Steps: the source in use on the production build is Health Connect or "unavailable" with the reason recorded; no overlapping totals (`T-STP-D10`) |
| SG-BETA-08 | Every remaining [U] is listed with its test or the owner's acceptance |

**SG-AT: Authority Transfer.**

| ID | Condition |
|---|---|
| SG-AT-01 | SG-BETA green and unchanged since |
| SG-AT-02 | P10a done: `T-MIG-01..10` including the owner-run RF1 parity (`T-MIG-09`); `T-PRV`, `T-ATR`, `T-ATX-01..11`, `T-LGX-01..10`, `T-BAK-A1..A11` logged; S-VAC and S-QUOTA outcomes recorded; the dry-run preflight (PAT.0) has run on a non-final export |
| SG-AT-03 | G-DISP: all K, UK and AL rows approved (generated count, 70 at the 6 Dec census, LGX-03), and the absent and lossy items acknowledged |
| SG-AT-04 | G-USE complete across the 34 ledger rows; every used-but-missing capability is built, or the owner agreed to pause it |
| SG-AT-05 | OD-12 recorded (D-ENC, G-PRIV per channel, cloud-folder acceptance) **or** scheduled export recorded as deferred (BKX-06); if scheduled export is enabled it has produced at least 3 verified files on the owner's phone (supplementary evidence); at least one verified `complete = true` export exists (ATC-09) |
| SG-AT-06 | Independent restore evidence for both layers (P10a.9) on the Zone-4-signed build: `T-BAK-A1..A11` and `T-BKX-01..05` pass; `T-BAK-B1..B8` each logged PASS, FAIL or INCONCLUSIVE; S-QUOTA recorded; Layer B is labelled proven only if `T-BAK-B3` passed (BKX-08) |
| SG-AT-07 | Step arming: the extended ATC-11 check passes in the final REHEARSAL-mode transfer (`T-STP-D17`); the AT-day rule and late arming behave as specified (`T-STP-D18`, `T-STP-D19`); `T-STP-U21..U23` green; OD-06 (AT-day policy) decided |
| SG-AT-08 | Key custody verified: two offline encrypted copies (owner attestation); the production certificate digest matches `PRODUCTION_CERT_SHA256` |
| SG-AT-09 | OD-01, OD-02, OD-04, OD-05, OD-06, OD-09, OD-12 decided; OD-03 decided if a fallback is needed; any not decided is explicitly accepted as not blocking, in writing |
| SG-AT-10 | Zero open defects in import fidelity, provenance, authority or restore; zero split items in the final export's dry run |
| SG-AT-11 | G-AT: the owner's approval and the cutoff date, recorded |
| SG-AT-12 | The Legacy shutdown checklist exists and its positive control is logged (P10a.12, ATX-14); the dry-run preflight report of PAT.0 is in hand |

**SG-NB: post-AT Native-only Beta** (after PAT).

| ID | Condition |
|---|---|
| SG-NB-01 | PAT done; `AT_COMPLETE` (ATX-02c: `authority.state = AUTHORITATIVE` and every post-commit task DONE); receipt and two Legacy copies archived |
| SG-NB-02 | The parity sheet after AT equals Legacy's screens for imported history |
| SG-NB-03 | A post-AT snapshot and a manual export verified, and a scheduled export if OD-12 allows it; a non-destructive restore test into the rehearsal store (BKX-09) and the authority matrix (`T-ATR-05`) re-run after AT |
| SG-NB-04 | STANDARD imports are add-only: `T-PRV-02` and `T-ATR-08` re-run; a second Legacy export tested if one exists |
| SG-NB-05 | Steps count from the cutoff from the recorded source; no overlapping totals; no pre-cutoff `steps_day` row changed (`T-STP-U13` plus a post-AT query of provenance) |
| SG-NB-06 | Native-only daily use has begun with Legacy frozen and its background activity shut down (ATC-12 attestation with the `T-LEG-D01` evidence, PAT.5); problems are logged; no sync exists |
| SG-NB-07 | P10b items the owner approved are done; the rest are recorded as not needed |
| SG-NB-08 | Findings are in `docs/ENGINEERING_DECISION_LOG.md`; any change to architecture, safety, data integrity, the authority model or the critical path triggers a plan revision instead (freeze rule) |

**SG-R1C: Release 1 candidate.**

| ID | Condition |
|---|---|
| SG-R1C-01 | Release 1 scope complete: Plan, strength session, run with GPX and recovery, steps, Today, progress basics, Me basics, backup and Legacy import, reminders; P11 decisions made with dispositions |
| SG-R1C-02 | P12.1 to P12.7 done |
| SG-R1C-03 | Device protocols re-run on the release build: steps (`D02` to `D07`, `D11`), GPS (S3 subset), backup Layer A and the non-destructive checks of BKX-09 (Layer B restore proof is the pre-AT record of P10a.9) |
| SG-R1C-04 | Ledger: 34 rows, each with a disposition and evidence; none open without an owner-recorded decision |
| SG-R1C-05 | D-ENC implemented as decided under OD-12 (the decision itself is due before SG-AT-05); Layer B status final; OD-10 statement recorded |
| SG-R1C-06 | Every [U] is settled or printed as an accepted limitation in the release notes |
| SG-R1C-07 | No known data-loss or double-count defect is open |

**SG-CUT: cutover acceptance.**

| ID | Condition |
|---|---|
| SG-CUT-01 | SG-R1C green |
| SG-CUT-02 | Observation period complete. Its length is OD-11 [OPEN]; the recommendation is at least 14 consecutive days of Native-only use (a period, not a quota of workouts) |
| SG-CUT-03 | Integrity: the audit export shows no unexplained repair; every import was add-only; the parity sheet repeated equal |
| SG-CUT-04 | Backup and restore acceptance on the release build: a Layer A restore into the rehearsal store or onto a second install passes (never a destructive restore over real data, BKX-09); scheduled exports verified if enabled; the Layer B outcome documented |
| SG-CUT-05 | Feature parity: every ledger row closed (used rows present in Native, or paused by the owner) and every absent or lossy disposition executed |
| SG-CUT-06 | The owner's explicit approval |

**SG-RET: Legacy retirement.**

| ID | Condition |
|---|---|
| SG-RET-01 | SG-CUT green |
| SG-RET-02 | The final Legacy exports are archived in two independent locations, with hashes recorded |
| SG-RET-03 | Native backup and restore verified recently on the release build |
| SG-RET-04 | Every absent-field and preference-key disposition (all K, UK and AL rows; generated count) is recorded and executed |
| SG-RET-05 | Observation period complete |
| SG-RET-06 | The Legacy reference source stays in the repository as the golden-test oracle; `oracle-diff` is green (D25) |
| SG-RET-07 | G-RET: the owner's explicit approval and authority to uninstall |

### 16.3 What each gate requires from the phases

| Gate | Phases and tasks that must be done |
|---|---|
| SG-PRE | P0 |
| SG-BETA | P1, P2a, P2b, P3, P4 (including P4.8), P5, P6, P7 (P7.1 to P7.4, P7.7 to P7.10; P7.5 and P7.6 only as OD-03 directs), P8, P9, P10a.1 to P10a.7 |
| SG-AT | The above, plus P10a.8 to P10a.11 |
| SG-NB | PAT (PAT.0 to PAT.5), P10b (approved items) |
| SG-R1C | P11 decisions, P12.1 to P12.7 |
| SG-CUT | P12.8 and the observation period |
| SG-RET | P12.9 |

### 16.4 Step-tracking conditions at a glance (R4)

| Gate | Step conditions |
|---|---|
| SG-PRE | `deprecated-fit-guard` green; spike builds only |
| SG-BETA | SG-BETA-06 and SG-BETA-07; `T-STP-U01..U23` green; `T-STP-D01..D14` logged |
| SG-AT | SG-AT-07 (arming, AT-day policy, uncovered intervals); `T-STP-U19` import exactness |
| SG-NB | SG-NB-05 |
| SG-R1C | SG-R1C-03 re-run on the release build; Android 12 and 13 statement |

### 16.5 Acceptance, evidence, risks

**Acceptance.** Each gate report lists every condition with its evidence link and result, and every remaining [U]. **Evidence.** `docs/log/` gate reports, CI URLs, the owner's recorded approvals. **Risks.** Owner time at SG-AT (G-DISP, G-USE, RF1, rehearsal) is the most likely delay; the order in section 14 starts those items early. **Rollback.** Before PAT a failed gate costs only time. After PAT the model is fix-forward (P1 7.8).

---


---

# Part II — Authoritative resolutions and amendments to sections 1–16

# Sections 1–16 — approved amendments and authoritative interpretation

**Applies to:** `01_SECTIONS_1-4_INTEGRATED.md`, `02_SECTIONS_5-9_INTEGRATED.md`, and `03_SECTIONS_10-16_CLEAN.md`.  
**Authority:** the 13 December 2026 owner decision record. The amendments below supersede conflicting draft wording; they do not silently decide the items listed as open in Section 19 of this integration pack.

## Section 1–4 — product, architecture and system direction

| Location | Reconciled direction |
|---|---|
| §1 product scope | AERUNO is a private, single-user Android app for personal use. Public release, Play Store distribution, commercial operation and multi-user features are outside the present scope. Android platform requirements, permissions, signing, storage and backup-transport limits still apply. |
| §1 approval rule | No proposal, default or owner-controlled choice is approved by silence. A dated owner decision is required. A-02, A-03 and A-04 are approved; A-01 (whole-plan approval/freeze) was approved by the owner on 13 December 2026. |
| §§1–2 delivery stages | Keep the four stages: Native Beta with Authority Transfer; Release 1 candidate; cutover acceptance; Legacy retirement. Legacy retirement is a distinct final stage after cutover acceptance and two verified archives. The read-only Legacy reference remains available as a golden-test source. |
| §2 architecture | Path A — Kotlin + Jetpack Compose remains the selected architecture. Legacy remains frozen and separate. No dual-writing or continuous Legacy sync is introduced. After a verified Authority Transfer, Native is the sole system of record. |
| §2 owner decisions | Carry forward D11 as decided. D23: Room stores portable settings/data; DataStore stores device-local state. D24: one historical migration/Authority Transfer, no ongoing sync. D25: Legacy retirement is separate. D26: both AERUNO-managed backups and Android Auto Backup are retained. |
| §§2–3 visual direction | Forest identity, the approved font set, Variant C ×1.14 and the session-pill timer face Option 2 remain established decisions. Theme support is not limited to one permanent palette: Old Money Light is the first finished theme, with an extensible foundation for later light and dark themes. |
| §3 source/build baseline | The prototype currently builds with `com.aeruno.nativeprototype`; that ID is temporary. It is not the production ID and the current debug APK is not a real-data build. The exact production ID remains open and must be selected before P4.8 and before any real-data build. |
| §4 plan authority | Updating documents alone does not approve the plan. A-01 was explicitly approved on 13 December 2026; M0 is authorised, and M0 entry gates must pass before P1 begins. |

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

PL-01–PL-11, PL-16, PL-19–PL-23 and PL-34 are approved mechanical corrections. PL-09 is addressed by superseding the old temporary H1–H5 notes and status wording through this integration layer; those old notes are retained in the source file for audit history, not physically deleted. PL-12 is approved through A-02. PL-13, PL-14, PL-15, PL-17, PL-24–PL-28, PL-30–PL-32 are approved with the corresponding owner-approved GC/EP decisions. PL-18 is not applied while Option A remains selected. PL-29’s proposal to leave file sync LATER is overridden by C-03: L21 is DROP. PL-33 is closed by the recorded A-01 approval; the remaining owner decisions and evidence gates stay open.

## Section 16 — stages and gates

- A-01 is approved and M0 is authorised. SG-PRE remains the entry gate for P1. P0.7 must contain the N04 phone result or a recorded owner waiver. Option A requires the Environment approval path tests before the production signing path is used.
- SG-AT includes P10a.12. Its final G-AT decision is recorded last, after the other required checks; PAT.0 is a read-only preflight that runs before SG-AT closes.
- SG-AT rehearsal uses R-A and the production-ID/production-signed build, but a separate rehearsal store. It never writes the production authority record.
- SG-NB records deferred feature-dependent work as “awaiting feature”.
- SG-R1C uses the final R1 feature ledger and also requires the P11 decisions before closure.
- SG-CUT requires at least 14 consecutive days of Native-only observation (OD-11), followed by the owner’s acceptance. This is an accepted requirement, not evidence already completed.
- SG-RET is separate and later: cutover acceptance, two verified archives, field dispositions, and owner retirement approval must all be complete.

---

## Change-control boundary

These amendments reconcile the approved decisions. They do not close the open owner/evidence items in `REMAINING_OWNER_APPROVALS.md`, authorise production identity/signing, real-data builds, Authority Transfer, cutover, Legacy retirement or P1 product implementation before SG-PRE. The detailed source sections remain the source for all unaffected requirements and test definitions.


---

# Part III — Current section 17: feature ledger

# AERUNO Native — Section 17: final owner-approved feature ledger

**Status:** dispositions approved 13 December 2026; implementation not started/verified by this ledger.


## 17.1 Rules
| ID | Rule |
|---|---|
| LED-01 | <!--count:feature_rows-->34 rows, numbers L1–L34 stable. No row is added, merged, renumbered or removed. |
| LED-02 | Dispositions are owner-approved: R1, LATER or DROP. |
| LED-03 | State remains Open until the acceptance criteria and evidence are complete. A disposition is not evidence of implementation. |
| LED-04 | LATER and DROP are recorded by the owner's dated decisions. Silence is not approval. |
| LED-05 | G-USE remains open: if the owner actually uses a feature scheduled later/dropped, review that use explicitly before Authority Transfer. |
| LED-06 | A row closes only on its acceptance criteria plus logged evidence. UI completion alone closes nothing. |
| LED-07 | Dropping a feature never drops its historical data. K, UK and AL dispositions are separate and remain subject to G-DISP/G-RECOV. |
| LED-08 | Counts are generated from this table. The accepted disposition counts are <!--count:feature_R1-->23 R1, <!--count:feature_LATER-->7 LATER and <!--count:feature_DROP-->4 DROP. |

### 17.2 Owner-approved ledger
“Beta” continues to mean required before SG-BETA under the detailed gate tables. Data identifiers remain as defined in LGX-11. The feature names, task IDs and detailed acceptance criteria below preserve the reviewed ledger; approved amendments are folded into the affected rows.

| L | Feature | Disp. | Beta | Tasks | Depends on | Data | Acceptance criteria |
|---|---|---|---|---|---|---|---|
| 1 | Today dashboard | R1 | yes | P7.7 | L3, L7, L13, L15 | AL20 | Every day state renders; "no data" never shown as 0; view-model test per state; owner phone check |
| 2 | Readiness score | R1 | yes | P9.6 | L3, L15; P1.7 | K01, K29, K36–K38, M16, M17 | Equals oracle on F07 at fixed date (`T-MIG-02`, `T-LGX-07`); override persists |
| 3 | Plan, plan list, day view | R1 | yes | P1.1–P1.6, P2b, P4.3–P4.6 | D12, D22 | M03, M05–M08, M22, AL19 | E12 numbers 15/20/20/16% reproduce; `MonthGrid` cases pass; imported plan equals Legacy; owner phone walk-through |
| 4 | Plan generator, onboarding | R1 (default plan first) | yes | P4.2, P9.1–P9.3 | P1.7 | M02, M04, AL11 | Equals oracle; onboarding runs once and not again after restore |
| 5 | Plan builder | R1 | yes | P9.4 | L4 | M03 | Only `vplan`-valid plans saved; builder walk-through |
| 6 | Smart Week | R1 | yes | P9.5 | L3, L4 | AL19, M07, M08 | Equals `coachcalc` goldens; preview, apply, undo; hand edits preserved |
| 7 | Workout session, sets, progression | R1 | yes | P5.1–P5.3, P5.6 | L3 | M05, M12–M14, K31–K33 | Equals oracle on F06; process death loses no logged set; provenance on rows |
| 8 | Timers, wake lock | R1 | yes | P5.4, P5.5 | L7 | K02, K03 | Rest cue within logged tolerance with screen off; monotonic-clock tests |
| 9 | Hands-free player | LATER | if used | P11.1 | P5, P6.9 | K32, AL04 | Owner deferral record; or set count, rest, voice checklist |
| 10 | Exercise library (108; 62 pictured) | R1 | yes | P4.1, P5.7 | image licence (U-V11-8) | K06 | All 108 load; search and detail work; licence recorded before SG-R1C |
| 11 | Online library (opt-in) | LATER | if used | P11.2 | INTERNET permission (owner) | AL08 | Deferral record; or opt-in, offline fallback |
| 12 | Swap exercise | R1 | if used | P4.4, P5.8 | G-USE | M22, AL01 | Swap survives restart; AL01 disposition executed. If unused, still built before SG-R1C or deferred by owner |
| 13 | GPS run tracking | R1 | yes | P6.1, P6.3–P6.7, P6.10 | S3, D20, D21 | K04, K11, K12, K17, K24, K26, K27, AL02 | T1–T4 met; `T-GPS-01..11`; 30 min screen-off run; recovery sheet per class |
| 14 | Run summary, PRs, route, share, GPX | R1 (share in R1, not Beta) | yes, except share | P6.2, P6.8, P8.4 | L13 | M09–M11, K30 | Oracle parity; GPX equals persisted points; routes flagged `legacy_decimated`; share image rendered from persisted run data; bitmap size/palette checks; privacy note on route depiction; owner phone share test |
| 15 | All-day steps | R1 | yes | P7.1–P7.5, P7.9, P9.9 | OD-03/04/05/06, S2 | K39, K40, K08, AL03 | 12.2.14 criteria 1–9 |
| 16 | Progress, history, analytics | R1 | yes | P8.1, P8.2, P8.5 | L7, L14, L15 | M21, K34, K35 | Integers exact, floats 1e-9; parity sheet equals Legacy |
| 17 | Body map and heat | LATER | if used | P8 (if used) else P11.3 | G-USE | K29, UK02 | Deferral record; or recovery/volume parity |
| 18 | Weekly review card | LATER | if used | P8 (if used) else P11.4 | G-USE | K39 input | Deferral record; or oracle parity and share |
| 19 | Streaks and goals | R1 | yes | P1.3, P8.3 | L3, L15 | K24, K40 | Streak equals Legacy on F04 and on RF1 |
| 20 | Backup export and import | R1 | yes | P1.11, P3.6, P4.7, P9.10–P9.12, P10a.1, P10a.7–P10a.9 | OD-12, G-PRIV | UK01, UK03 | §8.7 and §9.10 acceptance |
| 21 | File sync | DROP | no | none | none | AL06, AL13 | Owner-approved drop: no separate sync; backup/export/restore covers the current private single-user need |
| 22 | Storage safety, migrations | R1 | yes | P3.1–P3.5, P3.9, P3.10, P10a.6 | S-VAC, S-TRIG | AL17, M01 | `T-PRV-01..09`, `T-BAK-A2/A3`; no destructive migration; recovery screen |
| 23 | Notifications and nudges | R1 | yes (reminders) | P7.8, P9.7 | permission | K08, K09, K15, K28 | Fires once; re-armed after boot, time change, restore; nudge goldens |
| 24 | Widgets | LATER | if used | P11.5 | L15 | AL05, K09 | Deferral record; or reads `steps_day` only |
| 25 | Voice cues | R1 | yes | P6.9 | L13 | K10, AL04 | Cue at each km and interval change; audio focus device check |
| 26 | App icon picker | DROP | no | P11.6 | owner | AL07 | Owner-approved drop; no icon picker |
| 27 | Run weather | LATER | if used | P11.7 | network and location (owner) | AL09 | Deferral record; or opt-in forecast |
| 28 | Settings, theme foundation, appearance and FX controls | R1 settings + multi-theme foundation + FX controls; full Glass Studio editor DROP | yes | P2a.1, P2a.3, P9.8 | D13 (approved multi-theme direction) | K13, K14, K16, K18–K23, K25, UK07–UK09, AL12, AL15 | Old Money Light is the first finished theme; theme architecture supports later light/dark themes; basic appearance/FX controls round-trip; full Glass Studio editor is excluded; unverified Legacy theme values remain in import metadata pending mapping approval |
| 29 | Help layer | LATER | if used | P11.8 | P9 | AL10, UK04–UK06 | Deferral record; or contextual help checklist |
| 30 | Loading gate | DROP (platform splash) | no | none (P2a replaces) | owner | none | Owner-approved drop; use the native Android splash screen |
| 31 | Offline / PWA | DROP (native is offline) | no | none | owner | cache only | Owner-approved drop; native Android app provides offline behaviour |
| 32 | Android shell | R1 | yes | P2a.4 (edge-to-edge, insets, predictive back, refresh-rate observation), P12.1, P12.3 | S5 | none | Edge-to-edge, insets, predictive back on phone (refresh-rate request implemented or recorded as not requested with device observation) |
| 33 | Motion | R1 | yes | P2a.1, P12.1 | K21, K23 | K21, K23 | Reduce-motion honoured; motion-token checklist; reduce-motion switches every token to its reduced form |
| 34 | Build and CI tooling | R1, continuous | yes | P0, P12.6 | OD-07, OD-08 | none | `T-CI-01..11`, `T-CI-ENV-01..03` (or recorded fallback), release dry run |

### 17.3 Disposition summary

| Disposition | Count | Rows |
|---|---:|---|
| R1 | 23 | L1–L8, L10, L12–L16, L19, L20, L22, L23, L25, L28, L32–L34 |
| LATER | 7 | L9, L11, L17, L18, L24, L27, L29 |
| DROP | 4 | L21, L26, L30, L31 |
| **Total** | **34** | All rows accounted for |

C-01 through C-06 are now recorded. L21 file sync is DROP (C-03), not LATER. L28 retains normal theme/skin capability and FX controls; only the separate full Glass Studio editor is dropped. L28’s first finished theme is Old Money Light; the architecture must support later light and dark themes. C-02 LATER items may be revisited only through a recorded usage/scope decision. G-USE remains open. Feature drops do not decide the 70 Legacy data-field dispositions.

D12 requires Manage Plan V05.2.1 to be revised to match approved Plan logic and metrics before approval; it is not an additional feature disposition. L14 share-image details are owned by P6.8. L32 shell and L33 motion obligations are assigned to the tasks shown above.


---

# Part III — Section 18: full risk register and current amendments

## 18.1 Detailed baseline risk register (12 December source)

The following risk register is retained as the detailed risk baseline. The 13 December approved amendments immediately following it control any conflicting mitigation, scope, rating or evidence wording.

## 18. Risk register
Severity/likelihood H, M, L are estimates [I]. "Gate" = latest gate at which the risk must be mitigated or accepted in writing. All mitigations are planned, none verified.

### 18.1 Data integrity
| ID | Risk | S/L | Mitigation | Detect | Gate |
|---|---|---|---|---|---|
| R17 | Database corruption or failed Room migration | H/L | DAT-02, DAT-03, snapshots, pre-migration copy | `T-BAK-A2/A3`, migration tests | SG-BETA |
| R-TRIG | Provenance triggers unavailable or lost on swap/migration | M/L | Repository rule is primary; S-TRIG; LGX-13 | `T-PRV-06`, `T-LGX-06` | SG-BETA |
| R-ROLLBACK | Restore silently rewinds authoritative data | H/L | 7.7 matrix, pre-restore snapshot, journalled swap, loss preview | `T-ATR-05/06`, `T-ATX-10` | SG-BETA |
| R16 / R-TZ | Zone, DST, midnight errors | M/M | Local dates, injected clock, ATC-10, owner review of near-midnight runs | `T-ATR-01`, `T-PRV-09`, `T-STP-U10..U12` | SG-AT |
| R-SPOOL | Run points lost or duplicated (spool, drain, barrier) | H/M | GPS-09–GPS-14, T1, T4 | `T-GPS-02`, `07..11`, S3 | SG-BETA |

### 18.2 Migration and authority
| ID | Risk | S/L | Mitigation | Detect | Gate |
|---|---|---|---|---|---|
| R5 | Silent fidelity loss | H/M | Registers K/UK/M/AL, preview, oracle, RF1 | `T-MIG-02/04/05/09` | SG-AT |
| R-REAL | Real export differs from fixtures | H/M | P3.12 early dry run | S-REAL | SG-AT |
| R-SHAPE | `wtLog`/nudge shape wrong | M/M | Characterisation before ID freeze (**T-MIG-03 sits at P10a but IDs freeze at P3.11; GC-11 moves it to P1.9**) | `T-MIG-03` | P3.11 |
| R-OLD | Older backup version refused | L/L | MIG-10; export from current Legacy | `T-MIG-01` | SG-AT |
| R-ATTR / R-PLAN-REL | Plan-relative logs attributed to wrong programme or imported late | M/M | LGX-08, R-ATTR, `undatable_late`, AT-only reps | `T-LGX-08`, `T-ATR-08` | SG-AT |
| R-CENSUS | Unknown Legacy key or store missed | M/L | AST census job, unknown-key retention | `T-LGX-01` | SG-BETA |
| R-AT-STEP | AT-day steps wrong, partial or mis-labelled | M/**H** | STP-22–STP-26, OD-06; **`armed_at_utc` meaning must be fixed: GC-07 (CF-24)** | `T-STP-U21/U22`, `D18`, `D19` | SG-AT |
| R-LEGACY-SVC | Legacy service keeps running or is revived | M/M | ATX-13–ATX-16, PAT.5, positive control | `T-LEG-D01` | SG-NB |
| R-AT-HUMAN | Owner uses Legacy between export and commit | M/L | Same-day proposal, ATC-12, typed confirmation. Residual: undetectable | attestation | PAT |
| R-AT-PARTIAL | Crash after commit leaves tasks incomplete | H/L | `at_post_commit` resume; `AT_COMPLETE` derived | `T-ATX-05/06` | SG-AT |

### 18.3 GPS and steps
| ID | Risk | S/L | Mitigation | Detect | Gate |
|---|---|---|---|---|---|
| R1 / R22 | OEM kill, gappy run, restart without location | H/M | Foreground service from visible UI, explicit gaps, recovery sheet | S3, `T-GPS-06` | SG-BETA |
| R13 | Android FGS, alarm, targetSdk 36 rules | M/M | No exact alarms; minimal permissions | S3, S5, device | SG-BETA |
| R2 / R21 | Steps wrong or unavailable; no attribution on device | H/M | Health Connect aggregate, one source per day, `no_data` | `T-STP-U01..U23`, `D01..D14` | SG-BETA |
| R-SIDELOAD | Sideloaded build gets no Health Connect grant or no Layer B restore | H/M | Test first (`D01`, `T-BAK-B3`); Layer B never relied on; OD-03 reopens | `D01`, `B3` | SG-BETA / SG-AT |
| R-FIT-DEP | Deprecated Fit API enters through shared artifact | M/L | STP-01–STP-03, CI guard | `T-CI-06`, `T-STP-U17` | SG-PRE |

### 18.4 Backup, privacy, security
| ID | Risk | S/L | Mitigation | Detect | Gate |
|---|---|---|---|---|---|
| R-QUOTA | Auto Backup quota (2 MB vs 25 MB docs) | M/M | Logical payload, shedding, BKX-07 | S-QUOTA, `T-BAK-B6/B7` | SG-AT |
| R-SCHED | Scheduled export silently stops | H/M | Freshness state, catch-up, banner | `T-BAK-A6/A7` | SG-NB |
| R-BKINVALID | Truncated or partial file accepted | H/L | BKX-01 validity contract | `T-BKX-01..05` | SG-BETA |
| R-CLOUDSYNC / R-PRIV | Plaintext health/route export uploaded; routes expose home | H/M | OD-12, G-PRIV, schedule off by default; Legacy export copies are plaintext with GPS (BKX-05) | `T-BKX-06` | SG-AT |
| R-PASS | Encryption passphrase lost with the backup | H/L | Owner custody note; snapshots remain | encrypted round trip | SG-AT |
| R-SINGLE | All copies on one phone (schedule deferred) | H/M | ATC-09 verified complete export; owner stores off-device (attestation) | ATC-04/09 | SG-AT |
| R25 / R6 | Key lost or unstable: no in-place update | H/L | Two offline copies, IDN-13, `ADOPT LINEAGE` path | `T-IDN-02/05` | SG-BETA |
| R-KEYLEAK | Signing key leaks | H/L | Zone 4 or local signing; never in Gradle job | `T-CI-08` | P4.8 |
| R20 / R24 | Untrusted ZIP runs with write or secret; overwrites Legacy oracle | H/M | CI-01–CI-19. **Open today: apply workflow has no branch filter or protected paths [V §3]** | `T-CI-01..11` | SG-PRE |
| R14 | Personal data or key in public repo | H/L | Deny-list, RF1 private | key guard | continuous |

### 18.5 Cutover, delivery, product
| ID | Risk | S/L | Mitigation | Gate |
|---|---|---|---|---|
| R23 / R8 | Feature silently lost; parity creep | H/M | §17 rules, G-USE | SG-AT, SG-R1C |
| R-CUT | Retirement before Native is proven; no way back after AT | H/L | SG-CUT, observation (OD-11), two Legacy archives, fix-forward | SG-RET |
| R-GATE | Dependency cycles or unmeetable gate text stall delivery (CF-02, 03, 05, 06). The cycle check of 12 Dec finds 3 cycles in the text as written and none after GC-01/GC-02 [S, static] | H/H | Approve GC-01–GC-05 (§23.4) before P0 | SG-PRE |
| R-SIGNB | Local-signing fallback (OD-02 B) has no approval gate and no Zone-4 page: a ZIP-derived build could be signed without review | H/L | Path B signing record and BUILD-AFFECTING check (GC-05); owner signs only reviewed artifacts | SG-BETA |
| R-COUNT | Hand-typed counts drift (QA-12 has no owner task today) | M/M | P0.8 count script (GC-12) | SG-PRE |
| R-OWNER | Owner time: S2/S3, G-DISP, G-USE, RF1 | M/H | Start early (§20.3) | SG-AT |
| R7 | No tests or local builds today | H/H | P0 | SG-PRE |
| R15 | One reference device | M/H | Emulators, OD-10 statement | SG-R1C |
| R9 | Stale documents mislead | M/H | P0.6, §23.2 precedence | SG-PRE |
| R3 / R4 / R11 / R18 | Glass cost; type clipping; accessibility; theme contrast | M/M | S1, font-scale tests, P12.1 | SG-R1C |
| R10 / R19 | Design drift; design-first delay | M/M | D16 Compose-first; G01 references | per slice |
| R12 | Toolchain churn (Gradle version conflict CF-08) | M/M | Pin at P0.2 | SG-PRE |
| R-LIC | Exercise image or font licence unresolved | M/L | Owner/licence review | SG-R1C |


## 18.2 Current approved amendments (13 December 2026)

# Section 18 — risk register amendments

The original risk register remains the detailed baseline. Apply these amendments to it; all H/M/L ratings remain estimates, not measured probabilities.

| Risk ID / area | Updated risk statement | Mitigation / control now approved | Evidence still required |
|---|---|---|---|
| R-QUOTA | Android Auto Backup has an externally imposed quota; cited Android documents in the baseline plan conflict (25 MB vs 2 MB). | No artificial 200 MB ceiling for AERUNO-managed local backups and no fixed 1/2 MB AERUNO-wide payload cap. Preserve verified local/manual full exports. Layer B must not silently truncate and claim complete; label an incomplete cloud payload and direct the owner to a verified full export. | S-QUOTA and actual device/transport testing. Effective quota is not yet known. |
| R-CLOUDSYNC / R-PRIV | A route or health export placed in a synced folder can expose sensitive location/history. | Local snapshots include routes; manual export asks each time; scheduled export remains disabled until configured; any export that may sync is encrypted; raw GPS is excluded from Android Auto Backup and device-to-device payload; audit/transfer logs never contain coordinates. | OD-12 destination/settings and round-trip/wrong-passphrase test if encryption is enabled. |
| R-SIGNB | Local signing lacks the selected Environment approval gate. | Option A is the approved signing path: offline key, two independent encrypted copies, GitHub Environment with required owner approval. Option B is contingency only if Option A tests fail or the owner changes the decision. | T-CI-ENV-01..03; no production key or signing procedure is currently validated by debug CI. |
| R-AT-STEP | Transfer-day steps can be misclassified if permission/step access began after cutoff or was interrupted. | Persist start of the current unbroken observed grant separately from the STAGE probe. If arming was not before cutoff, mark the day partial; do not combine Legacy and Native portions. | T-STP-U21/U22, D18/D19 and production-build rehearsal. |
| R-GATE | Older section text has dependency cycles and stale owner-status wording. | GC-01/02 dependency corrections are approved; other accepted GC/PL corrections are listed in Section 22–23. A-01 is approved and frozen; preserve all other open decisions. | Re-run graph and reference checks on the final integrated text; don't treat the 12 Dec static report as a post-integration pass. |
| R-THEME | A one-palette implementation could make future light/dark themes require a broad redesign, or Legacy themes could be mis-mapped. | Old Money Light first; theme-role/token architecture must support later light and dark themes. Keep ordinary appearance/FX controls; drop only the full Glass Studio editor. Preserve unverified Legacy theme values in import metadata. | Theme-token design review, settings export/restore tests, migration preview for old theme values. |
| R-FEATURE-SCOPE | Optional-feature decisions or feature use could be silently lost. | Ledger dispositions are approved (23/7/4); G-USE remains open. A feature disposition never disposes of its Legacy data fields. | P11 decisions and usage check before SG-AT/SG-R1C as specified by the gates. |
| R-CUT / R-LEGACY | Legacy could be retired before Native data and backup integrity are proven. | Legacy remains frozen and available through cutover acceptance. Require at least 14 consecutive days Native-only observation, two verified Legacy archives, reviewed absent-field dispositions and explicit G-RET. | Native-only observation, integrity/parity evidence, restore verification and owner retirement approval. |

Do not delete the baseline risk rows that are not changed here. Add the above as the current disposition for the affected risks.


---

# Part IV — Current section 19: owner-decision register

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
| A-01 | **APPROVED / FROZEN (13 December 2026)** | Owner explicitly approved the complete reconciled v1.2 plan in chat. M0 authorised; P1 remains gated by SG-PRE. | 13 December 2026 |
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
| EP-08 | YES — apply approved GC-01–GC-17 corrections; GC-09 is closed by the owner’s A-01 approval. |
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


---

# Part IV — Current section 20: milestones and gates

# Section 20 — reconciled milestones, order and gates

**Planning status:** the order below is the reconciled sequence under the A-01-approved and frozen v1.2 baseline. It is not a release date estimate. M0 is authorised; P1 and later work remain gated by SG-PRE.

## 20.1 Milestone sequence

| Milestone | Work | Entry | Exit | Owner action / note |
|---|---|---|---|---|
| M0 — Baseline and safety | P0.1–P0.11; include count-generation work in P0.8; include `DELETE.txt` guard work in P0.4; owner N04 gate P0.7. | A-01 approved; approved GC corrections recorded; repository baseline captured. | SG-PRE | Record N04 phone result or dated waiver; run required update/security and signing-Environment checks. No product feature work before this gate. |
| M1 — Domain, theme foundation and shell | P1.1–P1.13, P2a.1–P2a.7, P2b.1–P2b.6. | P0.3; P0.11 before P1.8/P1.9. | E12 fixtures and approved P2b interaction. | S1 performance comparison; G01 Task 1/2 reference retained; revise Manage Plan before approval. Old Money Light first, theme architecture extensible. |
| M2 — Persistence and provenance | P3.1–P3.12. | M1 dependencies; S4, S3-core, S2h-core. | Schema/data review (SDR), export registry and P3 tests. | Provide RF1; final field mapping remains open until preview. |
| M3 — Plan slice | P4.1–P4.9. | P2b, P3.1–P3.4, S5. | Production-ID build. | G-ID exact value and G-KEY Option A route/tests must be ready before P4.8. No real data while production identity/signing is unverified. |
| M4 — Train | P5.1–P5.8. | P4.3–P4.4. | P5 acceptance. | Complete phone session checks. |
| M5 — Run | P6.1–P6.10. | P3.3, P2a and S3. | T1–T4 evidence and run acceptance. | S3 protocol; apply D20/D21; P6.8 share card/PNG task and privacy note. |
| M6 — Steps and Today | P7.1–P7.10. | P0.5, P1.12, P3.3. | Unit-level step contracts; transfer-only D17–D19 rehearsal evidence moved to P10a.11. | S2/S2h series; OD-03/04/05; no premature fallback choice. |
| M7 — History, settings and backup engines | P8.1–P8.5, P9.1–P9.12. | P5.3, P6.2, P7.4. | Oracle parity; backup validity/refusal tests. | OD-12 remains off/deferred unless policy is recorded. Layer A is full recovery route; Layer B is supplementary. |
| M8 — Beta readiness | P10a.1–P10a.7. | M3–M7. | SG-BETA. | Rehearsal on production identity/signed build, separate rehearsal store. |
| M9 — Pre-transfer | P10a.8–P10a.12. | SG-BETA. | SG-AT. | G-USE, G-DISP/G-RECOV, G-PRIV, OD-06, OD-09, OD-12 or recorded deferral; two encrypted key copies. G-AT recorded last. |
| M10 — Authority Transfer | PAT.0–PAT.5. | PAT.0 runs before SG-AT closes; PAT.1–PAT.5 only after SG-AT and G-AT. | `AT_COMPLETE`. | Owner performs the actual transfer. Before commit, abort safely; after commit, resume post-commit tasks/fix forward. |
| M11 — Native-only Beta | P10b.1–P10b.4. | PAT. | SG-NB. | Native-only observation; Legacy remains frozen. Feature-dependent future work is marked “awaiting feature”. |
| M12 — Release 1 candidate | P11.1–P11.10 and P12.1–P12.7. | SG-NB. | SG-R1C. | Follow §17 R1 scope; all P11 optional-feature choices must be recorded; OD-10 evidence status shown honestly. |
| M13 — Cutover acceptance | P12.8 and observation. | SG-R1C. | SG-CUT. | At least 14 consecutive days of Native-only observation, backup/restore/parity evidence and explicit owner acceptance. |
| M14 — Legacy retirement | P12.9 and retirement procedure. | SG-CUT. | SG-RET. | Two verified Legacy archives, absent-field dispositions, restore verification, and explicit G-RET. Retire the installed Legacy app only; retain the source reference. |

## 20.2 Gate ordering corrections

1. P10a.5 (wizard with dry-run) → PAT.0 read-only preflight against a non-final export and candidate date → preflight report in hand → SG-AT conditions → G-AT recorded last → PAT.1 onward.
2. P7.9 closes on unit tests and `T-STP-U21..U23`; transfer-specific D17–D19 evidence is collected in P10a.11 (SG-AT-07), not required to close the earlier step implementation phase.
3. P7.10 device log records D01–D14; D17–D19 are explicitly deferred to the production-build rehearsal.
4. P9.12 must refuse scheduled export until OD-12 policy is recorded. That refusal path can be tested/closed while scheduling remains disabled. Enabling or encryption is not silently inferred.
5. P1.9 includes P1.7 and runs T-MIG-03 before P3.11 locks import identity.
6. P12.7 depends on P11 decisions. A feature that cannot be delivered because a dependency is not yet available is recorded “awaiting feature”, not “not needed”.
7. SG-R1C scope is the R1 set in §17, with SG-R1C-04 controlling completion. The high-level list in the old gate table is only a summary.
8. SG-PRE-01 explicitly includes P0.7 N04 phone result or the owner’s recorded waiver.

## 20.3 Immediate order after A-01

A-01 is closed and the M0 baseline is in progress. Continue from the live repository checkpoint; do not replay completed tasks solely because this historical sequence lists them.

1. Finish P0.6 active-document supersession and T-LGX-10 evidence.
2. Reconcile P0.4 workflow-level preflight-to-apply evidence; its implementation and adversarial tests are present, but end-to-end workflow execution remains unverified.
3. Complete P0.7 N04 owner phone GO/NO-GO or a dated waiver. Do not infer it from CI.
4. Complete P0.9 Environment reviewer/public-repository tests. Option B is a contingency only if Option A fails and the fallback is explicitly recorded.
5. Assemble the condition-by-condition SG-PRE evidence report. Proceed to P1 only after SG-PRE passes.

## 20.4 Owner long poles and dependencies

- Start the S2/S2h and S3 device series early enough to inform OD-03 and GPS/step implementation.
- Prepare the redacted migration fixture RF1 before identity freeze; resolve 70 K/UK/AL dispositions from the actual preview.
- Select the exact production ID before P4.8.
- Keep scheduled exports off until OD-12 is recorded.
- Do not perform Authority Transfer until all gates are green and the owner explicitly records G-AT.


---

# Part V — Section 21: full evidence register and current update

## 21.1 Detailed evidence and unverified register (12 December source)

This is the underlying evidence register. Its evidence labels remain historical unless confirmed by the 13 December update below. The later repository/build observations and Stage 1 commit record in the current update are the current baseline.

# AERUNO Native — Master Development Plan v1.2 — PART 3, section 21
## 21. Evidence register and unverified register (updated 12 Dec 2026; independent-review changes preserved, second-read additions marked)
Supersedes, once reviewed, `SUPPORT/UNVERIFIED_ITEMS_AFTER_PART2_AUDIT.md` and the change log's [U] table (kept as history).

### 21.1 Executed checks and independently verified evidence [S]
| EV | What | Result |
|---|---|---|
| EV-01 | `unzip -z` on the **full-repository baseline archive** used for the source inspection (not the incremental Part 3 `update.zip`) | Comment `11d0327e3b9743de2c1ec1767a4772034864b1d8` (reported by the Part 3 author) |
| EV-02 | `sha256sum` of that **full-repository baseline archive** | `23e4b0338559ff39439a258b46b5bf6742c937f3e23262dc0ca2df9939171769`; 599 files, 691 entries (reported by the Part 3 author) |
| EV-03 | `sha256sum -c` of `UPDATE_SHA256SUMS.txt` and the plan checksum list | no mismatch |
| EV-04 | Source facts re-read | 10 Kotlin files, 1,153 lines; Kotlin 2.3.0, AGP 8.13.2, BOM 2026.05.00, Haze 1.7.2; CI Gradle **8.13**; `allowBackup="false"`; no wrapper; no `FEATURE_LEDGER.md` or decision log |
| EV-05 | Legacy counts | 69 web JS, 15 Java, 16 `*.test.js` |
| EV-06 | `node tests/*.test.js` on a scratch copy of `legacy-reference`, Node v22.23.5 | **16 pass, 0 fail.** Not CI; not Legacy's Node 20 |
| EV-07 | Python/grep checks on the plan documents | see consistency report §C |
| EV-08 | Independent live GitHub verification on 12 Dec 2026: read `main` branch and compare `f96535a1d9c10e1f6a95aa979db76d7d0804e8bf` to `11d0327e3b9743de2c1ec1767a4772034864b1d8` | `main` points to `11d0327e3b9743de2c1ec1767a4772034864b1d8`; compare is `ahead` by 2, `behind` by 0; 26 changed paths, all `.md` or `.txt`. No application source or workflow path changed. [S; GitHub branch and compare API: https://github.com/opkillerbg-dev/Aeruno-Native-beta/compare/f96535a1d9c10e1f6a95aa979db76d7d0804e8bf...11d0327e3b9743de2c1ec1767a4772034864b1d8] |
| EV-09 | Inspect the incremental Part 3 ZIP uploaded for this review (`update (1).zip`) | SHA-256 `cec18a19fef708a8e5eb0433496f93e84035179926386a8486d834503314f68f`; 15 ZIP entries (10 files), no corrupt member, duplicate path or symlink; ZIP comment is empty. This is not the full-repository baseline archive in EV-01/02. [S; local ZIP inspection] |
| EV-10 | **Second full read (12 Dec 2026, Claude):** `02_SECTIONS_5-9_INTEGRATED.md` lines 1–56 (front matter, ambiguities), 189–234 (5.7, 5.8) and 271–1013 (§6–§9 and the temporary blocks); `03_SECTIONS_10-16_CLEAN.md` lines 1–1386 (§10–§16), every table cell read in full, no truncation, at the commit of EV-01/EV-08. §1–4: targeted lines only (3, 9, 53, 73–79). §5 outside 5.7/5.8 not re-read | Report: `SUPPORT/PART3_SECOND_READ_REPORT_S6-15.md`. A reading, not a test [S: reading logged; results are findings, not proof of absence] |
| EV-11 | `SUPPORT/PART3_GRAPH_CHECK_SCRIPT.txt` run on file 03 (Python 3, sandbox) | Task-Needs graph: 145 tasks, 0 cycles (confirms the 14.2 claim at task level). With the cross-references of §14–16 as written: **3 cycles** (G-AT↔SG-AT; PAT.0→G-AT→SG-AT→PAT.0; P7.9↔P10a.5). With GC-01/GC-02 applied: 0 cycles. The extra edges are the author's reading of the text |
| EV-12 | `ref_check` over §1–16 (Python 3, sandbox) | 145 tasks defined, none cited-but-undefined; no K/M/AL/UK ID beyond its range; stale phrase "six UK keys" found once (F09); `BKX-2` hit is `U-BKX-2` |

**Not executed:** Android or Gradle build, CI workflow, instrumented test, device protocol, Health Connect, GPS, migration, backup/restore, SAF provider, Python UI tests, Legacy census, or any `T-*` test of this plan. EV-10 to EV-12 read and check documents; they run no test of the plan. GitHub was queried only for the live `main` ref and the commit comparison recorded in EV-08; no build or runtime evidence was obtained.

### 21.2 Evidence from earlier passes (not repeated unless listed above)
[D] here means reported by an earlier author: 6 Dec AST census and graph script; 29 Nov G01 QA hashes and visual-pack hashes; Android and GitHub documentation fetched 3–5 Dec (re-check at the phase that depends on it).

### 21.3 Unverified register
All remaining open items below are [U]. U-SRC-1 and U-SRC-4 are retained as closed historical IDs for traceability to Appendix E; their closure evidence is EV-08. Evidence for remaining items goes to `docs/log/` (QA-10).

**Source, CI, identity, tooling**
| ID | Unverified | Method (specific) | Blocks |
|---|---|---|---|
| U-SRC-1 | **CLOSED — EV-08:** live `main` was verified at `11d0327…` on 12 Dec 2026 | GitHub branch lookup and commit comparison; repeat at P0.1 only if `main` moves before work starts | none (recheck at P0.1 if branch has moved) |
| U-SRC-2 | Historic: two `f96535a` archives identical | Per-file hash manifest; or retire as superseded by new baseline | nothing |
| U-SRC-3 | Legacy tests pass in CI (local pass: EV-06) | `oracle-diff` on pinned Node (CI-18) | P0.11 |
| U-SRC-4 | **CLOSED — EV-08:** the GitHub comparison from `f96535a…` to `11d0327…` lists 26 changed paths, all `.md` or `.txt`; no application source or workflow path changed | GitHub compare result, checked 12 Dec 2026; P0.1 should still record its own fresh baseline diff | none for this historical comparison |
| U-CEN-1 | Census CI job absent | Build tool and `legacy-census-diff`; `T-LGX-01` | P1.8, P1.9 |
| U-CEN-2 | Cross-file constants resolved by hand | Constant propagation or reviewed allow-list | P0.11 |
| U-CEN-3 | Real export has unpredicted keys | P3.12 on RF1 | P10a.1 |
| U-CI-1 | Section 11 controls do not exist | `T-CI-01..11` on a throwaway branch | SG-PRE |
| U-CI-2 | Environment with reviewers works; repo public | `T-CI-ENV-01..03` | OD-08, P4.8 |
| U-CI-3 | Newer stable connect-client | Check releases page; pin | P0.2 |
| U-CI-4 | Secret scanning / push protection available | Owner reads repository security settings | P0.1 |
| U-CI-5 | `ARYA_PAT` present | Owner reads secret names only | P0.9 |
| U-CI-6 | Owner's ZIP generator behaviour | Apply a test ZIP through preflight, or owner supplies it | P0.4 |
| U-ID-1 | Package and certificate assertions | `T-IDN-01..06` | SG-BETA-02 |
| U-ID-2 | `namespace` independent of `applicationId` | First build with new ID | P0.4 |
| U-ID-3 | Owner has a computer for keys | Owner answer | P4.8 |
| U-QA-1 | Emulator infrastructure, including Health Connect flow | S4: run `connected` job once | P0.2, P3 |
| U-QA-2 | Need for Turbine, Robolectric, Konsist | S4 decision record | P0.2 |
| U-QA-3 | Screenshot-test tool | Choose or record manual | P2a |

**Legacy device and data meaning**
| ID | Unverified | Method | Blocks |
|---|---|---|---|
| U-LEG-1 | Installed Legacy ID | `adb shell pm list packages` | optional ATX-18 |
| U-LEG-2 | `run-as` can read both stores | S-RECOV, read-only | P10a.4 |
| U-LEG-3 | Revoke + force stop survives reboot; commands detect service | `T-LEG-D01` with positive control | SG-AT-12, PAT.5 |
| U-LEG-4 | `FLAG_STOPPED` readable and accurate | `T-LEG-D02` | nothing |
| U-LEG-5 | Stopped app receives no broadcasts on this Android | part of `T-LEG-D01` | PAT.5 |
| U-LEG-6 | Route/summary pairing tolerances | RF1 + `T-LGX-03` | P10a.1 |
| U-MIG-1 | Meaning of `brain` s/e/o | Read readiness source; `T-MIG-02` | P10a.2 |
| U-MIG-2 | Meaning of `ncp` | Trace widget payload; read RF1 | P10a.2 |
| U-MIG-3 | `nud` object shape | Read `AxNudge.clean`; `T-MIG-03` | P1.9, P3.7 |
| U-MIG-4 | `wtLog` cleaning rules | `T-MIG-03` | P3.11 (CF-21) |
| U-MIG-5 | Meaning of `h<n>` | Characterise `cnt()` in `plan-ui.js` | P10a.2 |
| U-MIG-6 | `axLite` relation to `v2Fx` | Source trace; loss preview; owner | P10a.4 |
| U-MIG-7 | PR-list engine location | Source trace; `T-MIG-02` | P8.4 |
| U-DAT-1 | Architecture-test tool | Decide when writing `T-PRV-05` | P3 |
| U-DAT-2 | SQLite provenance triggers | S-TRIG; `T-LGX-06` | P3.9 |
| U-APP-1 | Timers need a service under Doze | Screen-off device test | P5.4 |
| U-APP-2 | Alarm kind for reminders | Device lateness test | P9.7 |

**Steps** (device protocols §13.3)
| ID | Unverified | Method | Blocks |
|---|---|---|---|
| U-STP-01–03 | SDK extension ≥20; on-device steps appear; sideloaded grant | `D01`, `D02` | SG-BETA-06 |
| U-STP-04 | Deduplication and priority order | `D09` | SG-BETA-06 |
| U-STP-05 | Bucket/range semantics, DST | `D11` | SG-BETA-06 |
| U-STP-06 | Background read | S2h, only if OD-05 yes | P7.3 |
| U-STP-07 | Health Connect vs raw sensor | `D02` shadow | OD-03 |
| U-STP-08 | Sensor counts with no listener | S2-02 (`D04`) | OD-03 |
| U-STP-09 | Android 12/13 behaviour; unavailable state | `D08`, `D16` on device, else API 33 emulator and "not testable" | OD-10 |
| U-STP-10 | Recording API on mobile | `D15` (S2r), if allowed | OD-03 |
| U-STP-11 | Battery per path | `D13` | OD-03 |
| U-STP-12 | Cleared Health Connect data | `D12` | SG-BETA-06 |
| U-STP-13 | Continuity across reboot, Doze | `D05`, `D06` | SG-BETA-06 |
| U-STP-14 | connect-client with this toolchain | P0.2 compile | P7.2 |
| U-STP-15 | Early-hours retroactive read on AT day | `D18` | SG-AT-07, OD-06 |
| U-STP-16 | Legacy shutdown holds across reboot | `T-LEG-D01` | PAT.5 |
| U-STP-17 | Late arming stores `partial` | `D19` | SG-AT-07 |
| U-STP-18 | Fallback FGS/OEM rules and permissions | Verify docs + device when OD-03 chooses | P7.5 |
| U-STP-19 | Re-prompt after repeated denial | `D07` | P7.3 |
| U-STP-20 | Process killed on revocation | `D07` | P7.4 |
| U-STP-21 | Platform timestamps near midnight | `D11`, `D14` | SG-BETA-06 |

**Added by the second read (12 Dec 2026)**
| ID | Unverified | Method | Blocks |
|---|---|---|---|
| U-STP-22 | The app can persist the first observed continuous `READ_STEPS` grant (`device.steps.armed_since_utc`, GC-07) and it survives process death, reboot and revocation/re-grant as specified | `T-STP-U21/U22` extended; `T-STP-D18`, `T-STP-D19` on the production build | SG-AT-07 |
| U-SIGN-1 | Signing path B works end to end on the owner's computer (pinned `apksigner`, digest check, signing record) | `T-CI-07B` dry run with a throwaway key; needs U-ID-3 answered | P4.8 if OD-02 = B |
| U-SHELL-1 | Preferred-refresh-rate request: effect on the owner phone and whether to request it (V11 row 32 [U]) | P2a.4 device observation, recorded | SG-R1C |
| U-SHARE-1 | Run share image: content (route drawn or not), privacy statement, bitmap size | P6.8 design note and owner device check | SG-R1C |
| U-CNT-1 | The count-generation script is deterministic and fails on a seeded mismatch | P0.8 acceptance AC1–AC6 (§23.8) | SG-PRE |
| U-GATE-1 | Approved gate corrections remove the cycles from the integrated text | Re-run the graph check on the integrated plan; log the result | final integration |

**GPS, authority, backup**
| ID | Unverified | Method | Blocks |
|---|---|---|---|
| U-GPS-1 | fsync cost; `spool_sync_s`; T1 | S3-core, `T-GPS-02/07` | P3.11, P6.4 |
| U-GPS-2 | Spool recovery behaviour | `T-GPS-07..11` | SG-BETA-03 |
| U-GPS-3 | Restarted service reads location | S3 | P6.5 |
| U-ATX-1 | State machine and recovery | `T-ATX-01..11` | SG-BETA-03 |
| U-ATX-2 | Read automatic time/zone settings | Instrumented at P10a.5 | ATC-10 |
| U-ATX-3 | Certificate lineage; rotation | Rotated test key at P4.8 | ATX-17 |
| U-ATX-4 | 120 min, 24 h, 5 s thresholds | P1.13, S3-core | P1.13 |
| U-ATX-5 | Rehearsal isolation on production build | `T-ATX-04` on device | SG-BETA-05 |
| U-BKX-1 | Validity and gate behaviour | `T-BKX-01..10` | SG-BETA-03 |
| U-BKX-2 | Real SAF providers (rename, partial sync) | Owner device per provider used | P9.11 |
| U-BKX-3 | Layer B restore on hand install; signature dependence; quota behaviour | `T-BAK-B1..B8` | SG-AT-06 |
| U-BKX-4 | SQLite version; cloud quota | S-VAC, S-QUOTA | P3.5, SG-AT-02 |
| U-BKX-5 | Encrypted export, if chosen | round-trip and wrong-passphrase tests | SG-AT-05 |
| U-BKX-6 | Lint on missing `fullBackupContent` | First CI lint | P10a.8 |
| U-BKX-7 | Nothing transfers cross-platform (Android 16 QPR2) | QPR2 device check, else record "not testable" | SG-R1C-06 |
| U-ALL | Every proposed test and device check | Run at its phase | per phase |

**V11 Appendix 4 items that sections 1–16 do not register**
| ID | Unverified | Method | Blocks |
|---|---|---|---|
| U-V11-1 | Haze blur compiles, renders, performs | CI build, N04, S1 | P2a |
| U-V11-2 | Variant C clipping at font 1.3/2.0 | Compose layout test, phone | P2a |
| U-V11-3 | Rhythm tiles ≥48 dp, mis-tap ≤2%, gesture zones | bounds test, 70-tap protocol, both nav modes | P2b, D22 |
| U-V11-4 | Room + KSP + Robolectric on Kotlin 2.3 / API 36 | S4 CI build | P0.2, P3.1 |
| U-V11-5 | Navigation versions, predictive back | S5 | P2a.4 |
| U-V11-6 | Swipe-from-recents, `ApplicationExitInfo`, battery-saver fixes, FGS start rules | S3 | P6 |
| U-V11-7 | Wrapper jar can be produced | P0.9 | P0.9 |
| U-V11-8 | Licences: exercise images, display-font scaling | Owner or licence review | P4.1, SG-R1C |
| U-V11-9 | Older-device users exist | Owner answer | OD-10 |


## 21.2 Current evidence update (13 December 2026)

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


---

# Part V — Sections 22–23: detailed traceability and governance with current amendments

## 22.1 Detailed requirement traceability and crosswalk baseline (12 December source)

This material retains the underlying requirement-to-task-to-test-to-gate maps and audit findings. The 13 December current traceability amendments below control any outdated status, task mapping or count.

# AERUNO Native — Master Development Plan v1.2 — PART 3, sections 22–23
## 22. Requirement traceability and crosswalks
### 22.1 Method
Chain: requirement → task → test or check → acceptance gate. Gate codes: PRE, BETA, AT, NB, R1C = SG-*. **T-** = proposed test, none run. **R:** = review or inspection (weaker than a test; listed so it is visible). **O:** = owner attestation or decision. A range row (`REP-01..REP-07`) covers every ID in it. Coverage generated: **229 requirement IDs defined in table form in sections 1–16, all mapped** [S: script]. The mapping itself is an author judgement [I] and needs independent review. Requirements stated only in prose are not counted.

### 22.2 Requirement → task → test → gate
| Requirement | Task | Test / check | Gate |
|---|---|---|---|
| SET-01 | P3.4 | T-SET-03 | BETA |
| SET-02 | P1.8 | T-SET-01 | PRE |
| SET-03 | P1.8 | T-SET-01,T-SET-03 | BETA |
| SET-04 | P1.8 | T-SET-05 | BETA |
| SET-05 | P1.8,P3.4 | T-SET-04 | BETA |
| SET-06 | P3.2 | T-PRV-02 | BETA |
| SET-07 | P3.6 | T-SET-02 | BETA |
| SET-08 | P10a.1 | T-SET-08,T-MIG-04 | AT |
| SET-09 | P9.7,P10a.7 | T-SET-07 | BETA |
| SET-10 | P3.9 | T-SET-06 | BETA |
| SET-11 | P1.8 | T-SET-03 | BETA |
| SET-12 | P1.8,P9.12 | T-BKX-06 | BETA |
| DAT-01 | P1.4,P3.1 | T-PRV-09 | BETA |
| DAT-02 | P3.10 | T-BAK-A3,T-BAK-A5 | BETA |
| DAT-03 | P3.2 | R: recovery-screen check | BETA |
| DAT-04 | P3.3 | T-BAK-A8,T-ATX-06 | BETA |
| DAT-05 | P3.1 | T-PRV-03 | BETA |
| DAT-06 | P3.3,P7.4 | T-STP-U09,T-STP-U19 | BETA |
| DAT-07 | P6.4 | T-GPS-07 | BETA |
| PRV-01 | P3.1 | T-PRV-05 | BETA |
| PRV-02 | P3.2 | T-PRV-01 | BETA |
| PRV-03 | P3.2 | T-PRV-05 | BETA |
| PRV-04 | P3.2 | T-PRV-02 | BETA |
| PRV-05 | P3.2 | T-PRV-07 | BETA |
| PRV-06 | P3.2 | T-PRV-05 | BETA |
| PRV-07 | P3.9 | T-PRV-06 | BETA |
| PRV-08 | P8 | R: schema review | BETA |
| PRV-09 | P1.9 | T-PRV-01 | BETA |
| PRV-10 | P1.9 | T-PRV-01 | BETA |
| PRV-11 | P10a.1 | T-PRV-02 | NB |
| PRV-12 | P10a.1 | T-PRV-01,T-MIG-08 | AT |
| PRV-13 | P3.2,P10a.1 | R: audit_event assertion | BETA |
| PRV-14 | P1.9 | T-LGX-02 | BETA |
| REP-01..REP-07 | P10a.6 | T-PRV-04 | BETA |
| REP-08..REP-11 | P10a.6 | T-PRV-03 | BETA |
| ATR-01 | P10a.5 | T-ATX-01 | BETA |
| ATR-02 | P4.7 | R: marker and filename check | PRE |
| ATR-03 | P4.8 | T-ATR-07,T-IDN-03 | PRE |
| ATR-04 | P10a.5 | T-ATR-04 | BETA |
| ATR-05 | P10a.5 | T-ATR-03,T-ATR-04 | BETA |
| ATR-06 | P10a.7 | T-ATR-05 | BETA |
| ATR-07 | P1.10 | T-ATR-02,T-STP-U13 | AT |
| ATR-08 | P10a.5 | T-ATR-03 | BETA |
| ATR-09..ATR-11 | P10a.7 | T-ATR-05,T-ATR-06 | BETA |
| ATR-12 | P3.1,P10a.5 | T-ATX-03,T-STP-U23 | BETA |
| ATR-13 | P10a.5 | T-ATX-04 | BETA |
| ATR-14 | P1.13 | T-ATX-02,T-ATX-07 (EP-01) | AT |
| ATC-01 | P4.8,P10a.5 | T-IDN-05 | AT |
| ATC-02 | P10a.5 | T-ATR-04 | AT |
| ATC-03 | P10a.5 | T-MIG-01 | AT |
| ATC-04 | P10a.5,PAT.1 | O: two copies | AT |
| ATC-05 | P10a.4 | T-MIG-05; O: G-DISP | AT |
| ATC-06 | P1.10,PAT.0 | T-ATR-02 | AT |
| ATC-07 | P8.5 | T-MIG-09 | AT |
| ATC-08 | P10a.10 | O: G-USE | AT |
| ATC-09 | P9.10,P10a.9 | T-BAK-A1; O: OD-12 | AT |
| ATC-10 | P10a.5 | T-ATR-01; O: zone | AT |
| ATC-11 | P7.9 | T-STP-D17..D19 | AT |
| ATC-12 | P10a.12,PAT.5 | T-LEG-D01; O | NB |
| ATC-13 | P10a.5,PAT.2 | O: typed phrase | AT |
| ATC-14 | P10a.5 | T-GPS-10,T-ATX-08 | AT |
| MIG-01 | P4.7,P10a.1 | T-MIG-01 | AT |
| MIG-02 | P10b.1 | O: G-RECOV | NB |
| MIG-03 | P10a.1 | T-MIG-07,T-LGX-05 | AT |
| MIG-04 | P10a.4 | T-MIG-04,T-MIG-05 | AT |
| MIG-05 | P10a.1 | T-MIG-04 | AT |
| MIG-06 | P8,P10a.2 | T-MIG-02 | AT |
| MIG-07 | P10a.3 | T-MIG-02,T-MIG-09 | AT |
| MIG-08..MIG-09 | P10a.4 | R: preview and report check | AT |
| MIG-10 | P3.7 | T-MIG-01 | BETA |
| MIG-11 | P1.9 | T-PRV-01 | BETA |
| MIG-12 | P1.9 | T-LGX-02,T-LGX-03 | BETA |
| BAK-01 | P3.5,P3.6,P9.11 | T-BAK-A1..A11 | AT |
| BAK-02 | P10a.9 | T-BAK-B1,T-BAK-B3 | AT |
| BAK-03..BAK-04 | P3.6 | T-BAK-A4,T-BAK-A5 | BETA |
| BAK-05 | P3.6 | T-BKX-01..05 | BETA |
| BAK-06 | P3.6,P10a.8 | R: no secrets/coordinates scan | AT |
| BAK-07 | P9.11 | T-BAK-A6,T-BAK-A7 | AT |
| BAK-08 | P9.11,P9.12 | T-BAK-A8 | AT |
| BAK-09 | P3.5 | T-BAK-A11 | BETA |
| BAK-10 | P10a.7 | T-BAK-A9 | BETA |
| BAK-11 | P9.12 | T-BKX-06 | AT |
| IDN-01..IDN-03 | P4.8 | T-IDN-01..06; O: G-ID,G-KEY | BETA |
| IDN-04..IDN-06 | P0.4 | T-IDN-01 | PRE |
| IDN-07..IDN-08 | P0.10,P4.8 | T-CI-08,T-IDN-02 | BETA |
| IDN-09..IDN-10 | P4.8 | T-IDN-03,T-IDN-05 | BETA |
| IDN-11 | P7.9 | T-STP-D17 | AT |
| IDN-12 | P4.8,P10a.9 | R: build provenance in gate log | AT |
| IDN-13 | P4.8 | T-IDN-06 | BETA |
| CI-01..CI-09 | P0.4 | T-CI-01..05,T-CI-07 | PRE |
| CI-10 | P0.4,P0.10 | T-CI-08 | PRE |
| CI-11 | P0.10 | T-CI-06 | PRE |
| CI-12 | P0.2 | R: version review | PRE |
| CI-13..CI-14 | P0.6,P0.10 | R: guard and settings check | PRE |
| CI-15 | P0.4 | T-IDN-01 | PRE |
| CI-16..CI-17 | P0.4 | T-CI-02,T-CI-09,T-CI-10 | PRE |
| CI-18 | P0.11 | oracle-diff run | PRE |
| CI-19 | P0.4 | T-CI-11 | PRE |
| GPS-01..GPS-02 | P6.4,P6.5 | T-GPS-04,T-GPS-05 | BETA |
| GPS-03 | P6.1 | T-GPS-01,T-GPS-03 | BETA |
| GPS-04 | P3.3,P6.8 | T-BAK-A8 | BETA |
| GPS-05 | P6.5 | R: permission check; S3 | BETA |
| GPS-06 | P6.6 | T-GPS-06 | BETA |
| GPS-07..GPS-08 | P6.3 | R: GPX fake; dependency check | BETA |
| GPS-09..GPS-12 | P6.4 | T-GPS-07..09,T-GPS-11 | BETA |
| GPS-13 | P6.4,P10a.5 | T-GPS-10 | BETA |
| GPS-14 | P6.10 | T-GPS-02 | BETA |
| GPS-15..GPS-16 | P10a.1 | T-LGX-03,T-LGX-05 | AT |
| STP-01..STP-03 | P0.10,P7.2 | T-CI-06,T-STP-U17 | PRE |
| STP-04..STP-12 | P1.12,P7.4 | T-STP-U08..U15 | BETA |
| STP-13..STP-14 | P7.4 | R: offline and stored-field check | BETA |
| STP-15 | P0.5 | T-STP-D10 | BETA |
| STP-16..STP-17 | P1.12 | T-STP-U09,T-STP-U13 | BETA |
| STP-18 | P7.9 | T-STP-D17 | AT |
| STP-19 | P1.2 | T-STP-U20 | BETA |
| STP-20 | P7.7 | R: label check (OD-04) | BETA |
| STP-21 | P1.12 | T-STP-U02..U04 | BETA |
| STP-22..STP-26 | P1.12,P7.9 | T-STP-U21..U23,D17..D19 | AT |
| ATX-01..ATX-02d | P1.13,P10a.5 | T-ATX-01,03,05,06 | AT |
| ATX-03..ATX-04a | P10a.5 | T-ATX-04 | BETA |
| ATX-05 | P10a.5 | T-ATX-08 | BETA |
| ATX-06..ATX-08 | P1.13,P10a.5,PAT | T-ATX-02,07,11 | AT |
| ATX-09..ATX-12 | P1.13,P10b.2 | T-LGX-08,T-ATR-08 | NB |
| ATX-13..ATX-16 | P10a.12,PAT.5 | T-LEG-D01 | NB |
| ATX-17 | P10a.7 | T-ATX-09,T-ATX-10 | BETA |
| ATX-18 | optional | T-LEG-D02 | none |
| BKX-01..BKX-04 | P3.6,P9.11 | T-BKX-01..05 | BETA |
| BKX-05..BKX-06 | P9.12 | T-BKX-06 | AT |
| BKX-07..BKX-08 | P10a.8,P10a.9 | T-BAK-B1..B8,T-BKX-08 | AT |
| BKX-09 | P10a.7 | T-BKX-09 | BETA |
| BKX-10 | P3.9 | T-BKX-10,S-VAC | BETA |
| BKX-11 | P3.6 | T-ATX-09 | BETA |
| LGX-01 | P0.6 | T-LGX-10 | PRE |
| LGX-02..LGX-04 | P0.11,P10a.4 | T-LGX-01 | AT |
| LGX-05..LGX-07 | P1.9 | T-LGX-02,03,09 | BETA |
| LGX-08 | P3.12,P10a.1 | S-REAL,T-LGX-08 | AT |
| LGX-09 | P1.9,P3.1 | T-LGX-09 | BETA |
| LGX-10 | P10a.2 | T-LGX-07 | AT |
| LGX-11 | P12.7 | R: ledger cross-check | R1C |
| LGX-12 | none | R: wording | none |
| LGX-13 | P3.9 | T-LGX-06 | BETA |
| QA-01..QA-02 | all | R: gate report review | all |
| QA-03 | P1.4 | R: injected fakes | PRE |
| QA-04..QA-06 | all | R: gate report review | all |
| QA-07 | P12.7 | R: ledger evidence | R1C |
| QA-08..QA-10 | P0.8 | R: CI history and log template | all |
| QA-11 | P10a.7 | T-BKX-09 | AT |
| QA-12 | P0.8 (**as extended by GC-12; today no task builds the script**, CF-22) | AC1–AC6 of 23.8 when approved; until then R: author-run counts | all |

### 22.3 Owner requirements
| Requirement | Plan | Gate |
|---|---|---|
| Path A | §2, §4 | all |
| D23 | §5, §6; SET, DAT | BETA |
| D24 | §7, §8, §12.3; ATR, ATC, ATX; LGX-12 | AT, NB |
| D25 | §16, §23.5; P12.8, P12.9 | CUT, RET |
| D26 | §9, §12.4; BAK, BKX | AT |
| Production ID before real data | §10; IDN-01; P4.8 | BETA |
| Safe update ZIP | §11; CI | PRE |
| Step requirements R1–R4 | §12.2, §13.3, §15 P7, §16.4 | BETA, AT |
| 34-row ledger, no silent drop | §17 | AT, R1C |
| No workout/run quotas | QA-01; §16 | all |
| Evidence tags; no unrun [S] | QA-02; §21 | all |

### 22.4 Source-plan crosswalk
| V11 | v1.2 |
|---|---|
| Verdict, A, B | §1, §3 |
| C feature inventory; Appendix 3 | §17 |
| D design system | §4, P2a (V11 text still referenced) |
| E architecture, product rules | §4–§7, §15 |
| F background reliability; G data | §5–§9, §12 |
| H CI | §10, §11 |
| I testing | §13 |
| J risks | §18 |
| K milestones; L next actions | §14–§16, §20 |
| Appendix 1 decisions | §19 |
| Appendix 2, 4 evidence, unverified | §21 |
| Appendix 5 crosswalk | §22 |
| "Changes from v1.0" | §23.7 |

**V11 dependency (CF-23).** Sections 12–15 still cite V11 F6–F8, F7a, F14, I2, I4, I6–I10 as normative. V11 therefore stays in `SUPPORT/` and those subsections are normative **by reference only**, where not superseded by v1.2. Preferred fix at final integration: copy them into an appendix.

### 22.5 Audit findings
AUD-C1–C10, D1–D7, E1–E5, F1–F6 → disposition per `SUPPORT/PART2_AUDIT_DISPOSITION_MATRIX.md` and §12.3–12.5. Part 3 does not re-adjudicate them. Residuals found by the Part 3 reviews: CF-02, 03, 24, 25 (see 23.4).

### 22.6 Traceability under the proposed corrections (applies only if approved)
| Requirement | Today | Under the proposal |
|---|---|---|
| STP-22–STP-26, ATC-11, ATX-06 INV-3 | P1.12, P7.9; `T-STP-U21..U23`, `D17..D19` at SG-AT | adds DL-16 (P1.8), `probe_at_utc`; `T-STP-U21/U22` extended; P7.9 closes before the rehearsal, `D17..D19` at P10a.11 (GC-02, GC-07, GC-08) |
| ATX-07, ATX-08 step 0, SG-AT-02, SG-AT-12 | PAT.0 needs G-AT (cycle) | PAT.0 needs P10a.5 and a candidate date (GC-01) |
| BKX-05, BKX-06, OD-12 | P9.12 needs OD-12 | refusal gate closes at SG-BETA; enabling and encryption at OD-12 or deferral (GC-04) |
| IDN-12, BKX-08, SG-AT-06, CI-09 | Zone-4 only | "via the OD-02 path"; path B record and `T-CI-07B` if OD-02 = B (GC-05) |
| MIG-06 `weight_log` identity, M14 | `T-MIG-03` at P10a | `T-MIG-03` in P1.9, before P3.11 (GC-11) |
| QA-12 | no owner task | P0.8 with AC1–AC6 (GC-12) |
| L14 share, L32 refresh rate, L33 motion | no task | P6.8, P2a.4, P2a.1 and P12.1 (GC-10) |
| SG-NB-07, P12.7 | wording, Needs | GC-14, GC-15 |

## 23. Governance, change control and release readiness
### 23.1 Roles
Owner: decides, approves, runs device protocols and PAT. Design partner (ChatGPT): design. Claude: implementation and artifacts, one task card at a time (`AGENTS.md`). Independent reviewer: audits before freeze; approves nothing.

### 23.2 Precedence
1. Newest dated owner decision. 2. `AGENTS.md` safety rules where not superseded (P0.6). 3. v1.2 sections 1–23 (§23.4 readings apply only after approval). 4. Engineering decision log (cannot override 1–3). 5. V11 and historical originals: reference only.

### 23.3 Change control
| ID | Rule |
|---|---|
| GOV-01 | A-01 approved on 13 December 2026; v1.2 is frozen as the baseline. Material amendments require a dated owner-approved decision. P12.10 remains the Release 1 freeze note. |
| GOV-02 | After freeze, findings go to `docs/ENGINEERING_DECISION_LOG.md` (template C.2). |
| GOV-03 | A change to architecture, safety, data integrity, authority model or critical path needs a dated plan revision and owner approval. |
| GOV-04 | IDs (tasks, tests, requirements, decisions, ledger rows) are never renumbered or reused. |
| GOV-05 | A gate condition changes only by revision; skipping one needs a written waiver (QA-06). Waivers never cover an open data-loss or double-count defect. |
| GOV-06 | Work one canonical task per increment in dependency order; require green CI and a task log before marking it complete. |
| GOV-07 | Any schema change ships with migration test and export-registry update in the same change. |
| GOV-08 | A change to package ID, signing or app data needs explicit owner approval. |

### 23.4 Correction register and final dispositions
This section preserves the proposal history from the review process. It is not a statement that all corrections remain unapproved. The owner-approved dispositions and accepted wording are recorded in the dated 13 December decision record and the final status tables below. Class: **M** mechanical; **E** engineering contract, gate or dependency; **O** owner-controlled decision. The detailed proposal history remains in `SUPPORT/PART3_INTEGRATION_PATCH_LIST.md` (PL-xx), and the review findings remain in `SUPPORT/PART3_CONSISTENCY_REPORT.md`.

| GC | CF | Class | Proposal (summary) | Patch |
|---|---|---|---|---|
| GC-01 | 02 | E | PAT.0 needs P10a.5 and a candidate date, **not** G-AT; G-AT is recorded last as SG-AT-11 and is not a prerequisite of SG-AT-11 itself; PAT.1 needs a passed SG-AT and G-AT | PL-14 |
| GC-02 | 03 | E | P7.9/P7.10 close on code, `T-STP-U21..U23` and `D01..D14`; `D17..D19` are logged at P10a.11 (SG-AT-07 already says so); 12.2.14 acceptance 7 moves with them | PL-15 |
| GC-03 | 04 | M | §16.3: SG-AT also needs P10a.12 (SG-AT-12 already requires it) | PL-16 |
| GC-04 | 05 | E | P9.12 Needs OD-12 is read as: the refusal gate closes without it; the encryption path and the enabling of P9.11 wait for OD-12 or its recorded deferral (due at SG-AT-05) | PL-17 |
| GC-05 | 06 | **O** (OD-02) | If key custody is option B: a stated signing procedure, signing record, gate wording "production-signed via the OD-02 path", `T-CI-07B`, `T-CI-ENV-*` recorded N/A. If option A: no change | PL-18 |
| GC-06 | 07 | M | P12 "two-week observation" becomes "observation period per OD-11" (OD-11 stays OPEN) | PL-19 |
| GC-07 | 24 | E | `armed_at_utc` = start of the current unbroken observed `READ_STEPS` grant, persisted device-locally (new DL-16), copied at STAGE; the STAGE probe time is recorded separately as `probe_at_utc` | PL-31 |
| GC-08 | 25 | E, depends on EP-01 | `T-STP-D17`: arm ≥24 h earlier; rehearsal under the same-day invariants; no "next midnight" cutoff | PL-32 |
| GC-09 | 26 | O (plan approval) | Plan frozen by owner approval A-01 (13 December 2026); P12.10 remains the Release 1 freeze note | PL-33 — CLOSED |
| GC-10 | 20 | M | Ledger obligations get task owners: run share image → P6.8; refresh-rate and shell behaviours → P2a.4; motion specs → P2a.1, checklist → P12.1. P8.4 stays PR screens. No new task ID | PL-20–PL-23 |
| GC-11 | 21 | E | `T-MIG-03` characterisation runs in P1.9 (before the P3.11 identity freeze); P1.9 also needs P1.7 | PL-24 |
| GC-12 | 22 | E | P0.8 owns the count-generation script: `tools/plan/generate_counts.py`, acceptance AC1–AC6 (23.8) | PL-25 |
| GC-13 | 27, 12a | O-process | Remove approval-by-silence for G-PRIV channel defaults and other "adopted unless objected" wording (DEC-02, DEC-02a) | PL-12 |
| GC-14 | 15 | E | SG-NB-07: P10b items waiting for a feature are recorded "awaiting feature", not "not needed" | PL-26 |
| GC-15 | 16 | E | P12.7 also needs the P11 decisions | PL-27 |
| GC-16 | 13, 30 | O (ledger, EP-07) | SG-R1C-01 scope is the ledger's Release 1 rows (§17) and SG-R1C-04 governs; P11.9 label for L21 follows the owner's answer | PL-28, PL-29 |
| GC-17 | 33 | E | SG-PRE-01 lists P0.7 (N04 result recorded, or the owner's recorded waiver, D4) | PL-30 |

Mechanical items without a GC (CF-01, 08, 09, 10, 11, 18, 19, 23, 29, 31, 32) are PL-01–PL-11.

### 23.5 Release readiness
Applies to every build that holds real data; items add to §16, they do not replace it.

| ID | Check | From |
|---|---|---|
| RR-01 | Commit SHA, CI run, APK SHA-256, certificate digest recorded | SG-BETA |
| RR-02 | `versionCode` higher than installed; upgrade-over-install tested on a non-authoritative store | SG-BETA |
| RR-03 | Verified complete export taken **before** installing over authoritative data | after PAT |
| RR-04 | Schema change: migration test from every shipped version; no destructive fallback | SG-BETA |
| RR-05 | Export registry complete; guards green | SG-BETA |
| RR-06 | No spike code, test screens or mock labels presented as data | SG-BETA |
| RR-07 | Permission list matches the disclosure text | SG-R1C |
| RR-08 | Known limitations and open [U] printed | all gates |
| RR-09 | Rollback stated: before AT reinstall is allowed; after AT only higher `versionCode` fix-forward or verified restore, never uninstall without an independent verified export | all |
| RR-10 | Licences recorded (fonts, exercise images, libraries) | SG-R1C |
| RR-11 | Post-release: recovery path if the app will not open (snapshot, last export, key custody note) written | SG-R1C |

Stages: Native Beta with AT (SG-PRE → SG-NB), Release 1 candidate (SG-R1C), cutover acceptance (SG-CUT), Legacy retirement (SG-RET). Retirement removes the installed Legacy app only; reference source stays (D25).

### 23.6 Approval and final integration (owner-triggered)
1. Independent review of 1–23. 2. Owner answers the approvals list (`SUPPORT/PART3_APPROVALS_REQUIRED.md`). 3. Apply accepted patches (`SUPPORT/PART3_INTEGRATION_PATCH_LIST.md`) and answers into 1–16 as a dated revision. 4. Apply PL-01–PL-11 (mechanical). 5. Remove temporary blocks (integration status, ambiguities, "Part 3 not started") (CF-18, PL-09). 6. Regenerate counts with the 23.8 script, or by the sandbox method until P0.8 exists, and re-run the graph check (U-GATE-1). 7. Merge into one file; checksum. 8. Owner records approval. Only approved patches are applied. **None of 3–8 is done. v1.2 is not frozen or approved.**

### 23.7 What changed from v1.1
| Area | v1.2 |
|---|---|
| Settings and authority | D23: Room holds portable settings |
| Migration | One global Authority Transfer; add-only supplements; provenance |
| Backup | AERUNO-managed layers plus Auto Backup; validity contract |
| Identity and CI | Production ID/key before real data; four trust zones |
| Steps | Health Connect primary; fallback evidence-gated |
| GPS | Durable spool; four tolerances T1–T4 |
| Roadmap | P10a, PAT, P10b; seven gates; cutover and retirement separated |
| Quality | Device protocols; no quotas; generated counts |

### 23.8 Count-generation script: assignment (QA-12, GC-12, proposed)
Today no task builds it (CF-22): P0.8 creates the ledger and the log template only, and P0.11's "counts are generated" covers the Legacy registry only.
| Item | Proposal |
|---|---|
| Owner task | **P0.8**, extended; Needs P0.1 and P0.11 (the registry counts come from `docs/census/LEGACY_CENSUS.json`) |
| Path | `tools/plan/generate_counts.py` (Python 3 standard library only; not a protected path, so changes go through the preflight) |
| Inputs | the integrated plan file (path fixed at final integration), `AERUNO_HANDOFF/FEATURE_LEDGER.md`, `docs/census/LEGACY_CENSUS.json` |
| Generated counts | ledger rows and dispositions (R1 / LATER / DROP? / closed / deferred / dropped); K, UK, AL, M rows; tasks; graph nodes and edges; requirement IDs and test IDs per family; open [U], OD, G- and EP items |
| Outputs | `docs/log/COUNTS_<date>.md` and `docs/log/COUNTS_LATEST.json`; the block is pasted into every gate report with the script's commit SHA |
| Mode `--check` | exits non-zero when a number in plan prose marked with a count token (`<!--count:key-->N`) differs from the generated value; prose without tokens is listed as "unchecked" |
| AC1 | two runs on the same inputs give byte-identical output |
| AC2 | on the integrated plan it reproduces the author-run counts of this review (34 rows, 23/8/3 dispositions, 145 tasks, 70 K/UK/AL rows) or the differences are explained |
| AC3 | `--check` fails on a seeded mismatch (a copy with 34 changed to 33) |
| AC4 | the gate report template (Appendix C.4) contains the counts block |
| AC5 | runs in under 30 s, no network, no Android dependency |
| AC6 | a CI job calls it; adding the job is a workflow paste by the owner (CI-03), not part of this plan correction |
This section specifies; it adds no code and no workflow. The sandbox checks of EV-10 to EV-12 are not this script.



## 22.2 Current traceability, correction and governance amendments (13 December 2026)

# Sections 22–23 — reconciled traceability, corrections and governance

## 22.1 Feature and count traceability

- The stable feature ledger remains <!--count:feature_rows-->34 rows (L1–L34).
- Owner-approved dispositions are **<!--count:feature_R1-->23 R1 / <!--count:feature_LATER-->7 LATER / <!--count:feature_DROP-->4 DROP**. The previous 23/8/3 count is superseded because C-03 explicitly drops L21 file sync.
- All <!--count:K_UK_AL_rows-->70 K/UK/AL data dispositions remain separate from feature scope and remain open until migration preview/review.
- The current §15 task tables contain <!--count:tasks-->145 task records. The current generator counts <!--count:task_graph_nodes-->145 task nodes and <!--count:task_graph_edges-->184 task-to-task edges in its expressly defined §15 `Needs` subgraph; this is not the broader cross-reference graph in §14–§16.
- The generator finds <!--count:requirement_ids-->260 unique table-defined requirement IDs across its 20 counted families, and <!--count:test_ids-->116 table-defined test IDs. The earlier static review reported 229 requirement IDs mapped and a 146-node/202-edge broader graph on 12 Dec; those historical figures use a different mapping/graph method and are retained for traceability, not substituted into the current counts. Family-by-family definitions and the method are in `docs/log/COUNTS_LATEST.json` and `COUNTS_<date>.md`.
- Current canonical open-item registers contain <!--count:open_U-->96 open [U], <!--count:open_OD-->5 open OD, <!--count:open_G-->7 open G owner gates, and <!--count:open_EP-->0 open EP proposals. These are counts of the §21.3/§19.3/EP definition tables, not proof that device or owner evidence has been completed.
- Requirement/test/task cross-references must be rerun after the actual final section files and this amendment layer are assembled. Do not mark a crosswalk “passed” just because it existed in the old review.

## 22.2 Traceability amendments to carry through

| Requirement/obligation | Authoritative owner/task mapping |
|---|---|
| Settings/theme portability | Room portable settings; export-completeness registry includes any portable theme setting; DataStore stays device-local. |
| `DELETE.txt` | P0.4; ordinary file deletion only; protected paths must be refused. |
| N04 gate | P0.7; owner phone GO/NO-GO or recorded waiver. |
| Count generation | P0.8; `tools/plan/generate_counts.py`; dated Markdown and latest JSON outputs. |
| Environment signing | P0.9; Option A only after required approval tests. |
| Legacy census diff | P0.11/CI-15. |
| Theme roles and motion | P2a.1; Old Money Light first; multiple light/dark variants supported; reduce-motion tokens. |
| Floating navigation / Android shell | P2a.4; edge-to-edge, insets, predictive back and refresh-rate observation. |
| Run share image | P6.8; persisted run to PNG/share sheet; privacy note, bitmap-size/palette test and phone share check. |
| Step arming | P1.8/3.11 and transfer rehearsal; persistent observed-grant start, separate probe timestamp. |
| Migration ID/nudge characterisation | P1.9 and P10a rerun; T-MIG-03 before identity freeze. |
| Scheduled export | refusal gate can pass while OFF; OD-12 must be recorded before enabling. |
| Transfer preflight | PAT.0 depends on P10a.5 and candidate date, read-only; G-AT is recorded last. |
| Transfer rehearsal | R-A separate database; D17–D19 evidence at P10a.11. |
| Release 1 scope | R1 rows in §17; P12.7 also waits for P11 decisions. |
| Cutover | at least 14 consecutive Native-only days before SG-CUT. |

## 23.1 Current precedence

1. Newest dated owner decision in `docs/log/`.
2. `OWNER_APPROVED_INTEGRATION_2026-12-13.md` and this `FINAL_INTEGRATION/` amendment set.
3. Repository safety rules in `AGENTS.md`, except where explicitly superseded by a later owner decision (never use this clause to bypass security).
4. Detailed original v1.2 sections 1–23, read with the amendments above.
5. The V11 passages specifically cited by PL-11 remain normative by reference to `SUPPORT/MASTER_PLAN_v1.1_REFERENCE.md`; all other historical V11/reference material is context only.

Historical checklists, old OPEN labels and pre-answer proposals remain evidence only where a later dated decision has superseded them.

## 23.2 Change control

- **GOV-01:** A-01 was approved on 13 December 2026; v1.2 is frozen as the baseline. Any material scope, architecture, safety, data-integrity or critical-path change requires a dated owner-approved amendment.
- **GOV-02:** after owner approval, non-material engineering findings go to the engineering decision log.
- **GOV-03:** changes to architecture, safety, data integrity, authority model or critical path require a dated plan revision and owner approval.
- **GOV-04:** task, test, requirement, decision and ledger IDs remain stable; never renumber/reuse them.
- **GOV-06:** one implementation card at a time, green CI before a card is counted complete, and a log entry for each card.
- **GOV-07:** schema changes ship with a migration test and export-registry update in the same change.
- **GOV-08:** package ID, signing and app-data changes require explicit owner approval.

## 23.3 GC correction register — current disposition

| GC | Current status | Integration treatment |
|---|---|---|
| GC-01 | APPROVED | PAT.0 read-only preflight needs P10a.5 and candidate date; G-AT recorded last; PAT.1 onward after SG-AT/G-AT. |
| GC-02 | APPROVED | P7.9 unit tests close earlier; D17–D19 evidence moves to P10a.11 rehearsal. |
| GC-03 | APPROVED — mechanical | Add P10a.12 to SG-AT phase list. |
| GC-04 | APPROVED | Scheduled-export refusal path can close while scheduling remains off; enabling/encryption waits for OD-12. |
| GC-05 | NOT APPLICABLE UNDER SELECTED OPTION A | No local-signing path-B patch now. Revisit only if the owner changes from Option A or Option A tests fail and the fallback is recorded. |
| GC-06 | APPROVED — mechanical | Observation length is OD-11, not a silent default. OD-11 is now approved at 14 consecutive days. |
| GC-07 | APPROVED | Separate persisted `armed_at_utc`/DL-16 from STAGE `probe_at_utc` and probe status. |
| GC-08 | APPROVED | Rehearsal follows same-day cutoff; no “next midnight” cutoff. Depends on approved EP-01. |
| GC-09 | CLOSED — A-01 | The owner approved and froze the complete v1.2 baseline on 13 December 2026. |
| GC-10 | APPROVED — mechanical | Assign share image, shell/refresh and motion work to P6.8, P2a.4, P2a.1 and P12.1. |
| GC-11 | APPROVED | Run T-MIG-03 in P1.9 before P3.11 identity freeze, then rerun in P10a. |
| GC-12 | APPROVED | P0.8 owns deterministic count-generation script and outputs. |
| GC-13 | APPROVED THROUGH A-02 | Remove “adopted unless objected” wording; no approval by silence. |
| GC-14 | APPROVED | Use “awaiting feature” for work waiting on a future feature. |
| GC-15 | APPROVED | P12.7 waits for P11 optional-feature decisions. |
| GC-16 | APPROVED WITH C-01–C-06 | Release 1 scope follows the final §17 ledger. L21 is DROP under C-03. |
| GC-17 | APPROVED | SG-PRE-01 includes P0.7 N04 result or a recorded owner waiver. |

## 23.4 PL patch disposition — current reading

- **PL-01–PL-11:** approved mechanical/document corrections; use the exact changes described in the original patch list, except where the later specific decisions below supersede a row.
- **PL-12:** approved through A-02; no approval by silence.
- **PL-13:** approved through EP-01; same-day rule is now an owner-approved requirement, not merely [I].
- **PL-14/PL-15:** approved through GC-01/GC-02.
- **PL-16:** approved mechanical addition of P10a.12 to SG-AT list.
- **PL-17:** approved through GC-04.
- **PL-18:** not applied under current Option A selection; contingency only if Option B is later selected.
- **PL-19:** approved through OD-11; 14 consecutive Native-only days.
- **PL-20–PL-23:** approved mechanical task assignments for run-share image, Android shell and motion/accessibility.
- **PL-24/PL-25:** approved through GC-11/GC-12.
- **PL-26/PL-27/PL-28:** approved through GC-14/GC-15/GC-16.
- **PL-29:** superseded by C-03; L21 file sync is DROP, not LATER.
- **PL-30/PL-31/PL-32:** approved through GC-17/GC-07/GC-08.
- **PL-33:** CLOSED by the owner’s A-01 approval on 13 December 2026; it no longer blocks the plan freeze.
- **PL-34:** approved mechanical update to the dependency-check description. Rerun the check after the final texts are assembled.

## 23.5 Integration/approval state

The 13 December decision record, current feature ledger, section amendments, risks, owner register, milestones, evidence addendum and governance/correction register form the reconciled v1.2 working draft. The original detailed section files are retained as baseline sources and must be read together with the amendment layer. This package is not a claim that every original paragraph was destructively rewritten or that all static checks have been rerun.

**Still required:** independent technical consistency review; rerun graph/reference/count checks against the assembled final text; owner review of unresolved items. A-01 is approved and M0 is authorised. P1 implementation remains blocked until SG-PRE passes. No production identity/signing, real-data build, Authority Transfer, cutover or Legacy retirement is authorised by A-01.


---

# Part V — Remaining owner approvals and evidence

# Remaining owner approvals and evidence — after 13 December decisions

This is the **current** short list. The 12 December `SUPPORT/PART3_APPROVALS_REQUIRED.md` is a historical pre-answer checklist and should not be answered again.

## Owner choices still needed

| Item | What remains |
| OD-01 / G-ID | Select exact production reverse-DNS application ID. |
| OD-03 | After Health Connect S2/S2h phone tests, choose whether any fallback is needed. |
| OD-12 | Record scheduled-export destination, route policy and encryption settings. Keep scheduled export OFF until then. |
| G-USE | Confirm actual feature usage before Authority Transfer; do not silently defer a feature the owner uses. |
| G-DISP / G-RECOV | Review the migration preview and decide dispositions/recovery treatment for the 70 K/UK/AL data fields. |
| G-AT | Much later: approve the actual Authority Transfer date and final transfer run only after all gates pass. |
| G-RET | Much later: approve Legacy retirement only after SG-CUT, two verified archives, field dispositions and restore checks. |
| R-ATTR | Decide only if the migration preview shows multiple active programmes needing attribution. |
| D-D2D | Decide whether a separate full device-to-device payload is actually needed. |
| D13 follow-on | Name and schedule any extra light/dark themes after Old Money Light; no additional theme is committed by this decision. |

## Evidence and work still required

| Item | What must happen |
|---|---|
| N04 / D4 | Owner completes phone check and records GO/NO-GO or dated waiver. |
| S1 | Run the agreed performance comparison; N05 is replaced by this. |
| Option A signing | Pass T-CI-ENV-01..03, create the production key offline only when the secure procedure is ready, keep two independent encrypted copies, and confirm owner approval gate. |
| Android Auto Backup | Run S-QUOTA and real device/transport tests; report actual completeness/limits. |
| Steps/GPS | Run Health Connect, arming continuity, GPS persistence/recovery and phone tests. |
| Migration | Produce RF1 preview; review all 70 K/UK/AL dispositions and any conditional programme attribution. |
| D12 | Revise Manage Plan V05.2.1 to approved Plan logic and metrics before asking for approval. |
| Final document validation | Rerun graph, reference and counts checks against the assembled final text after the P0.8 count generator is available. |
| OD-10 | Android 12/13 remain “supported, device-unverified” until actual evidence changes that status. |
| OD-11 | Complete 14 consecutive Native-only days before cutover acceptance. |

## Decisions already made — do not ask again

Option A signing path is selected (tests pending); same-day/120-minute Authority Transfer rule is approved; R-A separate-store rehearsal is approved; Old Money Light first and multi-theme capability are retained; file sync/app icon picker/loading gate/PWA are dropped; ordinary appearance/FX settings remain; route privacy rules and local backup capacity override are approved; steps source `auto`, source labelling, no initial background-read permission and transfer-day partial-day rules are approved; D20/D21/D22 and C-01–C-06 are answered.


---

# Part VI — Supporting appendices retained from the original draft

# AERUNO Native — Master Development Plan v1.2 — PART 3, appendices
## Appendix A. Shared conventions
**Evidence tags.** [V] read in the repository · [S] executed and logged · [D] documented or reported elsewhere, not re-checked · [O] explicit owner decision · [OR] owner requirement of 4 Dec · [I] recommendation or inference · [U] unknown or untested, with a method in §21. [OPEN] = awaiting the owner.
**Finding status (consistency report).** RESOLVED = settled by evidence or by a mechanical reading in Part 3 that touches no owner-controlled decision (patch still listed); PROPOSED = exact correction written, waits for the owner's answer; OPEN = needs evidence or an owner decision first.
**Words.** *Proposed* = written, never run. *Gate* = SG-*. *Native / Legacy* = AERUNO Native / Arya Fit. *AT, PAT* = Authority Transfer and its owner-run event. *C* = cutoff local date.

| Prefix | Meaning | Home |
|---|---|---|
| SET, DAT, PRV, REP | settings, data, provenance, repair | §5, §6 |
| ATR, ATC | authority rules, preconditions | §7 |
| K, UK, AL, M | Legacy keys, absent items, collections | §5, §8 |
| MIG, BAK | migration, backup | §8, §9 |
| IDN, CI | identity, pipeline | §10, §11 |
| GPS, STP | running, steps | §12.1, §12.2 |
| ATX, BKX, LGX | audit-corrected contracts | §12.3–12.5 |
| QA | quality | §13 |
| P, PAT, SG | tasks, transfer, gates | §15, §16 |
| L1–L34, LED | ledger | §17 |
| R-, R1–R25 | risks | §18 |
| D, OD, G-, EP, GC | decisions, proposals, corrections | §19, §23.4 |
| U-, EV- | unverified, evidence | §21 |
| GOV, RR, CF | governance, readiness, findings | §23, report |
| GC, PL | proposed correction (GC-01–GC-17), integration patch item (PL-01–PL-34) | §23.4, `SUPPORT/PART3_INTEGRATION_PATCH_LIST.md` |
| B-nn, A-nn | approval items | `SUPPORT/PART3_APPROVALS_REQUIRED.md` |

Note: `R1` also means "Release 1" in §17 and step-requirement R1–R4 in §12.2; context decides.

## Appendix B. Test catalogue (all proposed; none run)
| Family | Count | Where | First gate needing it |
|---|---|---|---|
| `T-SET-` | 8 | CI | BETA |
| `T-PRV-` | 9 | CI | BETA |
| `T-ATR-` | 8 | CI | BETA |
| `T-MIG-` | 10 | CI; 09 owner RF1 | BETA |
| `T-BAK-A` | 11 | CI/instrumented/device | BETA |
| `T-BAK-B` | 8 | device | AT |
| `T-BKX-` | 10 | CI/instrumented | BETA |
| `T-ATX-` | 11 | CI/instrumented | BETA |
| `T-LGX-` | 10 | CI | BETA |
| `T-GPS-` | 11 | CI + S3 | BETA |
| `T-STP-U` | 23 | CI | BETA |
| `T-STP-D` | 19 | device | BETA (D17–D19: AT) |
| `T-IDN-` | 6 | CI/device | PRE/BETA |
| `T-CI-ENV-` | 3 | CI + owner | PRE (record) |
| `T-CI-` | 11 | CI | BETA |
| `T-LEG-D` | 2 | device | AT/NB |
Gate-by-gate lists are §16.2. Not tests of this plan: the 16 Legacy Node tests run locally (EV-06). Spikes: S1–S5, S2h, S2r, S3-core, S2h-core, S-VAC, S-TRIG, S-BOOT, S-QUOTA, S-REAL, S-RECOV.

## Appendix C. Record templates
**C.1 Ledger row** (`AERUNO_HANDOFF/FEATURE_LEDGER.md`, P0.8): L#, feature, disposition, state, tasks, acceptance, evidence links, owner decision + date.
**C.2 Engineering decision log:** ID, date, finding, evidence tag, decision, who, affects (IDs), does it trigger GOV-03 (y/n).
**C.3 Device log (QA-10):** date, device, Android + patch, SDK extension, Health Connect version, build, procedure ID, ground truth, PASS/FAIL/INCONCLUSIVE, attachments.
**C.4 Gate report:** gate, commit, build digest, each condition with result and link, open [U], waivers, generated counts, owner line.

## Appendix D. Data-to-feature mapping
Authoritative: LGX-11 table (§12.5) and registers §5, §8. Not duplicated here. §17 "Data" column is its index.

## Appendix E. Map of every [U] line in sections 1–16 (file `MASTER_DEVELOPMENT_PLAN_v1.2_DRAFT_SECTIONS_1-16.md`, baseline of this review)
Checked by script: all 79 lines mapped; each ID exists in §21. The mapping is an author judgement [I].

| Line | ID |
|---|---|
| 13 | definition or procedure text, no open item |
| 91 | U-SRC-2 |
| 104 | U-CI-6 |
| 105 | U-CI-6 |
| 106 | U-CI-2 |
| 128 | U-LEG-1 |
| 172 | definition or procedure text, no open item |
| 175 | U-SRC-1 |
| 211 | U-LEG-1 |
| 284 | U-MIG-1 |
| 292 | U-MIG-2 |
| 298 | U-MIG-3 |
| 330 | U-MIG-1 |
| 493 | U-DAT-1 |
| 494 | U-DAT-2 |
| 512 | U-MIG-4 |
| 649 | U-STP-15 |
| 819 | U-MIG-5 |
| 861 | U-MIG-6 |
| 880 | U-MIG-7 |
| 931 | U-LEG-2 |
| 982 | U-ATX-4 |
| 1024 | U-BKX-2 |
| 1066 | U-BKX-6 |
| 1067 | U-BKX-7 |
| 1072 | U-BKX-3 |
| 1102 | U-QA-1 |
| 1170 | definition or procedure text, no open item |
| 1188 | definition or procedure text, no open item |
| 1236 | U-ID-3 |
| 1286 | U-ID-1 |
| 1288 | U-ID-2 |
| 1311 | U-ID-3 |
| 1315 | U-ATX-3 |
| 1355 | U-CI-3 |
| 1356 | U-CI-4 |
| 1357 | U-CI-5 |
| 1414 | U-CI-2 |
| 1458 | U-GPS-3 |
| 1528 | U-STP-14 |
| 1529 | U-STP-08 |
| 1563 | U-STP-18 |
| 1567 | U-STP-03 |
| 1629 | U-STP-09 |
| 1630 | U-STP-18 |
| 1635 | U-STP-09 |
| 1657 | U-STP-19 |
| 1663 | U-STP-20 |
| 1691 | U-STP-15 |
| 1705 | U-STP-21 |
| 1743 | U-STP-01 |
| 1744 | U-STP-09 |
| 1750 | U-ALL |
| 1824 | U-LEG-3 |
| 1827 | U-LEG-1 |
| 1845 | U-ATX-1 |
| 1859 | U-BKX-3 |
| 1862 | U-BKX-4 |
| 1875 | U-CEN-3 |
| 1876 | U-LEG-2 |
| 1877 | U-LEG-6 |
| 1943 | definition or procedure text, no open item |
| 1964 | U-QA-1 |
| 1972 | definition or procedure text, no open item |
| 1983 | U-STP-09 |
| 1990 | U-STP-10 |
| 2015 | U-ALL |
| 2138 | definition or procedure text, no open item |
| 2154 | U-SRC-1 |
| 2155 | U-QA-2 |
| 2192 | U-QA-3 |
| 2269 | U-APP-1 |
| 2304 | U-STP-14 |
| 2312 | U-STP-01 |
| 2342 | U-APP-2 |
| 2445 | definition or procedure text, no open item |
| 2470 | U-ALL |
| 2511 | U-ALL |
| 2561 | definition or procedure text, no open item |
