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
| 8 | `AGENTS.md` Part 2 still described a repository-credential-free model, restricted the experiment to sample content without device/data features, and limited work to one prototype card; `START_HERE.md` still told agents to retain the prototype ID; the Path A companion described DataStore as tentative settings storage [V] | P0.6 supersedes those prototype-era instructions: no credentials in source or update ZIPs; only the designated signing job receives an Environment secret after owner approval; the frozen v1.2 plan defines product scope and sequencing; Room owns portable settings and DataStore is device-local (D23) |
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
