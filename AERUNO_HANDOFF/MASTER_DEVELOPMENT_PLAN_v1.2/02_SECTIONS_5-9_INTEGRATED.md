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
