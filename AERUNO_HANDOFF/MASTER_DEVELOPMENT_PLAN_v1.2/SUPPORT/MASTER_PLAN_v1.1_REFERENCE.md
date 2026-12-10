# AERUNO Native — Master Development Plan v1.1

**Version:** v1.1, revises v1.0 of 29 Nov · **Status:** PROPOSED for owner approval · **Prepared:** 30 Nov 2026 · **Basis:** direct read of the repository ZIP (667 files), plus a second inspection of workflows and legacy data code for v1.1 · **Scope:** planning only. Nothing was modified, built, committed or zipped.

**Evidence tags:** \[V\] verified in source · \[S\] run in sandbox · \[D\] documented, not rechecked · \[O\] owner decision · \[I\] inference or recommendation · \[U\] unknown or untested.

**Classes used in this plan.** Verified implementation or verified documentation: \[V\], with the file named. Approved design or behaviour: \[O\]. Proposed future work: \[I\]. Unverified assumption: \[U\], also written UNVERIFIED in the ledger with what would prove it (Appendix 4). A test that is written but not run is never marked tested. Only \[S\] results count, and they say what was run.

**Audit coverage.** v1.0 read: `START_HERE.md`, `AGENTS.md`, `README.md`, all native Kotlin, Gradle, manifest and CI files, the handoff docs, the G01 record and canonical-model code, the Visual Reference Pack, Round 2 boards 01–02, and key legacy Java and JS. Added for v1.1: both `apply-update.yml` files (native, and the frozen legacy copy), `delete-files.yml`, `docs/DELETE_FILES_WORKFLOW.md`, legacy `docs/WORKFLOW.md`, legacy `core/data-io.js`, `store.js`, `profile.js`, `docs/onboarding/02_DATA_MODEL.md`, and the gap logic in `RunTrack.java`. Run in the sandbox: 16 legacy Node test files. Not in the repo: any script that generates `update.zip`; secret values (never inspected). Not done: any Android build or device test, Python UI tests, Haze compile check, Round 2 board 03.

## Verdict and current position

**Verdict.** Direction right. v1.1 corrects three v1.0 proposals after the owner review and a second inspection: the branch and pull-request workflow (withdrawn), the P2 dependency (split into P2a and P2b), and the screen workflow (Compose-first). \[I\]

**Right, keep it.**

- Path A native, legacy frozen and working \[O\].
- Workflow: legacy research, HTML spec, Compose rebuild, tests, phone check \[O Path A §1\].
- Evidence tags; no claim without proof.
- G01 Task 1 and 2: canonical day model with fixtures. Best-specified piece we have.
- Legacy engines as oracle: 16 of 16 Node test files pass \[S\].

**Flaws and changes.**

1. **Design-first waterfall (addressed).** Compose-first policy (D16). P2a and P2b separate shell from tracer. Task 3 gets a written spec, domain tests, then Compose.
2. **One screen over-polished (addressed).** HTML freezes after Task 2. A static sketch only for a specific visual doubt.
3. **Logic lives in HTML.** After P1 the Kotlin domain is the authority; HTML carries visuals only.
4. **Riskiest work comes last (addressed).** Spikes S2 and S3 start in P0 with measurable protocols (F7, F8).
5. **No safety net.** No tests, no review gate. The update-ZIP flow stays. v1.1 adds a pre-flight test gate or a last-green tag as options (F13, D15, D17), not branches.
6. **Big-bang cutover (addressed).** Three stages and a feature ledger (K, Appendix 3).
7. **App ID and signing decided last.** A stable beta key and ID are needed before dogfooding or any real import (H3b, D1).
8. **Doc sprawl.** 32 handoff docs, 10 stale or conflicting items (B9).
9. **Owner time is the bottleneck.** Batch device checks; scripted protocols (I2, I3).
10. **Single-palette assumption (addressed).** Theme-ready roles; Forest is the only production palette (E11).

### You are here

```
DONE   Path A chosen (23 Nov)
DONE   Visual pack, Round 2 boards
DONE   G01 Task 1: day model, metrics
DONE   G01 Task 2: Weekly Rhythm
DONE   Master plan v1.0 (29 Nov)
>>>>>> YOU ARE HERE <<<<<<
NOW    Owner review of plan v1.1
NEXT   Task 3 written spec
NEXT   Decide D4, D10, D11, D14,
       D15, D17, D18 (Appendix 1)
NEXT   P0 baseline (after approval)
LATER  P1, P2a, P2b, P3 ... P12
```

- Design: Plan main screen and Day Actions approved at prototype level. Task 3 has no prototype and gets a written spec. All other screens are open.
- Engineering: 0 of 14 phases started (P0, P1, P2a, P2b, P3 to P12). Native code is a 1,153-line prototype \[V\].
- Legacy features implemented natively: 0 of 34. Ledger rows closed: 0 of 34.
- Open owner gates: N04, N05, decisions in Appendix 1.

## Changes from v1.0

Sections A–L and the appendices keep the v1.0 structure. D1–D16 and P0–P12 keep their IDs; new IDs are additive (D17 onward, P2a, P2b, task IDs).

| Ref | Area | v1.0 | v1.1 | Why |
| --- | --- | --- | --- | --- |
| C1 | P1/P2 dependency | P2 needed P0 only but used `:domain` | P2a (shell) needs P0. P2b (tracer) needs P2a and P1.1–P1.4 | Owner review 1 |
| C2 | Screen workflow | E10 asked for an HTML prototype per screen | Brief, then Compose, then phone review. HTML by exception (D16). Task 3 is spec, tested month grid, Compose | Owner review 2 |
| C3 | GitHub workflow | Branches, pull requests, required checks | Withdrawn. Update-ZIP-only flow preserved. Real behaviour documented (B11, F13). Optional pre-flight test gate or last-green tag (D15, D17) | Conflicted with the working flow; the built-in token also cannot start required checks on push or PR events \[D\] |
| C4 | Steps | Targets only | Protocol per scenario: ground truth, error maths, runs, pass, fail, inconclusive. A and C run side by side (F8) | Owner review 4 |
| C5 | GPS | One checkpoint interval | Ten interruption classes, event log, tolerance by class, recovery sheet, spike cases (F7, I2) | Owner review 5 |
| C6 | Weekly Rhythm touch | Taller cells | Full-bleed tiled hit row: pitch is screen width divided by 7 (51–59 dp), visuals unchanged. Bounds test plus device test (E8) | Height does not fix width |
| C7 | Stages | Beta, Release 1, cutover loosely | Three stages with gates. Feature ledger, no silent drops (K, Appendix 3) | Owner review 7 |
| C8 | Second palette | Proves the theme system | Test-only palette in debug and test source sets. Forest only in production (E11) | Owner review 8 |
| C9 | Test stack | Robolectric proposed | Options only; spike S4 decides (F12, I10) | Owner review 9 |
| C10 | Decision register | One list; D9 and D13 overlapped | Three groups with needed-by dates; D9 decided, D13 later; D11 one recommendation; new IDs D17–D22 (Appendix 1) | Owner review 10 |
| C11 | Identity | Deferred to P10 and P12 | Beta ID and stable signing key before dogfooding (H3b, D1, D19) | Every CI build uses a fresh debug key, so each update means uninstall and data loss \[V\] |
| C12 | Data migration | Facts and mapping | Field-level fidelity matrix, controls, loss disclosure (H6, H7) | Owner review 11 |
| C13 | GPS signal gaps | Not distinguished from interruptions | Legacy bridges short signal gaps by a straight line; kept for class 9 only and flagged. Never across interruptions (F7) | A blanket no-interpolation rule would change legacy distance results \[V `RunTrack.java`\] |
| C14 | Roadmap | Fields varied by phase | Every phase has the same fields and stable task IDs. Corrected graph and critical path (G) | Owner review 1 and 17 |
| C15 | Legacy skins | Set unknown | Six skins, five accents verified. Only Old Money maps to Forest (H6) | Closes a v1.0 \[U\] |
| C16 | Wrapper | Required in P0 | Optional until local builds exist; CI pins Gradle through `setup-gradle` | Wrapper jar cannot be produced offline and CI does not need it \[U\] |

**Where v1.1 departs from the review text, with reasons.**

1. The workflow the owner described is the legacy repo's. The native repo's current `apply-update.yml` is a simpler variant (B11). v1.1 preserves the update-ZIP flow and proposes restoring the legacy capabilities there, not redesigning it.
2. Never interpolating across an interruption stays for classes 1 to 8 and 10. For class 9 (signal loss while running) legacy bridges short gaps; v1.1 keeps parity, flagged, unless the owner chooses otherwise (D21).
3. Disabling touch-target expansion is not the fix. Tiling the hit regions edge to edge is (E8).
4. The 50 m tolerance applies to recorded distance before an interruption, not to unobserved gaps (F7).
5. The 3% steps figure is a sensor characteristic. The app itself must equal the raw counter exactly (F8).
6. A stable beta signing key is needed before dogfooding, which is stricter than the review text (H3b).

## A. Executive summary

**What AERUNO is.** A personal Android fitness app: programme plans, strength sessions, GPS run/walk, all-day steps, progress, backup. Legacy v1 is HTML/CSS/JS in Capacitor 6 plus 15 Java files (about 82 KB), offline-first, 34 inventoried features \[V `AERUNO_HANDOFF/FEATURE_INVENTORY.md`\]. Last known legacy CI build: #128 \[D\].

**Why native.** Owner decision, Path A, 23 Nov 2026 \[O `OWNER_ARCHITECTURE_DECISION_2026-11-23.md`\]. It is not a measured performance result: the prototype GO/NO-GO (N08) was never reached \[V `PROTOTYPE_HISTORY.md`\]. Real gains to bank: Compose-quality glass and type, real services instead of a WebView bridge, no global state (`APP`, `st`, `PR`), a testable domain.

**Final product.** One native app that replaces legacy. Every required capability migrated or explicitly excluded by the owner. Legacy data imported through a validated export/import. Old Money × Liquid Glass UI. Tested domain rules. Device-verified GPS, steps and lifecycle.

**What exists.**

- Legacy app: working, frozen reference (`AERUNO_HANDOFF/legacy-reference/`).
- Native prototype: 10 Kotlin files, 1,153 lines. Theme, Haze glass, 3 test screens. No product logic. No tests \[V\].
- Design: G01 Plan Task 1 and 2 approved (HTML). Manage Plan V05.2.1 proposed. Round 2 boards. Visual Reference Pack.
- Docs: extensive, with stale or contradictory items (B9).

**Where we stand.** Design phase on Plan; Task 3 next. Native foundation not started. N04 and N05 gates unconfirmed. No migration design. Production app ID, signing and distribution open.

**Headline recommendations \[I\].**

1. Domain first. Pure-Kotlin `:domain` module. Legacy Node engines are the oracle (golden tests).
2. Fix foundation gaps before features: test infrastructure, a CI test job, a stable beta signing key.
3. Overlap design and foundation. The roadmap runs them serially; P0–P3 below do not depend on unfinished screens. Needs owner approval.
4. Spike steps and GPS on the owner phone before locking schemas or designs that depend on them.
5. Build the legacy importer early, against synthetic data, to validate the schema.

**Biggest gaps.** Zero tests. Variant C and timer face locked but unimplemented. No steps or GPS decision. Task 3 undesigned. No migration fixture. No identity decision.

## B. Repository and implementation audit

### B1. Shape

667 files. Top level: `START_HERE.md`, `AGENTS.md` (224 lines), `README.md`, `app/`, `AERUNO_HANDOFF/` (32 docs + `legacy-reference/`), `AERUNO_Visual_Reference_Pack_v1/`, `design/` (foundation-v1, foundation-v02, round-02, type-depth, plan-screen), `docs/` (16 session logs, latest 23 Nov), `.github/workflows/` (build, apply-update, delete-files).

### B2. Native source \[V\]

| File | Lines | Role | Verdict |
| --- | --- | --- | --- |
| `MainActivity.kt` | 29 | edge-to-edge; renders `TopBlurTestScreen` | placeholder |
| `ui/theme/Color.kt`, `Dimens.kt`, `Theme.kt`, `Type.kt` | 26, 27, 46, 79 | palette, spacing, light-only theme, type scale | keep; fix |
| `ui/glass/GlassSurface.kt` | 101 | Haze `hazeEffect` / `hazeSource` surface | keep as basis |
| `ui/glass/ProgressiveEdgeBlur.kt` | 59 | `HazeProgressive` top fade | keep as basis |
| `ui/topblur/TopBlurTestScreen.kt` (N04) | 206 | progressive-blur experiment | experiment |
| `ui/cardtest/CardTestScreen.kt` (N03) | 230 | glass / translucent / solid card test | experiment, unreachable |
| `ui/specimen/TypeSpecimenScreen.kt` (N02) | 350 | type specimen | experiment, unreachable |
| `res/font/` | 4 TTF | Big Shoulders Display Black, Instrument Serif Italic, Inter Regular and Bold | keep |

Findings:

- Only `TopBlurTestScreen` is reachable. The other two screens are dead code.
- Variant C ×1.14 is absent: no `scaleY` or `graphicsLayer` anywhere. `Type.kt` and AGENTS §7 say never scaled. Contradicts the locked decision \[O `CURRENT_DESIGN_STATE.md`\].
- Session-pill timer style is Inter Bold tabular. Locked decision is Big Shoulders Display Option 2 \[O\].
- Light theme only. Unused `Brass` tertiary colour.
- `GlassSurface.kt` header says it is the only file importing Haze. `ProgressiveEdgeBlur.kt` also imports it.
- `versionName` is `0.1.0-n03` although N04 files exist.
- No build result is recorded for the N04 files \[D `BUILD_AND_TESTING.md`\]. Haze progressive-blur API use is uncompiled by me \[U\].

### B3. Build and dependencies \[V `gradle/libs.versions.toml`, `app/build.gradle.kts`\]

- AGP 8.13.2, Kotlin 2.3.0 with the Compose compiler plugin, Compose BOM 2026.05.00 (ui, foundation, material3), activity-compose 1.13.0, Haze 1.7.2. JVM 17. compileSdk and targetSdk 36, minSdk 31. Gradle 8.13 is installed by CI.
- Absent: Gradle wrapper, lifecycle/ViewModel, navigation, coroutines (explicit), Room, DataStore, WorkManager, serialization, any test library, release build type, R8.
- Manifest: no permissions, services or receivers. No launcher icon. `allowBackup=false`.

### B4. CI/CD \[V\]

- `build.yml`: push to `main` (ignores `**.md`, `docs/**`, `update.zip`) and manual. Key-file guard on tracked files, JDK 17, platform 36, Gradle 8.13 through `setup-gradle`, `assembleDebug`, `aapt2` check of app ID and minSdk, artifact `aeruno-native-debug-apk`. No tests, no lint. A fresh debug key every build, so installing the next build means uninstalling the previous one and losing its data.
- `apply-update.yml`: see B11.
- `delete-files.yml`: manual only, dry run by default, exact confirmation phrase, at most 10 paths and 100 files. Protects `.git`, `.github`, `app`, `gradle`, `AERUNO_HANDOFF/legacy-reference` and key root docs. Separate read-only preview job and write job.
- Missing: unit tests, lint, instrumented tests, dependency updates, release pipeline. A green build proves compilation only \[O\].

### B5. Design foundation

- Locked \[O\]: palette, three fonts, nav Today · Plan · Train · Progress · Me, Variant C, timer Option 2, Depth B and C. Palette tokens in `Color.kt` match \[V\].
- Round 2 nav board 02 spec \[D\]: height 64, side margin 16, radius 28, blur 16, white 62%, border white 55%, forest active pill sliding 220 ms, 112 px bottom content inset, glass only on nav, top fade and sheets.

### B6. Legacy reference (frozen) \[V unless tagged\]

- 66 JS files under `web/js` (core 15, features 34, ui 17). 15 Java files.
- &#91;S\] 16 of 16 Node test files pass in a scratch copy (at least 157 counted checks). 34 Python UI tests and `NotifTextTest.java` not run. CI blocks only on `store.test.js`. No test covers the G01 progress helpers.
- `RunService.java`: static in-memory run state, `START_NOT_STICKY`, platform GPS provider at 1 s, swallows `startForeground` failures. Recovery depends on JS key `aryaRun1`.
- `RunTrack.java`: pure filter, duplicated by JS `runcalc.js` `Track`.
- `StepsPlugin.java`: health-type foreground service (API 34+), per-day totals in SharedPreferences `arya_steps` (`d_yyyy-MM-dd`), boot receiver. Reboot check is `raw >= last ? raw - last : raw`: under-credits if the post-reboot count passes the old value. Day key uses device time zone. Notification hidden through a blocked channel (`NotifKit.java`, IMPORTANCE\_NONE).
- `VoiceKit.java`: TTS with transient audio-focus ducking. `WidgetKit.java`: Canvas bitmap into `RemoteViews`. `SyncFilePlugin.java`: SAF open/create with persistable URI.

### B7. Visual references

- &#91;S\] Pack integrity: 21 of 21 files match `MANIFEST.json` hashes.
- All 8 images, reviews, `AERUNO_VISUAL_DIRECTION.md`, `NAVIGATION_SPEC.md`, `CLAUDE_VISUAL_HANDOFF.md` studied. Images are art direction; sample data and image-generated type are not specs.

### B8. Reference-versus-locked conflicts \[V\]

1. Image 08: Mon–Sun strip with inconsistent dates (Mon 18, Tue 20). Task 2 locks programme weeks; weekday comes from the real date.
2. Images 03 and 08: days done / day streak / plan %. G01 defines week x of y and programme %. Streak is undefined \[U\].
3. Image 04: Zone 2. Legacy has no heart-rate data.
4. Images 04 and 06: display type on secondary stats. Locked rule: display type for hero titles and major workout words, not ordinary UI.
5. Images 03 and 08: Depth B numeral is solid Deep Forest. Visual direction describes quiet ghost numerals; image 07 shows sage ghosts.
6. Images 06 and 08: nav labels Home, Workout, Run, Profile. Canonical labels are Today, Plan, Train, Progress, Me.
7. Round 2 board 02: nav retreats to a 48 px dock on scroll. G01 final QA keeps `.floating-nav-dock` fixed.

### B9. Contradictions and authority

| Topic | Conflict | Authority |
| --- | --- | --- |
| Architecture | `ARCHITECTURE_DECISIONS.md`, `OWNER_DECISIONS_OVERRIDE_2026-11-21/22`, `KNOWN_ISSUES.md` §D say undecided | `OWNER_ARCHITECTURE_DECISION_2026-11-23.md` \[O\] |
| Next design task | Path A plan and 23 Nov decision: Day Actions, then Calendar | `CURRENT_DESIGN_STATE.md`, `ROADMAP.md` (29 Nov): Task 3 next |
| Type scaling | `DESIGN_SYSTEM.md`, AGENTS §7, `Type.kt`: never stretched | Variant C ×1.14 for hero use \[O\]; fix docs and code |
| Timer face | `Type.kt`: Inter Bold | Big Shoulders Option 2 \[O\] |
| Manage Plan status | Path A plan: owner-reviewed baseline. `CURRENT_DESIGN_STATE`: do not reclassify. V05.2.1 handoff: PROPOSED | Treat as proposed \[D\] |
| Task 1 wording | Record: denominator excludes 'manually closed days' | Code and fixtures: only manual rest (x=1) is excluded; closed (x=2) stays in numerator and denominator. Owner confirms wording |
| Nav behaviour | Round 2 board: retreat on scroll | G01 prototype: fixed. Open |
| Installed legacy ID | `legacy-reference/docs/CURRENT.md` line 16 confirms update-over-old; line 43 says unverified | Open; matters for migration |
| `swaps` | Legacy `features/swap.js` persists `plan.swaps[day][exercise]={from,to}`; `core/data-io.js` has no `swaps` | Backups omit swaps; native schema must still model them |
| Stale artefacts | `ARCHITECTURE.md` duplicated header paragraph; `GlassSurface.kt` header; `versionName`; AGENTS §0 N04 status | Fix in P0 doc pass (owner OK) |

### B10. Missing or outdated

- No `docs/log` entry after 23 Nov. The 29 Nov G01 work is recorded only under `design/plan-screen/`.
- No native engineering state doc, ADR folder, test plan, privacy or permission doc, accessibility spec, performance baseline.
- No migration spec beyond options. No redacted legacy backup fixture.
- `docs/log` discipline (AGENTS rule) not followed since 23 Nov.

### B11. Update pipeline: actual behaviour \[V\]

Two different `apply-update.yml` files exist. The owner's description (token, `.github/` updates, deletions) matches the legacy repo's workflow. The native repo's current workflow is a simpler variant.

| Capability | Native repo now (`.github/workflows/apply-update.yml`) | Legacy copy (`AERUNO_HANDOFF/legacy-reference/.github/workflows/apply-update.yml`) |
| --- | --- | --- |
| Trigger | push touching `update.zip` at the repo root | same |
| ZIP layout | repo-relative paths, no enclosing folder | files at the root, or inside one wrapper folder |
| Secrets | none; built-in token only | optional repo secret named `ARYA_PAT` (name seen, value never) |
| `.github/` inside the zip | skipped with a warning, by design | applied only if `ARYA_PAT` exists and every `.yml` parses; otherwise skipped |
| Deletions | not in the zip. Separate manual `delete-files.yml`, which refuses `.git`, `.github`, `app`, `gradle` | `DELETE.txt` in the zip, one repo path per line; refuses `..`, absolute paths, `.git`, `update.zip`, the apply workflow; `.github/workflows/*.yml` only with the token |
| Key and secret guard | refuses `.jks`, `.keystore`, `.p12`, `.pfx`, `.pem`, `keystore.properties`, `local.properties`, `google-services.json`, `.env` | none in the workflow; the legacy build checks the signing key checksum |
| Path safety | rejects `..`, backslashes, `.git`, escapes from the repo root | rejects unsafe paths for deletions; files copied with `cp -a` |
| Commit | to the pushed branch, message ends `[skip ci]`, `update.zip` removed | same |
| Build | `gh workflow run build.yml`, up to 3 tries | same |
| Tests before commit | none | none |

- **ZIP generation:** no script that creates `update.zip` exists in either repo \[V, search\]. The format is defined by the workflows. Legacy `docs/WORKFLOW.md` adds: only changed or new files, same paths as the repo, `DELETE.txt` for removals, one log entry per task, and a verify session for anything untested. The owner's own JavaScript generator was not supplied and was not inspected \[U\].
- **`.github/` through the zip:** supported in the legacy workflow when `ARYA_PAT` exists; not supported in the native workflow as it stands. Whether `ARYA_PAT` exists in the native repo is unknown \[U\], but the native workflow never reads it.
- **Deletion through the zip:** legacy yes; native no. Native deletion is a manual guarded workflow that cannot touch `app/` or `gradle/`. P2a must relocate the N02–N04 experiment screens out of `app/src/main`, so the native pipeline lacks a capability the plan needs (D18).
- **Token rule:** the built-in token cannot change workflow files \[D, stated in both workflows\]. A classic token with repo and workflow scopes, or a fine-grained token with Contents and Workflows read and write, is needed \[D, legacy comments\]. No token value was inspected or requested.
- **Conclusion:** preserve the update-ZIP-only flow. The limitations sit in the native copy of the workflow, not in the idea. Restoring the legacy capabilities there restores a proven mechanism (F13, D15, D17, D18).

## C. Product feature inventory

Priority labels (priorities, not roadmap phases): P0 core to replace the app · P1 important · P2 later · D owner decides include, defer or drop. Native status for every row: not started \[V\]. Source: `FEATURE_INVENTORY.md` verified against legacy files named.

| # | Feature · legacy source | Required native behaviour | Design · tests | Pri |
| --- | --- | --- | --- | --- |
| 1 | Today dashboard · `ui/home.js`, `v2-today.js` | Hero for today (strength, run, rest, done) from the canonical day model; steps strip; readiness; nudges; session pill. No card pile | Boards 01/03, pack 05/06; spec pending · ViewModel tests per day state | P0 |
| 2 | Readiness 0–100 · `features/readiness.js` | Port `calc` as pure rules; plan adjust plus override. Confirm still wanted | None · no legacy test; write characterization tests | P1 |
| 3 | Plan, plan list, day view · `core/plan-ui.js`, `sheets-views.js`, `state.js` | Programme, Weekly Rhythm, Session Card, Day Actions, Manage, Full Calendar on one canonical model | T1–2 approved; T3 not started; Manage proposed · domain fixtures, Compose tests | P0 |
| 4 | Plan generator, first-run wizard · `plangen`, `levelcalc`, `retest`, `profile`, `onboard` (37 KB UI) | Port engines with golden tests; rebuild wizard; ship a default plan first | Not designed; specs in `docs/onboarding/` · Node tests exist | P0 |
| 5 | Plan builder · `builder.js` | Port plan validator (`vplan`, also needed for import); rebuild 3-step UI | Not designed · browser tests only | P1 |
| 6 | Smart Week · `coachcalc.js` (pure), `coach.js` | Port rules; preview, apply, undo; hand edits preserved | V05.2.1 proposed, illustrative data · `coachcalc.test.js` | P1 |
| 7 | Workout session, set log, progression · `progression.js`, `loads.js`, `timers-run.js` | Session state machine; 1-tap set log; kg storage; PR pills; deload hint; survive process death | Not designed · `loads.test.js` | P0 |
| 8 | Timers cd/sw/iv, wake lock · `timers-run.js`, `run-extras.js` | Monotonic-clock timers; keep screen on; rest-end cue; auto-pause rules | Session pill: Round 2 board 02 · `automove.test.js` | P0 |
| 9 | Hands-free player · `handsfree.js` | Full-screen player: set counter, rest timer, voice | Not designed | D |
| 10 | Exercise library: 108 exercises, 62 with pictures · `exdb.js`, `exercise-media.js`, `web/images/exercises/` | Data to JSON asset plus loader; frames and masks as assets; licence check \[U\] | Not designed · `exdb.test.js` | P0 |
| 11 | Online library, opt-in · `library.js` | Needs INTERNET; native manifest has none | None | D |
| 12 | Swap exercise · `swap.js` | Same-muscle alternatives; per-plan persistence in native schema | Marker in Task 2 · no test | P1 |
| 13 | GPS run tracking · `RunService`, `RunTrack`, `RunEnginePlugin` | Foreground location service, filter, run/walk intervals, auto-pause, persisted checkpoints | Pack 04 only · JS filter tests | P0 |
| 14 | Run summary, PRs, route map, share, GPX · `runsummary`, `prs`, `routemap`, `livemap`, `runcard`, `gpx`, `runcalc` | Port `runcalc` and GPX with golden tests; Canvas route map; share PNG | Not designed · `runcalc`, `gpx`, `efforts` tests | P0/P1 |
| 15 | All-day steps · `StepsPlugin`, `steps-progress.js` | Reliable daily totals across reboot and midnight; approach set by spike | Not designed · none | P0 |
| 16 | Progress, history, analytics · `sheets-views.js` `prog()`, `progress-share.js` | Room aggregates; history, totals, charts | Pack 03/07; not designed | P0 |
| 17 | Body map, recovery and volume · `body-map.js` (67 KB), `bodyheat.js` | Decide include; heavy SVG | None | D |
| 18 | Weekly review card · `weekly.js` | Canvas PNG plus native share | None | P2 |
| 19 | Streaks and goals · scattered | One domain definition of streak; legacy location unknown \[U\] | None | P1 |
| 20 | Backup export/import · `core/data-io.js`, `backup.js` | Native envelope plus legacy importer (section H) | Not designed | P0 |
| 21 | File sync · `sync.js`, `SyncFilePlugin` | SAF adapter, or replace with manual backup | None | D |
| 22 | Storage safety, migrations · `core/store.js` | Room migrations, pre-migration snapshot, damaged-data recovery | None | P0 |
| 23 | Notifications, nudges · `nudges.js`, `NotifKit` | Channels; inexact alarms; re-arm on boot and time change | Not designed · `nudges.test.js` | P1 |
| 24 | Widgets · `WidgetKit`, 3 providers | Glance or bitmap port | Not designed | P2 |
| 25 | Voice cues · `voice.js`, `VoiceKit` | Kotlin TTS with audio focus | None | P1 |
| 26 | App icon picker (6) · `appicon.js` | Alias activities | None | D |
| 27 | Run weather · `weather.js` | Network plus location | None · `weather.test.js` | D |
| 28 | Settings, Glass studio, Lite mode, skins · `ui/settings.js`, `v2-glass-studio.js` | Minimal Me settings plus FX level Full / Reduced / Solid; drop Glass studio and skins unless owner wants them | Not designed | P1 / D |
| 29 | Help layer · `help.js` | Contextual help | None | P2 |
| 30 | Loading gate · `bootgate.js` | Drop; use Android splash | n/a | none |
| 31 | Offline/PWA · `sw.js` | Not applicable; native is offline by default | n/a | none |
| 32 | Android shell · `MainActivity`, `lifecycle.js`, `backnav.js` | Edge-to-edge (present), insets, predictive back, refresh-rate behaviour \[U\] | None | P0 |
| 33 | Motion · `ui/motion.js` | Compose animation specs (E7) | None | P1 |
| 34 | Build/CI tooling | Keep and extend (F13) | None | P0 |

**Preserve:** plan and day semantics; engine outputs (golden tests); GPS filter behaviour; backup compatibility; offline-first, no network by default; bundled fonts. **Improve:** typed persistence instead of one JSON blob; run recovery after process death; step reliability; monotonic timers; accessibility; no global state; automated tests.

## D. Product information architecture

### D1. Main navigation

Five tabs \[O\]: Today · Plan · Train · Progress · Me. Floating glass capsule (spec in B5). Running is an activity mode inside Train, not a sixth tab \[D `NAVIGATION_SPEC.md`\]. The legacy Move tab maps to Train.

### D2. Hierarchy

```
Today
  Session hero (strength / run / rest / done)
    -> Session preview -> Active session
  Steps and activity strip -> Steps history
  Readiness, nudges, weather (opt-in)
Plan
  Main Plan: identity, week nav, Weekly Rhythm,
    Session Card, Progress Card, Coming Up
  Day Actions (sheet): edit sets/reps, swap exercise,
    reschedule/shift, finish/reopen, rest/close
  Manage Plan (sheet): switch plan, new / build /
    generate, Smart Week, plan import/export
  Full Plan Calendar (real months, Sun-Sat)
Train
  Today's session or pick a workout -> Active session
    (set log, rest timer, hands-free)
  Run: pre-run -> live -> paused -> summary
  Timers: countdown, stopwatch, intervals
  Exercise library -> Exercise detail
Progress
  History (sessions + runs) -> Run detail
    (route, splits, PRs, GPX, share)
  Trends, totals, PRs, Weekly review, Body map
  Steps history
Me
  Profile and goals
  Preferences: units, reminders, voice, appearance,
    FX level
  Data: backup, legacy import, plan import/export
  Permissions and battery
  Help, About
Global overlays
  Session pill (above nav), permission rationale
  sheets, interrupted-session recovery sheet
```

### D3. Journeys

- J1 First run: welcome, profile, generated or default plan, Today.
- J2 Strength day: Today, Start, set logging with rest timer, finish, summary, Plan and Progress update.
- J3 Run: Train, permissions (location, notifications), GPS lock, live run, pause or resume, finish, summary, history.
- J4 Adjust plan: Plan, select day, Day Actions, edit / swap / reschedule / close / rest, cards update.
- J5 Review progress: Progress, history, run detail, share or GPX.
- J6 Backup and migrate: Me, Data, export. Or import legacy file, preview, confirm, snapshot, apply, summary.
- J7 Recovery: process killed mid-session, relaunch, recovery sheet: resume, save partial or discard.
- J8 Permission denied or revoked: feature degrades, explains once, links to system settings.

### D4. Relationships

- Plan owns the schedule. Train executes and writes logs into the same day state. Today projects Plan plus activity. Progress aggregates logs. Me configures.
- One canonical day model feeds Today, Weekly Rhythm, Full Calendar, Progress Card and Session Card. No view computes its own progress \[O G01\].
- Dependencies: Today needs Plan, steps, readiness. Progress needs workout and run logs. Widgets need all of them. Train needs the exercise catalogue.

### D5. Why this structure works \[I\]

- Five stable destinations, one job each. No sixth tab for running.
- Secondary actions live in sheets, so screens stay calm and editorial.
- The session pill keeps an active workout or run one tap away from every tab.
- Each metric has one home; other screens link to it.

## E. Design and UI/UX master plan

### E1. Tokens

- Keep the `Color.kt` palette: Ivory F3EFE4, Deep Forest 1F3B30, Terracotta C97855, Surface FFFEFA, Surface Alt E7E2D6, Sage DCE5D7, Text 202A23, Muted 646E65.
- Remove unused `Brass`. Add one destructive colour from the same warm family; owner approves \[I\].
- No blue, neon or dominant yellow \[O\].
- Spacing and radius stay in `Dimens.kt`. Add tokens only when a built screen needs them.

### E2. Typography rules

- Big Shoulders Display Black: hero titles and major workout words only.
- Variant C is Big Shoulders at ×1.14 vertical scale. Hero use only. Never ordinary UI, never timers \[O\].
- Instrument Serif Italic: editorial moments (greeting, subtitle, last word of a day title).
- Inter: all functional text. Tabular figures for numbers in lists.
- Session-pill timer: Big Shoulders Display Option 2, outside Variant C \[O\].
- Implementation \[I\]: a `DisplayHero` composable scales draw height by 1.14 and compensates layout height with a custom layout. No font-file modification (licence question untested \[U\]). Bundled fonts only.
- Big Shoulders has no tabular figures \[V `Type.kt`\]. Put timer digits in fixed-width slots so the pill does not jitter \[I\].
- Large text: body follows system scale; display type capped at 1.3× \[I\]. Test at 1.3 and 2.0.

### E3. Surfaces and materials

- Three tiers: Solid (information), Translucent, Glass (backdrop blur).
- Glass allowed on: floating nav, session pill, top progressive fade, sheets, selected controls \[D Round 2 board 02\].
- Glass never on: list cards, text containers, data.
- Blur budget: at most two live blur layers per screen \[I\]. Confirm with spike S1.
- FX level setting Full / Reduced / Solid with identical layout \[I\]. Legacy had `v2Fx` and a low-cost mode `axLite` \[V\].
- Solid foreground surfaces carry Depth B occlusion. Contours and route threads are decorative and hidden from accessibility.

### E4. Navigation language

- Floating capsule nav. Sheets for secondary actions. Push for drill-down. No nested tabs.
- Back order: close sheet, pop screen, leave tab root. Predictive back: targetSdk 36 enables system predictive back by default \[U verify on device\].
- Selection is not navigation. Choosing a Rhythm day updates the cards without opening Day Actions \[O Task 2\].
- Open: retreat-to-dock on scroll versus fixed nav (B8, item 7).

### E5. Component system

Extract a component only when a second real screen needs it \[D Path A §4\].

- Primitives: Surface, GlassSurface, Pill, PrimaryCta (pill with terracotta circle), IconButton, Hairline, SectionLabel.
- Editorial: DisplayHero, SerifAccent, GhostNumeral (Depth B), ContourBackdrop, RouteThread (Depth C).
- Data: ProgressBar and Ring, WeekPills, MetricTrio, DayCell, WeeklyRhythm.
- Containers: HeroCard, ProgressCard, SheetScaffold, FloatingNav, SessionPill.
- Inputs: Stepper, NumberField (sets, reps, kg), Toggle, SegmentedControl.
- Feedback: Snackbar with Undo, ConfirmDialog, EmptyState, PermissionRationale.

### E6. Interaction principles

- One primary action per region. Secondary actions in sheets.
- Destructive actions confirm and offer Undo where possible. Legacy precedents: Smart Week undo, pre-import snapshot.
- Commit, then refresh: edits write to storage, then state flows to every view.
- Haptics sparing. A haptics setting `hap` exists in legacy \[V\].

### E7. Animation principles

- Purposeful only. 220 ms ease-out standard \[D board 02\]. Transform and opacity only.
- Respect system animation scale 0 and an in-app reduce-motion switch \[I\].
- Never animate live timers or GPS metrics \[D legacy `sheets-views.js` header\].
- No looping decorative motion.

### E8. Accessibility

- TalkBack: ghost numerals and contours hidden. Progress exposed as state descriptions. Each day cell reads as a sentence: date, programme week and day, status, selected or not.
- Never colour alone: status also uses an icon or label.
- **Weekly Rhythm touch targets.** Seven equal columns inset 16 dp give visible cells 42–45 dp wide at 360 dp \[I arithmetic\]. Taller cells do not fix width. v1.1 separates the visible cell from the hit region. The hit row spans the full screen width in seven abutting tiles of screen width ÷ 7: 51.4 dp at 360, 55.7 at 390, 58.9 at 412 \[I arithmetic\]. Visible cells keep the approved inset composition. Tiles have full row height, no gaps, no overlap.
- Implementation \[I\]: a plain `Box` with `weight(1f)`, `fillMaxHeight()`, `clickable` and `semantics` (role Button, selected state). No Material component sits inside the tile, so no automatic minimum-size expansion applies. If a Material component is used inside, keep its enforcement on and test that its expanded bounds do not overlap neighbours. Never switch enforcement off globally.
- Trade-off: outer tiles reach into the gutters near the system gesture zones. Taps are fine; a swipe starting there can trigger system back. Drag-to-scrub across the row (a v1.0 idea) is therefore dropped. Check with gesture navigation and three-button navigation.
- Tests (I7): Compose bounds test at 360, 390 and 412 dp (seven tiles, each at least 48 dp wide, neighbours touch without overlap, total width equals screen width). 70-tap protocol per width, 10 per column, mis-tap rate at most 2%. Accessibility Scanner. TalkBack and keyboard focus order. The approach stays UNVERIFIED until run on the phone.
- Contrast: terracotta on ivory is for large text and graphics only. Body text uses Text or Muted \[D AGENTS\].
- Test at font scale 1.3 and 2.0, TalkBack, reduced motion.

### E9. Responsive behaviour

- Phone portrait is primary (owner phone: Android 16 \[D\]). Test widths 360, 390, 412 dp.
- Large screens: cap content width near 600 dp. Android 16 may ignore orientation locks on large screens for targetSdk 36 \[U\]; layouts must not break.
- Insets: edge-to-edge, cutouts, 112 px reserve above the floating nav.

### E10. Screen-by-screen design roadmap

**Policy (D16, decided).** Approved references and design tokens are used directly. Each screen gets a brief, is built in Compose, and is tested and reviewed on the phone. HTML only for a genuinely novel interaction or composition that cannot be judged otherwise. A static sketch only for a specific visual doubt. No new interactive HTML prototype by default. Visual quality is not traded for speed: the review loop is on the real phone, against the approved references.

| Order | Screen | References | Status | Next deliverable |
| --- | --- | --- | --- | --- |
| 1 | Task 3 Full Plan Calendar | rules in `CURRENT_DESIGN_STATE.md`; Task 2 cells | Not started | Written spec; `MonthGrid` tests in `:domain`; Compose build; phone review |
| 2 | Plan system review | Main Plan, Manage, Day Actions, Calendar | Pending | Brief for navigation between the four; state review |
| 3 | Manage Plan | V05.2.1 | Proposed | Owner decision D12; rebase sample data on Task 1 metrics |
| 4 | Day Actions | Task 2 final QA | Approved at prototype level | Behaviour spec extracted from the approved HTML |
| 5 | Today | Round 2 01/03, pack 05/06 | Brief pending | Brief. Ignore list: streak, nav labels, nav retreat |
| 6 | Train: session, rest timer, hands-free, session pill | Board 02, legacy | Not designed | Brief including process-death and recovery states |
| 7 | Run: pre, live, paused, summary, recovery | Pack 04, board 03 | Not designed | Brief including permission, GPS-lock and interruption classes (F7). Ignore list: Zone 2 |
| 8 | Progress | Pack 03/07 | Not designed | Brief tied to the Task 1 model. Ignore list: streak until defined |
| 9 | Me and Data | none | Not designed | Brief including import preview and loss disclosure |
| 10 | Onboarding, retest, builder | `docs/onboarding/` | Not designed | Brief |
| 11 | Exercise library and detail | legacy | Not designed | Brief |
| 12 | System surfaces | none | Not designed | Brief: notifications, widgets, permission sheets, empty and error states |

**Screen brief template.** Purpose. Layout hierarchy. Components. Data dependencies. Interaction behaviour. Loading, empty and error states. Accessibility. Responsive behaviour (360, 390, 412 dp; font scale 1.3 and 2.0). Performance notes. Reference images or screenshots. Explicit ignore or override list from older references. Acceptance checks on the phone.

### E11. Theming: more palettes later \[I\]

Owner intent: introduce different colour palettes as themes \[O, stated in chat\]. Legacy already had `skin`, `v2Theme` and `v2Accent` preferences and skin-aware share cards \[V `data-io.js` whitelist, `runcard.js` header\]. Theme-ready tokens cost little now. Retrofitting after ten screens costs a lot.

1. **Roles, not palette names.** Screens never reference Ivory or Terracotta. Roles: `background`, `surface`, `surfaceAlt`, `hero`, `onHero`, `text`, `textMuted`, `accent`, `onAccent`, `ghost`, `hairline`, `positive`, `warning`, `danger`, `glassTint`, `glassBorder`, `scrim`.
2. **Today's palette becomes theme 1, Forest.** Ivory is background. Surface is surface. Surface Alt is surfaceAlt. Deep Forest is hero and strong text. Terracotta is accent. Sage is ghost and inactive week pills. Text and Muted keep their roles. E1 values apply to this theme.
3. **Mechanism.** An immutable `AerunoColors` provided through a `CompositionLocal`; the Material3 colour scheme is derived from it. Typography and layout stay fixed: type is the brand, unless the owner lets a theme override it.
4. **Glass belongs to the theme.** Tint colour and alpha, border alpha and blur radius are theme values. Today's white 62%, border 55%, blur 16 are tuned for light \[D board 02\]. Dark palettes need their own.
5. **Light or dark is a palette property.** System-bar icon appearance is set at runtime from it. The fixed `android:windowLightStatusBar` in `res/values/themes.xml` \[V\] must go. Splash and launcher background stay static: one neutral resource or per-theme resources \[U\].
6. **No colour literals outside `ui/theme/`.** A CI check fails on hex literals or `Color(0x` elsewhere. This covers Canvas art (contours, route threads), widget bitmaps and share-card bitmaps.
7. **Contrast is tested.** A unit test computes contrast for every text-on-surface role pair in every registered palette. Fails below 4.5:1 for body text and 3:1 for large text and graphics.
8. **Persistence.** Theme ID in DataStore. Legacy `skin` and `v2Theme` values map on import if they carry meaning \[U: legacy skin set not inspected\].
9. **Design process.** Each palette needs its own approved reference set (Today, Plan, Run at least). HTML prototypes use CSS variables named after the same roles, so a palette can be previewed before Compose.
10. **Runtime behaviour.** Switching theme never recreates the activity and never changes layout or fonts.
11. **Not planned.** Android dynamic colour as the default. It may arrive later as one optional palette.

**Palette policy (owner decision).** Forest is the only production palette. A second palette exists only in `src/debug` and `src/test`, built to be adversarial (inverted or dark) so hard-coded colours show up. It never ships, is not selectable by users and does not become a theme feature. Additional production palettes, dark themes and font customisation are explicit owner decisions (D13), taken after the Release 1 candidate.

**Acceptance (P2a).** In a debug build the test palette switches at runtime and recolours shell, nav, glass, Canvas art and system bars. The contrast test passes for both palettes. The literal-colour check passes. The release build contains one palette.

### E12. G01 Task 1 and Task 2 (preserved, not reinterpreted) \[O, V\]

- Canonical `getDayViewModel(i)`. Status is independent of temporal position. Priority: 1 closed (`x=2`); 2 rest (`x=1`, template rest or inserted rest); 3 completed run (`st[i+':j']`); 4 completed strength (all main exercise ticks); 5 in progress; 6 ready.
- Scheduled denominator excludes template rest, manual rest (`x=1`) and inserted rest. Concluded means scheduled and complete, or closed (`x=2`). A closed day therefore stays in numerator and denominator. The approval record's phrase 'manually closed days' in the exclusion list is wrong for `x=2`; code and fixtures agree with the owner's review text (D5, corrected in P0 docs).
- Week Progress uses the selected programme week. The programme metric uses the whole programme.
- Run CTA labels \[V in the approved HTML\]: completed `RUN COMPLETE` / `REVIEW RUN`; in progress `CONTINUE RUN`; active timer `RETURN TO RUN`; untouched future `PREVIEW RUN`; past or today untouched `START RUN`.
- Fixtures: initial 3/5, 15% (3/20) · completed strength 4/5, 20% (4/20) · closed `x=2` 4/5, 20% (4/20) · manual rest `x=1` 3/4, 16% (3/19).
- Programme weeks are seven consecutive programme-day indexes (week 1 is indexes 0–6), not Monday–Sunday. Weekly Rhythm: fixed seven columns, inert trailing placeholders (0, 6, 4 for 28-, 29-, 31-day plans), selection decoupled from Day Actions. Weekly Rhythm and Full Plan Calendar are different concepts and never share a progress system.
- **Task 3 Full Plan Calendar.** Actual calendar months, Sunday–Saturday columns, correct leading and trailing blanks, months of 28, 29, 30 and 31 days, the canonical day model, no second status or progress calculation. Sequence: written spec, `MonthGrid` tests in `:domain`, Compose build, phone review. `MonthGrid` cases: every month of 2026 to 2028 including 29 Feb 2028; all seven start weekdays; programme starting mid-month; programme crossing month and year boundaries; dates before start and after end shown as non-programme; DST dates in three time zones.

## F. Technical architecture

### F1. Layers

```
:app (Android)
  feature/{today,plan,train,progress,me}
    Screen <-> ViewModel (StateFlow<UiState>, onEvent)
  designsystem/  tokens, type, glass, components
  platform/      RunService, steps source, Notifier,
                 Alarms, Voice, Widgets, SAF backup
  data/          Room, DataStore, repository impls
  AppContainer   manual DI
        | interfaces: repositories, Clock,
        | LocationSource, StepSource
:domain (pure Kotlin / JVM, no Android)
  model/  programme, day, session, run, steps,
          settings
  rules/  DayStatus, ProgressMetrics,
          ProgrammeCalendar, Reschedule, PlanGen,
          LevelCalc, Retest, Coach, Progression,
          Loads, RunTrackFilter, RunMath, Gpx,
          NudgePlanner, backup DTOs + validators
```

### F2. Modules \[I\]

- `:app` plus `:domain` (Kotlin JVM). The design system stays a package in `:app` until a second consumer exists.
- Why `:domain`: JVM tests run in seconds on CI, a hard boundary against Android imports, and the legacy engines are already pure.
- Alternatives: single module with packages (boundary by discipline only); full multi-module (more Gradle risk while builds happen only in CI).

### F3. UI architecture

- Unidirectional data flow: immutable `UiState`, ViewModel exposes `StateFlow`, UI calls event functions. One-shot effects through `Channel`, sparingly. No MVI framework.
- `collectAsStateWithLifecycle`. Selected day and week live in `SavedStateHandle` to survive process death.
- Navigation Compose with type-safe routes. Deep links for notification, widget and the session pill. Versions unverified offline \[U\]; Navigation 3 evaluated in spike S5.
- `ModalBottomSheet` for Day Actions and Manage. Nested Swap stays inside its parent Edit transaction \[O Task 2\].

### F4. Domain layer

- Pure Kotlin. `java.time` only; `Clock` injected. Programme day index is `ChronoUnit.DAYS.between(start, today)`, never millisecond division (DST).
- Replace impure `getDayViewModel` (reads plan, prefs, today and timer globals) with a function of explicit inputs: programme, progress, edits, swaps, schedule map, today.
- Port list and oracle:
  - Canonical day model and four progress helpers: G01 HTML plus fixtures in `design/plan-screen/G01_V06.1C_TASK_1_2_APPROVED_STATUS_2026-11-29.md`.
  - `plangen`, `levelcalc`, `retest`, `coachcalc`, `runcalc` (with `Track`), `gpx`, `loads`, `exdb` ladder, pure parts of `nudges`: legacy Node tests plus golden JSON generated by running the legacy modules.
  - `readiness`, `progression`, `prs`: characterization tests first (no legacy tests).
- Golden method: a script in `tools/` runs the legacy module in Node on seeded inputs and writes JSON to `domain/src/test/resources/golden/`. Kotlin tests assert equality. Legacy stays untouched.

### F5. Data and persistence

- Room for records: `programme`, `day_progress`, `day_edit`, `day_swap`, `set_log`, `run`, `run_point`, `run_summary`, `steps_day`, `body_log`, `profile`. DataStore (Preferences) for settings. Proposal only; schema is finalised after P1 plus the run and exercise models.
- The plan template stays a validated JSON column decoded with kotlinx.serialization: generated, rarely queried, mirrors legacy `arya-plan`. Records that grow or get queried are typed tables.
- Progress is typed, not the legacy key bag. The importer maps keys (section H).
- Dates are ISO `LocalDate`. A run stores its UTC start instant plus offset.
- Never `fallbackToDestructiveMigration`. Export schema JSON to version control. Copy a snapshot before any migration.
- Route points stored at full resolution (about 3,600 per hour at 1 Hz \[I\]); display decimates.

### F6. Background execution

| Need | Mechanism | Note |
| --- | --- | --- |
| Active run | Foreground service, type location | Start only from visible UI; persisted checkpoints |
| Active workout | Decide at P5: in-process monotonic timers plus ongoing notification, or a foreground service | Rest-end cue with screen off decides it |
| Steps | Spike S2 | F8 |
| Reminders, nudges | `AlarmManager` inexact allow-while-idle; re-arm on boot, time and time-zone change | Avoid exact alarms |
| Housekeeping | WorkManager, added when first needed | Snapshot prune, summaries |
| Widgets | Glance or bitmap | P11 |

### F7. GPS tracking

**Model.** An event-sourced run in three layers.

- Events (append-only): Start, Pause, Resume, AutoPause, AutoResume, Interrupt(reason), ResumeAfterGap, SignalLoss(start, end), Finish, Discard. Each carries `elapsedRealtime`, wall time and boot count.
- Points: fixes accepted by the filter, written in batches at each checkpoint.
- Segments: continuous observed intervals. A gap between segments is explicit and has a reason.
- Status: Active, Paused, Interrupted, Finished, Discarded. `lastTrustedAt` is the later of the last persisted point and the last heartbeat.

**Timing.** Monotonic `elapsedRealtime` within one boot; wall clock and boot count order segments across reboots. Duration is the sum of observed segments. A gap is shown as a gap and is never moving time or distance. An open interval after an interruption ends at `lastTrustedAt`, never at now.

**Checkpoints.** Candidate interval 5 s, set after measuring write cost in S3. Each checkpoint writes points plus a heartbeat in one transaction. A UI watchdog marks the run Interrupted when the heartbeat is older than 15 s while status is Active (candidate).

**Distance rules.** No distance across an interruption (classes 1 to 8 and 10). Signal loss while the app runs (class 9) follows legacy: after a gap over 25 s a straight-line bridge is added only if the displacement is at least 3 m and the implied speed is at most 4.5 m/s \[V `RunTrack.java`, GAP\_S 25, GAP\_MAX 4.5\]. Every bridge is flagged in the data. The owner may choose stricter handling (D21).

**State and permissions.** A singleton `RunSessionRepository` exposes `StateFlow` to service, notification and UI; after process death it is rebuilt from the database. Fine location and notifications are requested in context. Background location is not requested \[I\]. A restarted service probably cannot read location without it, so silent resume is not assumed \[U, S3\].

### F7a. Interruption classes

| Class | Tracking continues? | Recovery | App knows, user is told | Possible loss |
| --- | --- | --- | --- | --- |
| 1 Process death | No | None automatic. A sticky restart is unproven for location access \[U\] | Points and heartbeat up to the last checkpoint. Recovery sheet on next launch | Points since the last checkpoint (target 10 s or less); everything after |
| 2 Foreground service stops, process alive | No | Watchdog flags Interrupted after 15 s. Restart only from visible UI | As 1. In-app banner, then recovery sheet | As 1 |
| 3 User force-stop | No | None until next launch; alarms and receivers are cleared | As 1. Exit reason through `ApplicationExitInfo` if available \[U\]; cause shown only if known | As 1 |
| 4 Removed from recents | Stock Android: usually yes. Some OEMs kill the process \[U\] | As 1 if killed | Heartbeat shows whether it continued. No message if it did | None if it continued; else as 1 |
| 5 Reboot | No | None; no background start | Boot count changed. Recovery sheet; optional boot notification \[U\] | As 1, plus all time until the user acts |
| 6 Location permission revoked | No: the system ends the process on revocation \[D\] | None | As 1 plus permission state. Resume requires the grant | As 1 |
| 7 Location services off | Process alive, no fixes | Automatic when location returns (provider callback); a new segment starts | Gap with reason. Persistent notice: turn location on | Distance during the gap is not recorded |
| 8 Background restrictions (battery saver, OEM) | A foreground service normally continues. OEM kill possible \[U\] | As 1 if killed | Heartbeat gaps; exit reason. Behaviour measured in S3, not assumed | As 1 |
| 9 Temporary GPS signal loss | Yes | Automatic | Fix gaps. Signal indicator. Summary marks bridged gaps | Bridged by straight line under the legacy rule, flagged |
| 10 Storage or checkpoint failure | Yes, in memory | Retry with backoff. Optional journal-file fallback \[I\] | Failure counters. Persistent warning: the run is not being saved | Points not yet written if the process dies before a successful write |

**Tolerances and where they apply.**

- Candidate T1: at most 10 s of observed route points lost on an abrupt termination (classes 1 to 6 and 8). The loss is bounded by the checkpoint interval. Test: 20 random kills during a replayed GPX run; the maximum lost time is at most 10 s.
- Candidate T2: at most 50 m difference in recorded distance between a replay with a kill and recovery and the same replay uninterrupted, counting only observed points. 50 m is 10 s at 5 m/s, so T2 follows from T1.
- Neither applies to anything that happens while the app is not running, nor to the unobserved gap in classes 3, 5, 6 and 7. No tolerance is claimed there.

**Recovery sheet.** Shown on next launch before Plan or Today, and from Train. Shows distance, observed time, last trusted time, gap length, cause if known. Actions: Resume (new segment after an explicit gap; needs permissions; never silent), Save (finish at `lastTrustedAt`, marked ended early), Discard (confirmation naming distance and time; the run is hidden and kept 30 days before purge, D20). Back and outside taps never delete.

### F8. Step tracking: decision gate

**What the platform provides \[D, to be confirmed on the owner phone\].**

- `TYPE_STEP_COUNTER`: cumulative count since boot, counted while no app runs. Needs the `ACTIVITY_RECOGNITION` runtime permission. A reading needs a registered listener and a callback; there is no current-value call.
- `TYPE_STEP_DETECTOR`: one event per step with a timestamp, but needs a continuously registered listener.
- Event timestamps may reflect detection time or report time depending on device and batching \[U\].
- The platform keeps no per-day history. Health Connect holds records written by other apps; it guarantees nothing about this device.

**Three layers, kept apart.** 1 Counter capability: how close the sensor is to a reference. 2 Snapshot accounting: whether the app total equals the raw counter difference. 3 Day attribution: which date each step belongs to. Layer 2 must be exact. Layer 1 is characterised, not failed. Layer 3 has stated limits.

| Option | How | Trade-off |
| --- | --- | --- |
| A. Port legacy | Health-type foreground service with a continuous listener | Event-time attribution. Persistent service, hidden-notification trick, reboot behaviour never device-tested |
| B. Health Connect | Read steps | Depends on another app writing steps. Not considered unless S2 shows the data exists on the owner phone |
| C. Snapshots | Read the counter at app open, boot, date change, a periodic worker and an alarm near 00:00; detect reboot with boot count | No service or notification. Attribution only as precise as snapshot timing; widgets lag |
| Hybrid | C by default, A as opt-in | Two code paths |

**Midnight attribution without timestamps.** 1 An inexact allow-while-idle alarm near 00:00 takes a snapshot; it may fire late. 2 If the phone was idle across midnight, steps between 00:00 and a late snapshot are about zero, so the error equals the steps actually taken in the lateness window. 3 If S2-11 shows trustworthy event timestamps, use them to split. 4 Otherwise assign by snapshot time and flag the day estimated when the window held steps. 5 Exact attribution is never promised for walking across midnight.

**Measurement protocol (spike S2).** The spike APK logs raw counter, `elapsedRealtimeNanos`, boot count, wall time, time zone, source (A or C) and battery. A and C run side by side on the same phone for S2-01 to S2-11, so the same walk is measured by both. Battery tests run them separately. Target-device results gate the decision. Other devices are compatibility notes, not gates.

| ID | Scenario and runs | Measured | Ground truth and error | Pass | Fail or inconclusive |
| --- | --- | --- | --- | --- | --- |
| S2-01 | Normal counting. 5 walks of 100 and 5 of 500 steps, phone in pocket | App total, raw delta, reference | Handheld tally counter. App error = absolute difference app minus raw. Sensor error = absolute difference raw minus reference, divided by reference | App error 0 in every run. Sensor error: median at most 5%, worst at most 10% (candidate, characterisation) | App error above 0 fails. Sensor error above the limit is recorded as a device limit; owner decides |
| S2-02 | Screen off, extended idle. 3 runs: 100 steps, 8 h idle, 100 steps | App total vs raw | Tally 200 | App equals raw delta; total within sensor tolerance | Any app not equal to raw fails |
| S2-03 | Phantom steps. 3 days, phone still on a table | Daily total | 0 | App equals raw; raw at most 5 per day | Raw above 5 is hardware noise, recorded. App not equal to raw fails |
| S2-04 | Midnight, phone idle across it. 5 nights: 40 steps before 23:00, phone still with screen off through midnight, 40 steps after 00:30 | Per-day totals | Tally 40 and 40. Error per day = absolute difference app minus reference | A night passes if both days are within the larger of 3 steps or 10%. Series passes at 4 of 5 nights with none off by more than 15 | A night is inconclusive if the raw log shows the sensor itself outside tolerance; repeat up to 3 times. Fewer than 5 conclusive nights is inconclusive |
| S2-05 | Midnight, walking across it. 5 runs: steps from 23:59 to 00:01 | Total and day split | Tally 60 | Total within sensor tolerance; day flagged estimated | Loss or duplication fails. Split error is reported, not graded |
| S2-06 | Doze and lateness. 5 nights, alarm scheduled 00:00 | Actual fire time minus scheduled time | Alarm log | Distribution recorded | Diagnostic only. S2-04 decides pass or fail |
| S2-07 | Process death. 5 runs: 100 steps, kill, 100 steps | Total | Tally 200 | App equals raw delta | Loss or duplicate fails |
| S2-08 | Force-stop. 5 runs: force-stop, walk 300 steps, reopen | Recovered delta | Tally 300 | Full delta recovered; day flagged if a date boundary passed | Any loss fails |
| S2-09 | Reboot. 3 controlled (snapshot just before) and 3 uncontrolled (last snapshot up to 30 min old) | Continuity and loss | Tally 200 before and 200 after | Controlled: no duplicate, no negative, total within tolerance. Uncontrolled: loss at most the steps since the last snapshot, day flagged | Any duplicate or negative fails. Loss beyond the snapshot window fails |
| S2-10 | Time zone and DST. 3 device runs (zone +3 h between two 100-step walks); DST by unit test with a fake clock | Day mapping and total | Tally 200 | No duplicate, negative or lost steps; days follow the stored zone | Any duplicate fails |
| S2-11 | Timestamps. 5 runs: 50 steps with large batching | Event timestamp vs callback time | Stopwatch | Classified: trustworthy, report-time, or unsupported | Not graded. Decides whether a split by timestamp is allowed |
| S2-12 | Battery. 3 days each: A only, C only, control | Battery percentage after 24 h, phone still, same start charge | Settings readout (1-point resolution); adb batterystats if a PC exists | C at most A; difference to control at most 1 point | Differences under the 1-point resolution are inconclusive |

**Calculations and uncertainty.** Absolute error is the absolute difference in steps. Percentage error is absolute error divided by the reference, times 100. Percentages aggregate by median, hard limits by worst case, series by pass counts. The tally reference carries its own uncertainty: for the first two runs of each test it is checked against a second observer or a video count; a difference smaller than that uncertainty is inconclusive.

**Decision rule (evidence, not preference).** C is selected only if S2-01 to S2-03 and S2-07 to S2-10 pass, the S2-04 series passes, and S2-12 shows C no worse than A. If C fails only S2-04 because of lateness, consider C with an opt-in A mode. If A also fails S2-01 to S2-03, accuracy is a hardware limit and the owner decides how steps are presented (D6). A result is inconclusive until its minimum runs exist. No background-attribution architecture is chosen before this evidence exists.

### F9. Notifications

- Channels: run in progress (low), reminders (default), goal reached (default). No hidden-channel trick.
- `POST_NOTIFICATIONS` requested in context. Denial degrades gracefully.

### F10. Backup and import

- Native envelope v1: JSON with schema number, app ID, content counts and hash. Export through SAF create-document and the share sheet. Import through open-document. No storage permission.
- Legacy importer: lenient parse, validate, dry-run report, preview, explicit confirm, snapshot, one transaction, verify, undo by snapshot. Detail in H.
- Decide `allowBackup` and data-extraction rules (location data) \[owner decision needed\].

### F11. Error handling

- Expected failures are typed results in the domain. Exceptions are for programmer errors.
- Every screen models Loading, Content, Empty and Error. Errors say what happened and what to do.
- No analytics or crash SDK. Local crash and event log in app-private storage, viewable and exportable from Me \[I\].
- Database open failure: keep the file, show recovery UI, offer the latest snapshot. Never delete.

### F12. Testing architecture

| Layer | Scope | Tooling | Status |
| --- | --- | --- | --- |
| Domain and golden | rules, engines, calendar | JUnit 4, kotlin.test | decided |
| ViewModel | state transitions | coroutines-test | decided |
| Room | DAOs, migrations, transactions | Robolectric, or emulator, or Gradle managed device (S4) | UNVERIFIED |
| Compose UI | semantics, bounds, interactions | `ui-test-junit4` on Robolectric, or on an emulator (S4) | UNVERIFIED |
| Importer and integration | parser, round trip | JUnit with fixtures | decided |
| Services, sensors, GPS | lifecycle, restore | instrumented plus device protocols | decided |
| Performance | frame time, startup | FrameMetrics harness; JankStats later | decided |
| Accessibility | TalkBack, scanner, font scale | manual plus Accessibility Scanner | decided |

Rules: tests land with the code they cover. CI fails on test failure. No feature is marked migrated until its tests and device checks are logged. **Spike S4 (when authorised).** Options: 1 Robolectric with Compose tests; 2 emulator or Gradle managed device in CI; 3 screenshot libraries (blur does not render); 4 domain and ViewModel tests only, plus device checks. Pass: at least one Compose UI test and one Room test run green on the chosen toolchain (Kotlin 2.3.0, AGP 8.13.2, Compose BOM 2026.05.00, compileSdk 36) in CI, stable over 10 repeated runs, with the setup recorded as an ADR in `docs/log/`. No framework is locked before S4.

### F13. CI/CD

- **Transport stays.** The owner uploads `update.zip` to the repo root. Layout rules unchanged: repo-relative paths, no enclosing folder (B11).
- **Restore proven capabilities in the native workflow (D18, needs approval).** `DELETE.txt` handling, with protections adjusted so `app/` and `domain/` files can be removed. Keep the existing key-file guard. Allow `.github/workflows/*.yml` only when the secret `ARYA_PAT` exists and each file parses as YAML. A fine-grained token limited to this repo, Contents and Workflows read and write, with an expiry, is the safer form (R24).
- **Pre-flight test gate (D17, optional).** Before commit and push, the apply job runs `unit` (tests and lint) on the unpacked tree when the zip touches `app/`, `domain/` or `gradle/`. A failure stops the push and leaves `update.zip` in place with the failing output. Cost: a longer apply run.
- **Alternative (cheaper).** Push as today, dispatch `unit` and `build`, and move a `last-green` tag on success. Rollback by uploading a restore zip. A broken change can sit on `main` until fixed.
- **`build.yml`:** add a `unit` job (tests and lint); keep `assembleDebug`.
- **Verify before apply stays** (legacy `docs/WORKFLOW.md`): untested work is labelled UNTESTED and goes through a verify session or the first CI run. Gradle cannot run offline in my sandbox \[U\], so Kotlin is first compiled in CI.
- **No branches or pull requests by default.** If the owner ever wants them: events created with the built-in token do not start other workflows except `workflow_dispatch` \[D\], which the existing `gh workflow run` already relies on.
- Pin exact versions in `gradle/libs.versions.toml`. Review dependency updates manually. The Gradle wrapper is optional until local builds exist.
- Release pipeline and key custody stay deferred until D1 and D19.

### F14. Decision register

| Decision | Current choice | Alternatives | Trade-off | Verified by |
| --- | --- | --- | --- | --- |
| `:domain` JVM module | Yes | single module; KMP | one more module in CI-only builds | P0, P1 |
| DI | Manual `AppContainer` | Hilt, Koin | boilerplate versus KSP and Kotlin 2.3 risk \[U\] | revisit near 15 bindings |
| Persistence | Room plus DataStore | SQLDelight, JSON files | codegen plugin | S4, P3 |
| JSON | kotlinx.serialization | Moshi, Gson | plugin version coupling | P1 build |
| Async | Coroutines and Flow | Rx | none | P2a |
| Navigation | Navigation Compose, type-safe routes | Navigation 3, custom stack | versions UNVERIFIED | S5 |
| Glass | Haze | own RenderEffect or AGSL | library churn | S1 |
| Location | platform GPS provider behind `LocationSource` | Fused | Play services dependency | S3 |
| Steps | undecided; evidence decides | A, B, C, hybrid | see F8 | S2 |
| Test stack | undecided | Robolectric, emulator, managed device | UNVERIFIED | S4 |
| Widgets | decide at P11 | Glance, bitmap | effort | P11 |
| Theme | Forest only in production; semantic roles; test-only palette | more palettes later | retrofit cost avoided | P2a |
| minSdk | 31 for the prototype \[O\] | lower | legacy minSdk unknown \[U\] | D8 |
| Signing | stable beta key before dogfooding | fresh debug key per build | uninstall wipes data | D1, D19 |

## G. Feature implementation roadmap

**Principles.** Vertical slices. Each phase ends with a `docs/log/` entry. Owner device check where marked. Path A slice order is kept, with one dependency-driven change: the exercise catalogue sits inside P4, because Swap and plan generation need `exdb` \[reason recorded, per Path A §5\]. Task IDs (P1.1 and so on) are stable. 'Parallel' means no technical dependency; real scheduling still depends on owner time.

### G1. Dependency graph (corrected)

| Phase | Needs (hard) | Can run in parallel with | Unblocks |
| --- | --- | --- | --- |
| P0 | owner approval of v1.1 | Task 3 spec; spike builds | everything |
| P1.1–P1.4 | P0 | P2a, spikes | P2b, P3 |
| P1.5–P1.6 | P1.1–P1.3 | P2a, P2b, P3 | P4 |
| P1.7 | P0 | P1.1–P1.6 | P9 |
| P2a | P0 | P1, P3, S2, S3 | P2b, P4, P5, P6 |
| P2b | P2a, P1.1–P1.4 | P3 | P4 |
| P3 | P0, P1.4, S4 | P2a, P2b | P4, P5, P6, P9, P10 |
| P4 | P2b, P3, P1.5–P1.6, Task 3 spec, D1, D2, D12 | P9 engines, S2, S3 | P5, P6, P7 |
| P5 | P4, P3, P2a | P6 | P7, P8 |
| P6 | P3, P2a, S3 | P5 | P7, P8 |
| P7 | P4, P5, P6, S2, D6 | P8, P9 | P10 |
| P8 | P5, P6 | P7, P9 | P10, P11 |
| P9 | P1.7, P3, P4, P2a | P5 to P8 | P10 |
| P10 | P3, P5, P6, P7, P9, D1, D2, D3 | P8 | P11, P12 |
| P11 | P8, P10, D7 | none | P12 |
| P12 | all included phases | none | cutover |

**Critical path.** P0, P1.1–P1.4, P3, P4, then P5 and P6 in parallel, P7, P10, P12. P2a and P2b run beside P1 and P3 and join at P4. **Changes from v1.0:** P5 and P6 are parallel, not serial; P2b and P7 are on the graph (v1.0 omitted both); P8 needs only P5 and P6, so it is off the critical path. **Cycle check:** every edge points from an earlier item or a spike to a later one; no phase needs something built after it. `VoiceCue` and the SessionPill interface live in P2a so P5 and P6 do not depend on each other.

### G2. Spikes

- **S1 Glass cost on real compositions** (N05 re-scoped). Needs P2a. Plan-like scroll with nav glass and top fade. Compare real blur, translucent without blur, and solid. Frame times, animations, nav transitions, screen-off and resume, memory, on the owner phone and a lower-end device if one exists. Output: report with p50 and p95 frame time and jank percentage; thresholds agreed after the baseline.
- **S2 Steps.** Needs P0 only. Protocol S2-01 to S2-12 (F8). Output: decision D6.
- **S3 GPS and run recovery.** Needs P0 only. Cases in I2. Output: the F7a table filled with observed behaviour, and the checkpoint interval.
- **S4 Test stack.** Needs P0. F12. Output: ADR.
- **S5 Navigation and predictive back.** Needs P0, better with P2a. Output: ADR.

**Common Definition of Done (every phase).** CI green. Listed tests pass, and results are recorded as \[S\] with what was run. Evidence and untested items logged in `docs/log/`. Touched `FEATURE_LEDGER.md` rows updated. No legacy file, ID, key or schema changed. Owner device check where the phase says so.

### P0. Engineering baseline and gates

- **Objective:** make change safe; resolve N04; prepare the spikes.
- **Scope:** P0.1 `unit` job in `.github/workflows/build.yml`. P0.2 test dependencies in `gradle/libs.versions.toml` (JUnit 4, kotlin.test, coroutines-test). P0.3 `:domain` JVM module (`settings.gradle.kts`, `domain/build.gradle.kts`), no Android imports. P0.4 pipeline decisions D15, D17, D18 applied to `.github/workflows/apply-update.yml`. P0.5 spike builds S2 and S3 (debug-only, proposed `app/src/spike/`). P0.6 S4 and S5. P0.7 N04 owner check. P0.8 `AERUNO_HANDOFF/CURRENT_STATE.md`, `AERUNO_HANDOFF/FEATURE_LEDGER.md`, B9 fixes. P0.9 Gradle wrapper only if local builds exist.
- **Depends on:** owner approval of v1.1. **Parallel:** Task 3 spec, spikes.
- **Deliverables:** `unit` job, one domain test, one app unit test, spike APKs, docs.
- **Tests:** CI fails on a deliberately failing test, once, in a throwaway commit.
- **Acceptance:** CI runs tests, lint and `assembleDebug` green; the APK installs; N04 recorded as pass, fail or replaced.
- **Risks:** plugin compatibility with Kotlin 2.3.0 and AGP 8.13.2 \[U\]; first CI compile of Kotlin written offline.
- **Exit:** owner confirms the CI result; log entry written.

### P1. Domain core

- **Objective:** one source of truth for day status and progress.
- **Scope:** P1.1 `ProgrammeCalendar` (date and index, programme weeks, trailing placeholders). P1.2 `DayStatusResolver` (status, session kind, temporal). P1.3 `ProgressMetrics` (week x of y, programme %, concluded versus completed). P1.4 models and ports `ProgrammeRepository`, `ProgressRepository`, `Clock`. P1.5 `Reschedule` (schedule map, inserted rest, `evaluateRescheduleBlock`). P1.6 `MonthGrid` for Task 3. P1.7 golden-generator skeleton in `tools/`.
- **Depends on:** P0 (P1.5 and P1.6 need P1.1–P1.3). **Parallel:** P2a, P3 after P1.4, spikes.
- **Deliverables:** pure Kotlin API in `domain/src/main/kotlin/`, tests in `domain/src/test/kotlin/`.
- **Tests:** E12 fixtures; placeholder counts 0, 6, 4; DST, month and year boundaries in three time zones; temporal states including before start and after end; `MonthGrid` cases (E12).
- **Acceptance:** all fixtures pass in CI; zero Android imports, enforced by the build.
- **Risks:** schedule-map edge cases.
- **Exit:** JS-to-Kotlin mapping table recorded.

### P2a. Native shell and visual foundation

- **Objective:** the shell on which screens are built.
- **Scope:** P2a.1 theme roles, Forest, contrast test. P2a.2 test-only palette in `src/debug` and `src/test`, literal-colour check. P2a.3 `DisplayHero` (Variant C) and timer style (Option 2, fixed-width digit slots). P2a.4 glass components and FX level (Full, Reduced, Solid). P2a.5 FloatingNav (fixed, D11), nav graph, predictive back. P2a.6 SessionPill skeleton and `VoiceCue` interface. P2a.7 move N02–N04 screens to `app/src/debug/` (needs D18 or a manual step). P2a.8 S1 harness.
- **Depends on:** P0. **Parallel:** P1, P3, S2, S3.
- **Deliverables:** shell with five empty tab destinations; theme; glass; S1 report.
- **Tests:** Compose UI tests (tab state kept, back order) once S4 allows; layouts at font scale 1.3 and 2.0 without clipping; contrast test; S1 numbers.
- **Acceptance:** owner phone shows nav, fade and pill; S1 compares the three material levels; TalkBack labels on nav; E11 acceptance met.
- **Risks:** Haze behaviour \[U\]; glass cost.
- **Exit:** owner phone check logged; S1 and S5 ADRs.

### P2b. Native Plan tracer

- **Objective:** the first real screen, on the canonical model.
- **Scope:** P2b.1 `WeeklyRhythm` with the full-bleed tiled hit row (E8). P2b.2 `SessionCard`. P2b.3 `ProgressCard`. P2b.4 seeded in-memory implementations of the P1.4 ports. P2b.5 ViewModel and state. P2b.6 tests and phone verification.
- **Depends on:** P2a, P1.1–P1.4. **Parallel:** P3.
- **Deliverables:** the Task 2 trio on seeded data, with no business logic in the UI.
- **Tests:** ViewModel tests for ready, in progress, complete, closed, rest, edited, swapped; bounds test; 70-tap protocol; TalkBack.
- **Acceptance:** parity with approved HTML states (checklist); metrics equal the fixtures; touch criteria met at 360, 390, 412 dp (UNVERIFIED until run).
- **Risks:** hit-row gesture-edge cases.
- **Exit:** owner approves on the phone.

### P3. Persistence and data foundation

- **Objective:** durable, migratable storage and the legacy-backup parser.
- **Scope:** P3.1 Room v1 (`programme`, `day_progress`, `day_edit`, `day_swap`) with exported schema. P3.2 DataStore. P3.3 repositories implementing the ports. P3.4 `AppContainer`. P3.5 clock and midnight rollover flow. P3.6 snapshot utility. P3.7 legacy backup parser, validator and dry-run report (no writes). P3.8 synthetic fixtures for H6. P3.9 test setup per S4.
- **Depends on:** P0, P1.4, S4. **Parallel:** P2a, P2b.
- **Tests:** DAO tests; migration harness; selected day survives process death; parser accepts valid and rejects malformed files (wrong app, schema above 2, caps, bad keys).
- **Acceptance:** parser counts match the fixtures; an interrupted write leaves a consistent database.
- **Risks:** schema churn; KSP and Room versions \[U\].
- **Exit:** schema JSON committed; D1 decided before any real data.

### P4. Plan slice

- **Objective:** the complete Plan journey.
- **Scope:** P4.1 `exdb` catalogue asset and loader, swap rules. P4.2 default plan. P4.3 Plan screen on Room. P4.4 Day Actions (edit, swap, reschedule, finish or reopen, rest or close). P4.5 Manage Plan (after D12). P4.6 Full Plan Calendar: spec, `MonthGrid`, Compose. P4.7 first importer write path (programmes, progress, edits, profile) with preview and snapshot. P4.8 beta identity in use.
- **Depends on:** P2b, P3, P1.5, P1.6, Task 3 spec, D1, D2, D12. **Parallel:** P9 engines, S2, S3.
- **Tests:** ViewModel per state. Compose: selecting a day does not open Day Actions; the CTA and three-dot do; week navigation boundaries; calendar for 28 to 31-day months and all seven start weekdays; Progress Card sync after commit; nested Swap commits only with its parent Edit. Importer tests.
- **Acceptance:** parity checklist against approved HTML states; Task 3 matches its spec on the phone; owner opens his own imported programme and walks J4.
- **Risks:** Manage Plan scope; legacy `swaps` absent from backups.
- **Exit:** ledger rows 3, 10, 12, 20, 22 updated.

### P5. Workout session

- **Objective:** run strength sessions reliably.
- **Scope:** P5.1 `SessionEngine` with event log. P5.2 set logging UI. P5.3 progression, loads, PR pills. P5.4 timers and rest cue. P5.5 live SessionPill. P5.6 interrupted-session recovery. P5.7 exercise library UI. P5.8 decide foreground service versus in-process timers (rest cue with screen off).
- **Depends on:** P4, P3, P2a. **Parallel:** P6.
- **Tests:** golden for progression and loads; fake-clock drift tests; instrumented process death; screen-off rest cue.
- **Acceptance:** a 30 min session with screen lock and app switch keeps elapsed time within 1 s on the owner phone; a killed process restores to the recovery sheet.
- **Risks:** rest cue with screen off; battery.
- **Exit:** ledger rows 7, 8, 10, 25 updated.

### P6. Running

- **Objective:** GPS run and walk with a recoverable data model.
- **Scope:** P6.1 `RunTrackFilter` port (golden against JS `Track` and `RunTrack.java`). P6.2 `RunMath`. P6.3 `LocationSource` plus fake GPX source. P6.4 event log, checkpoints, heartbeat. P6.5 `RunService`. P6.6 handling for interruption classes 1 to 10 and the recovery sheet. P6.7 run UI states. P6.8 summary, route map, GPX.
- **Depends on:** P3, P2a, S3. **Parallel:** P5.
- **Tests:** golden for filter, splits, best efforts and GPX against legacy output on `legacy-reference/tests/gps_sim.js` tracks (same algorithm; tolerance 1e-6); fake-source replay; T1 and T2 (F7); per-class recovery tests; device protocol I2.
- **Acceptance:** F7a filled with observed behaviour; T1 and T2 met for the classes they apply to; 5 km outdoor run within an agreed tolerance of a reference; 30 min screen-off run without gaps; recovery sheet works for every class.
- **Risks:** OEM kills; foreground-service rules at targetSdk 36 \[U\]; GPS quality.
- **Exit:** ledger rows 13, 14, 25 updated.

### P7. Steps and Today

- **Objective:** reliable steps and the Today screen.
- **Scope:** P7.1 `StepSource` per the S2 decision. P7.2 `steps_day` and the estimated flag. P7.3 rollover and time-zone handling. P7.4 Today screen (brief first).
- **Depends on:** S2, D6, P3, P4, P5, P6. **Parallel:** P8, P9.
- **Tests:** fake-sensor unit tests (reboot, midnight, zone change, counter reset); the S2 protocol on the owner phone.
- **Acceptance:** the F8 pass rules for the selected approach; Today states follow the day status.
- **Risks:** Doze, standby, OEM behaviour.
- **Exit:** ledger rows 1, 15 updated.

### P8. Progress

- **Objective:** history, totals, PRs.
- **Scope:** P8.1 Room aggregates. P8.2 history list. P8.3 run detail. P8.4 PRs and trends. P8.5 weekly review and body map only if included (D7).
- **Depends on:** P5, P6. **Parallel:** P7, P9.
- **Tests:** aggregate query tests on fixture logs; chart data; TalkBack summaries.
- **Acceptance:** numbers equal domain results on fixtures; owner compares with his own imported data.
- **Risks:** chart accessibility; long-history performance.
- **Exit:** ledger rows 16, 18 updated.

### P9. Profile, settings, onboarding, engines

- **Objective:** first run, personalisation, goals.
- **Scope:** P9.1 profile validation port. P9.2 wizard UI. P9.3 `plangen`, `levelcalc`, `retest` ports. P9.4 builder and `vplan`. P9.5 Smart Week. P9.6 readiness. P9.7 streak definition. P9.8 reminders and nudges. P9.9 Me settings and FX level.
- **Depends on:** P1.7, P3, P4, P2a. **Parallel:** P5 to P8.
- **Tests:** golden for engines; fake alarm manager; boot re-arm instrumented.
- **Acceptance:** a new install with a given profile generates the same plan as legacy (golden); a reminder fires within the inexact window on the phone.
- **Risks:** design backlog; streak undefined.
- **Exit:** ledger rows 2, 4, 5, 6, 19, 23, 28 updated.

### P10. Data complete

- **Objective:** move data in and out safely.
- **Scope:** P10.1 native export and import envelope. P10.2 legacy importer complete (runs, logs, steps, prefs). P10.3 loss disclosure UI. P10.4 undo. P10.5 duplicate protection. P10.6 interrupted-import recovery. P10.7 sync file if included.
- **Depends on:** P3, P5, P6, P7, P9; D1, D2, D3. **Parallel:** P8.
- **Tests:** the H7 controls: normal, large, malformed, duplicate, interrupted and partially invalid imports; native export then import identical; recomputed statuses compared with legacy progress.
- **Acceptance:** a redacted real backup imports with a report matching expected counts; lossy fields disclosed; undo works.
- **Risks:** fidelity gaps; route semantics.
- **Exit:** ledger rows 20, 21, 22 classified.

### P11. Extras

- **Objective:** remaining inventory items the owner includes.
- **Scope:** items classified by D7: widgets, share cards, weather, app icons, online library, help, hands-free, body map.
- **Depends on:** P8, P10, D7. **Tests and acceptance:** a per-item checklist written when the item is approved.
- **Risks:** scope; new permissions such as INTERNET.
- **Exit:** each item is Migrated and verified, Deferred with approval, or Dropped with approval.

### P12. Hardening and release candidate

- **Objective:** a Release 1 candidate.
- **Scope:** P12.1 accessibility audit. P12.2 performance, battery, thermal. P12.3 lifecycle matrix. P12.4 upgrade test. P12.5 privacy and permission disclosures. P12.6 production identity and signing. P12.7 ledger closure. P12.8 cutover plan.
- **Depends on:** all included phases.
- **Tests:** the section I must-verify list.
- **Acceptance:** every must-verify item passes; ledger conditions for the candidate stage met (K).
- **Risks:** late discoveries; key custody.
- **Exit:** the owner signs the candidate on the device.

## H. Data and migration strategy

### H1. Verified legacy facts \[V `core/store.js`, `core/data-io.js`, `core/state.js`; `DATA_AND_MIGRATION.md`\]

- **Storage.** WebView localStorage key `aryaApp2` holds the whole `APP` object as one JSON string (older key `arya28v1`). Safety copies in localStorage: `aryaApp2.bak` (daily), `.premig`, `.bad`, `.preimport`. Run state: `aryaRun1`, `aryaLast1`. Onboarding: `aryaOnboardDraft`, `aryaOnboardSkip`. UI keys: `axLite`, `axLiteAuto`, `axSync`, `axWx`, `axTips`. IndexedDB `aryafit-lib`. SharedPreferences: `arya_steps` (`d_yyyy-MM-dd`), `arya_sync`, `arya_voice`, `arya_widget`.
- **Schema.** `AXSCHEMA = 2`; migrations baseline and profile.
- **Backup envelope v2.** app `arya-28day-tracker`, version 2, schema, exported, active, meta, prefs (whole `PR`), profile, plans keyed by plan ID with plan, progress, schedMap, workoutEdits, routes, rsum, gen.
- **Import is a destructive replace.** Imported plans replace `APP.plans`; at most 12 plans; snapshot `aryaApp2.preimport` taken first.
- **Schedule map** kept only if it holds an inserted rest; at most 500 entries; values from -1 up to the plan length.
- **Progress keys accepted:** `<i>:wu`, `<i>:cd`, `<i>:j`, `<i>:e<n>`, `<i>:h<n>` (value 1) and numeric `w`, `r`, `g`, `s`, `x`, `jt`, `wk` followed by a day index of up to 3 digits. Meanings: w workout seconds, r run seconds, g metres, s steps, jt jog time, wk walk time, x day close (1 rest, 2 closed).
- **Routes:** first 520 points per run and 10 runs per day kept.
- **Prefs:** `restorePrefs()` keeps 40 whitelisted keys only: `brain, snd, auto, gps, hap, exi, exAnim, nga, ncp, voi, ap, met, amo, v2, nud, gls, spm, acc, v2Accent, v2Theme, v2ReduceMotion, v2Intro, v2Fx, goal, skin, lvl, lrd, rmt, sore, routes, reps, setLog, wtLog, body, fit, rd, rdAp, rdOv, ds, sg`. This closes an open question in `DATA_AND_MIGRATION.md`.
- **Not in the backup (lost by export and import):** `swaps` (`plan.swaps`, written by `features/swap.js`; no match in `data-io.js`), live run state, weather cache, help tips, sync state, voice, widget and icon choice, IndexedDB library, onboarding draft.

**Added in v1.1 \[V `restorePrefs` in `core/data-io.js`; `docs/onboarding/02_DATA_MODEL.md`\].** `skin` has six values: classic, oldmoney, modern, professional, midnight, sunset. `v2Accent`: blue, ruby, teal, orange, gold. `v2Theme`: dark, light, system. `v2Fx`: full, lite, solid. `acc` is a free hex colour. Numeric prefs are range-checked: `goal` 0.5 to 42, `sg` 1000 to 50000, `spm` 100 to 220, `lvl` 0 to 11, `lrd` 0 to 400; `rmt` is HH:MM. Day keys use up to three digits. Profile data is `APP.profile` (schema v1). `plans[id].gen` holds generator inputs. A backup carries the whole `PR` object, but only 40 keys survive an import.

### H2. Proposed strategy \[I\]

Route M2, side by side. The native app installs under a new app ID. Legacy stays untouched. The owner exports from legacy with its existing Export. The native app imports the file through SAF open-document.

Pipeline: lenient parse, validate (schema at most 2, caps, key patterns, ranges), dry-run report, preview sheet (counts per programme, runs, logs, step days, warnings, rejected items), explicit confirm, snapshot, one Room transaction, verify counts, summary, undo by snapshot.

| Legacy | Native |
| --- | --- |
| `plans[id].plan` | `programme.templateJson`, through a ported `vplan` validator |
| `.progress` keys | typed `day_progress` rows |
| `.schedMap` | `programme.schedule` (-1 means inserted rest) |
| `.workoutEdits` | `day_edit` (sets, reps) |
| `.routes`, `.rsum` | `run`, `run_point`, `run_summary` |
| prefs `wtLog`, `setLog`, `reps` | `set_log` |
| prefs `ds` | `steps_day` (day totals only) |
| other whitelisted prefs | DataStore |
| `profile`, `gen` | `profile`, `programme.gen` |

- Semantics: default is Add (imported programmes arrive as new, de-duplicated by content hash). Replace-all offered with a snapshot. Owner chooses (D2).
- Fidelity gaps: swaps, voice, widget and icon prefs, live run, weather cache.
- Whether legacy routes ever exceed 520 points is untraced \[U\]. The native importer must not truncate; it validates shape and size instead.
- Native programme IDs are new. Legacy IDs kept in an `origin` column for traceability.

### H3. Identity and signing options (owner decision D1)

| Option | Effect | Risk |
| --- | --- | --- |
| New app ID, side by side (M2) | Separate data. Clean import. Legacy keeps working | Two apps coexist until cutover |
| Reuse `com.arya.fit3` and the legacy key (M3) | In-place update. SharedPreferences survive | The legacy key is a fixed debug keystore committed in the legacy repo \[V\]; anyone with the file can sign an update. WebView localStorage still needs an export step |
| New ID plus private release key | Proper release identity | Key custody and backup must be solved |

Recommendation \[I\]: M2 with a final new ID chosen before the first real-data import, because changing the ID later creates a new data silo. M4 (hidden WebView) rejected: needs the same ID, untested, hacky \[D\].

### H3b. App identity by stage

| Stage | App ID | Signing | Coexists with legacy | Data |
| --- | --- | --- | --- | --- |
| Prototype (today) | `com.aeruno.nativeprototype` | fresh debug key every CI build | yes | none; every install means uninstall, which erases data |
| Native Beta | `<production ID>.beta` (proposal, D1) | stable beta key kept as a repo secret or equivalent, with a copy held by the owner (D19) | yes | real data through import; updates in place |
| Release 1 candidate | `<production ID>` (proposal) | production release key, private, never committed | yes | beta to candidate by native export and import, because the IDs differ |
| Final cutover | `<production ID>` | same production key | legacy stays installed until the owner removes it | no automatic move from legacy. Final legacy export, import, verify, then optional uninstall |

- Update compatibility needs the same ID and the same key. Changing either means uninstall and data loss.
- The legacy ID `com.arya.fit3` is never used by native before cutover is approved \[O\]; reuse would overwrite the legacy app.
- The production ID is decided before the first real-data import (D1). Secrets in this public repo are an explicit owner decision, because `AGENTS.md` currently says no secrets are needed (D19).

### H4. Open questions

- Production ID, repository strategy, signing custody, distribution (D1).
- A redacted real backup for fixtures, never stored in a public repo.
- Add versus replace (D2). `allowBackup` and extraction rules (D3).
- Which low-value legacy features to drop (D7).
- Steps history: only `prefs.ds` day totals can migrate.

### H5. Safety rules

- Legacy repo, app, ID, key, `aryaApp2` and backup format stay untouched \[O\].
- Personal backups never enter the public repository.
- Import needs explicit user action and always shows a report.
- Every import is undoable until the next import or until the snapshot is cleared by the user.

### H6. Legacy-to-native data fidelity matrix

Fidelity classes: Full, Mapped, Lossy, Absent (not in the backup), Dropped. Sources: `core/data-io.js` (`pack`, `restorePrefs`), `core/store.js`, `docs/onboarding/02_DATA_MODEL.md`, `features/swap.js` \[V\]. 'Meaning not traced' means the field is validated by legacy code but its use was not followed \[U\].

| Legacy field | Native destination | Rule | Fidelity | Limits and rollback |
| --- | --- | --- | --- | --- |
| `profile` | `profile` | known fields validated by the ported profile cleaner; ranges per the data model | Full | unknown fields were never kept; rollback by snapshot |
| `plans[id].plan` | `programme.templateJson` | validated by ported `vplan`; at most 12 plans | Full | content outside `vplan` was not exported |
| `gen` | `programme.gen` | JSON | Full | none |
| progress ticks `<i>:wu`, `:cd`, `:j`, `:e<n>`, `:h<n>` | `day_progress` ticks | value 1; index below plan length | Full | meaning of `h<n>` not traced |
| progress numbers `w r g s x jt wk` | `day_progress` columns | integer 1 to 199,999; `x` 1 rest, 2 closed | Full | none |
| `schedMap` | `programme.schedule` | -1 to length minus 1; at most 500; present only with an inserted rest | Full | none |
| `workoutEdits` | `day_edit` | sets and reps only | Full | other fields never existed |
| `swaps` (`plan.swaps`) | `day_swap` | not in the backup | **Absent** | cannot come from a backup; reading legacy storage directly is not allowed \[O\]. Disclosed; owner accepts the loss or re-swaps by hand |
| `routes` (per plan, per day) | `run_point` | legacy import keeps the first 520 points per run and 10 runs per day | Possible loss if exports hold more \[U\] | native importer keeps all points and validates shape and size |
| `rsum` | `run_summary` | range-checked numbers per run | Full for kept fields | unknown keys dropped by legacy |
| `prefs.routes` (older store) | `run_point` fallback | used only if plan routes are missing | Mapped | duplicates removed by content hash |
| `prefs.setLog`, `prefs.reps` | `set_log` | exercise to day to numbers 0 to 500 | Full | meaning of `reps` pairs not traced |
| `prefs.wtLog` | `weight_log` | ported `cleanLog` | Full | none |
| `prefs.body`, `prefs.fit` | `body_log`, `fitness_test` | number arrays, caps 400 and 100 | Mapped | meanings not traced |
| `prefs.brain` | `daily_checkin` | date to three values 0 to 2, cap 400 | Mapped | meaning not traced |
| `prefs.rd`, `rdAp`, `rdOv`, `lrd`, `sore` | readiness tables | readiness values, applied adjustments, overrides, last run day, soreness per muscle | Mapped if readiness is included (ledger 2) | otherwise a disclosed drop |
| `prefs.ds` | `steps_day` | ISO date to steps 0 to 200,000, cap 500 days | Full for day totals | no intraday data |
| `prefs.sg`, `goal`, `lvl`, `rmt`, `spm` | DataStore | range-checked scalars | Mapped | meaning of `goal` and `lvl` to confirm |
| `prefs.nud` | DataStore nudges | ported `AxNudge.clean` | Mapped | depends on ledger 23 |
| toggles `snd auto gps hap exi exAnim nga ncp voi ap met amo` | DataStore booleans | 0 or 1 | Mapped per feature | toggles for unbuilt features kept raw in `import_meta` |
| appearance: `skin` (6), `v2Accent` (5), `v2Theme` (3), `acc`, `gls`, `v2Fx` (3), `v2ReduceMotion`, `v2Intro` | DataStore appearance | `oldmoney` maps to Forest; `v2Fx` to FX level; `v2ReduceMotion` to reduce motion. Other skins, accents, `v2Theme` and `acc` have no production equivalent | Lossy by design | disclosed; raw values kept in `import_meta`; D13 decides future palettes |
| `meta`, `exported`, `active` | validation, `programme.active` | counts checked after import | Full | none |
| `v2` flag and other unwhitelisted prefs | none | already dropped by the legacy importer | Dropped | none |
| in-progress run (`aryaRun1`, `aryaLast1`) | none | not in the backup | Absent | disclosed; finish or discard the run in legacy before exporting |
| `arya_steps` daily detail | none | only `prefs.ds` day totals travel | Absent beyond `ds` | disclosed |
| `arya_voice`, `arya_widget`, `arya_sync`, icon choice | none | not in the backup | Absent | set up again in native |
| IndexedDB `aryafit-lib` | none | not in the backup | Absent | re-download if the online library is included |
| streaks and analytics | derived | recomputed from imported progress and steps | Derived | streak definition location unknown \[U\]; recomputed values compared with legacy values on the owner's data (H7) |

### H7. Migration controls

- **Backup validation:** size cap, UTF-8 JSON, envelope check (`app` is `arya-28day-tracker`, version 2, schema at most 2; newer is refused), per-field validation with the ported rules. Unknown fields are reported, never silently kept or dropped.
- **Snapshot before migration:** copy of the Room database and DataStore files in app-private storage. Kept until the owner clears it or a later import replaces it.
- **Preview:** counts per entity, date ranges, size, and the list of Absent and Lossy fields from H6 in plain words. The owner confirms each lossy category (swaps, appearance prefs, routes if affected) before anything is written.
- **Transaction:** one Room transaction for database content; DataStore written after commit; a marker row `import_job(id, hash, state)` is written first.
- **Validation after:** recount; checksum of each imported plan; day status and progress recomputed through the domain and compared with the legacy progress for every plan day. A mismatch blocks Finish and offers rollback.
- **Reporting:** a saved import report (counts, warnings, lossy fields) viewable in Me, Data.
- **Undo:** restore the snapshot; available until the next import or until the owner clears it.
- **Duplicate protection:** content hash of the file and of each plan; a repeat shows 'already imported' with a choice to skip.
- **Interrupted migration:** a job left in state started without commit rolls back to the snapshot automatically on next launch, and the owner is told.
- **Rule:** a field that cannot be preserved is disclosed before import and needs an explicit choice. Nothing is dropped silently.
- **Legacy:** the import reads a file only. Legacy stays untouched and remains the fallback until cutover.
- **Order:** the first importer path (P4.7) covers programmes, progress, edits and profile. The rest arrives in P10.

## I. Quality assurance strategy

### I1. Test layers (tooling in F12)

- Unit and domain: all rules, calendar, progress, engines. Golden tests against legacy output (F4). Date maths checked over many start dates and zones.
- Database: DAOs, transactions, migrations. Every schema bump ships a migration test and the previous schema JSON. Snapshot restore.
- ViewModel: every screen state including Empty and Error.
- UI: Compose semantics tests on main flows; font scale and TalkBack labels.
- Integration: importer, backup round trip, plan generation to Plan display.

### I2. GPS and background protocol (device)

- Spike S3 builds an APK with a fake `LocationSource` that replays GPX tracks, plus debug buttons for process kill and service stop. `ApplicationExitInfo` reasons are recorded after every kill.
- Cases: 20 random kills during a replay (T1, T2); checkpoint interval trials at 2, 5 and 10 s with write cost; force-stop; swipe from recents; reboot; permission revoked in Settings; location toggled off and on; battery saver; airplane mode; signal-loss injection (30 s and 120 s gaps); storage-failure injection (repository throws, low storage); heartbeat watchdog.
- Tracks: 400 m known loop, 5 km outdoor, urban-canyon stretch, 5 min stationary.
- Record per class: did tracking continue, what was recovered, what the user saw, what was lost. Results fill the F7a table. Also distance versus reference, gaps, elapsed error and battery drop per 30 min.

### I3. Steps protocol

Protocol S2-01 to S2-12 in F8: ground truth, error calculation, run counts, pass, fail and inconclusive rules. The spike logs raw counter, timestamps, boot count, zone and source. A and C run side by side. Target-device results gate the decision; other devices give compatibility notes.

### I4. Lifecycle

Process death on every screen with state. Split-screen and font-size change. Low-memory kill during a session. Locale, time-zone and date change. Back-stack restore. Deep links from notification and session pill.

### I5. Migration

Normal, large, malformed, duplicate, interrupted, partially invalid, wrong schema. Preview counts equal import results. Undo restores. Native export then import is identical.

### I6. Performance and battery

- N05 harness on the owner phone: scripted Plan scroll, tab switches, sheet open. Compare Full, Reduced, Solid. Report p50 and p95 frame time and jank percentage. Thresholds proposed after the baseline; owner approves \[I\].
- Cold start, memory, 30 min run battery and thermal. StrictMode in debug builds.

### I7. Accessibility

TalkBack pass per screen. Accessibility Scanner. Font scale 1.3 and 2.0. Contrast check of every text role pair in every registered palette. Reduced motion. Focus order. Weekly Rhythm: Compose bounds test and the 70-tap protocol at 360, 390 and 412 dp (E8); TalkBack announces day, status and selection; keyboard navigation where applicable.

### I8. Real-device matrix

Owner phone (Android 16) is the reference. Emulators API 31, 34, 36 for lifecycle. A lower-end device if available \[I\]. Browser QA never substitutes for device QA \[O\].

### I9. Must verify before release

1. All acceptance items for included features pass.
2. `FEATURE_LEDGER.md` has zero Open rows; every row is Migrated and verified, Deferred with approval, or Dropped with approval.
3. Redacted real backup imports; fidelity matrix reviewed; losses disclosed; round trip; undo.
4. GPS: F7a filled with observed behaviour; T1 and T2 met where they apply; no lost runs in the protocol.
5. Steps: the S2 pass rules for the chosen approach.
6. Reminders fire after reboot and time change.
7. Permissions granted, denied and revoked each handled.
8. Accessibility checks pass; no clipped text at 2.0; Weekly Rhythm touch criteria met.
9. Frame and battery results meet the agreed thresholds.
10. Upgrade test: install the previous candidate, update in place, data intact.
11. Identity, signing, privacy and permission disclosures decided and recorded.
12. No legacy artefact changed; legacy installable and working.

### I10. Toolchain verification (UNVERIFIED until run)

Robolectric and Compose UI tests on API 36 (S4). Room with KSP on Kotlin 2.3.0 (P3). Haze progressive-blur compile and render (P0, S1). Navigation library and predictive back (S5). Compose bounds behaviour of the Weekly Rhythm (P2b). No test framework is locked before S4. Each item is recorded as an ADR in `docs/log/` with the exact versions used.

### I11. Glass performance method

- Three materials compared on the same screens: real blur, translucent without blur, solid.
- Metrics: frame time (p50, p95), jank percentage, memory, battery and heat over a scripted session.
- Scenarios: scrolling, animations, navigation transitions, screen-off and resume.
- Devices: owner phone; a lower-end device where one exists.
- Production use of glass follows measured results. Screenshots prove nothing about frame time.

## J. Risk register

Format: severity / probability.

- **R1 Run service killed or gappy on OEM power management.** High / Medium. Impact: lost or short runs. Mitigation: service started from visible UI, persisted checkpoints, Interrupted recovery, protocol I2, battery guidance in Me. Decision: none.
- **R2 Steps wrong after reboot, Doze or midnight.** High / Medium. Impact: wrong totals, broken Today. Mitigation: spike S2, boot-count detection, protocol I3. Decision: D6.
- **R3 Glass cost on real screens.** Medium / Medium. Impact: jank, heat. Mitigation: S1, blur budget, FX level, solid fallback. Decision: thresholds (I6).
- **R4 Variant C or timer face mis-implemented, clipped at large text.** Medium / Medium. Mitigation: `DisplayHero` with layout compensation, font-scale tests, fixed-width timer slots. Decision: none.
- **R5 Migration fidelity gaps.** High / Medium. Impact: silent data loss. Mitigation: dry-run report, snapshot, redacted real backup, swaps called out. Decision: D1, D2.
- **R6 Identity and signing.** High / Medium. Impact: data silo or insecure update path. Mitigation: new ID, private release key. Decision: D1.
- **R7 No test infrastructure; CI-only builds.** High / High. Impact: regressions, slow feedback. Mitigation: P0, JVM domain tests, small PRs, wrapper. Decision: D10.
- **R8 Scope and parity creep across 34 features.** Medium / High. Mitigation: include, defer, drop list; vertical slices. Decision: D7.
- **R9 Stale or contradictory docs mislead people and tools.** Medium / High. Mitigation: B9 fixes, one state doc, `docs/log` discipline. Decision: owner OK to edit docs.
- **R10 Design and implementation drift.** Medium / Medium. Mitigation: behaviour specs, canonical model in domain, parity checklists, conflict list B8.
- **R11 Accessibility versus expressive type (ghost numerals, 42 dp cells).** Medium / Medium. Mitigation: E8, tests, device check.
- **R12 Library and toolchain churn (Haze, BOM, Kotlin, AGP, KSP).** Medium / Medium. Mitigation: pinned versions, isolated upgrade PRs.
- **R13 Android rules (foreground-service starts, exact alarms, predictive back, large screens at targetSdk 36).** Medium / Medium. Mitigation: device verification, no exact alarms, minimal permissions.
- **R14 Public-repo exposure of backups, keys or location data.** High / Low. Mitigation: key-file guard exists \[V\]; extend it to backup-like files; never commit personal data.
- **R15 One reference device, one owner.** Medium / High. Mitigation: emulator matrix, scripted checklists, small slices. Decision: whether to find a second device.
- **R16 Day, time-zone and DST errors.** Medium / Medium. Mitigation: `LocalDate`, injected clock, tests in three zones, rollover flow.
- **R17 Database corruption; `allowBackup=false` means no cloud restore.** High / Low. Mitigation: snapshots, export reminders, recovery UI. Decision: D3.

* **R18 Theme retrofit and contrast failures.** Medium / High. Impact: every screen touched when palettes arrive; unreadable text on new palettes. Mitigation: E11 from P2a, literal check in CI, contrast test per palette. Decision: D13.
* **R19 Design-first waterfall.** Medium / Low after D16 and D10. Impact: long design effort with no native feedback. Mitigation: Compose-first, tracer bullet, overlap.
* **R20 Untested changes landing on `main` through the update-ZIP flow.** Medium / High. Impact: broken build or data code on `main`, hard to roll back. Mitigation: pre-flight tests or last-green tag, verify-before-apply, restore zip. Decision: D17.
* **R21 Steps attribution not achievable on the target device.** Medium / Medium. Mitigation: S2 protocol, estimated flag, owner decides presentation. Decision: D6.
* **R22 Run recovery limits (restart cannot read location, OEM kills).** High / Medium. Mitigation: explicit interruption model, no silent resume, S3. Decision: D21.
* **R23 A legacy feature silently disappears.** High / Medium. Mitigation: `FEATURE_LEDGER.md`; zero open rows at cutover. Decision: D14.
* **R24 Token secret in a public repo, if `.github/` updates are restored.** Medium / Low. Mitigation: fine-grained token limited to this repo with expiry, Contents and Workflows only, YAML validation, no use on untrusted triggers. Decision: D18.
* **R25 Unstable signing key breaks in-place updates and wipes data.** High / High. Mitigation: stable beta key before dogfooding. Decision: D19.

## K. Final milestone plan

No dates. Ordered by dependency. Each milestone ends at an owner gate.

- **Done:** Path A chosen. G01 Task 1 and 2 approved. Master plan v1.0.
- **YOU ARE HERE:** owner review of v1.1.
- **M0 Baseline:** P0 done. N04 resolved. CI tests running. Spike builds S2 and S3 installed. D15, D17, D18 applied. Gate: owner confirms the CI result.
- **M1 Tracer bullet:** P1.1–P1.4, P2a, P2b, P3 done. S1, S4, S5 reports. Gate: owner phone check of the shell and the Task 2 trio.
- **M2 Plan complete:** Task 3 spec approved; P4 done with the first importer path. Gate: owner opens his own imported programme and walks J4.
- **M3 Train:** P5. Gate: 30 min session test.
- **M4 Run:** P6 with S3. Gate: run protocol and F7a results.
- **M5 Native Beta:** P7 with S2 and D6, plus M2 to M4; stable beta ID and key (D1, D19). Gate: beta criteria below.
- **M6 History and profile:** P8, P9. Gate: engines match golden output.
- **M7 Data complete:** P10. Gate: redacted real backup imports; fidelity reviewed.
- **M8 Release 1 candidate:** included P11 items and P12. Gate: candidate criteria below.
- **M9 Extras and further palettes:** remaining ledger rows; D13.
- **M10 Final cutover:** criteria below; explicit owner approval.

**Stage 1: Native Beta (M5).** Purpose: early integration and device validation by the owner, beside legacy. Contains: Plan including Task 3 and Day Actions, strength session, run with recovery, steps per S2, Today, history list, export, legacy import for programmes, progress and edits. Known gaps are listed in the beta notes. It is not feature-complete and is never described as a replacement.

**Stage 2: Release 1 candidate (M8).** Every ledger row classified. Every Release 1 row Migrated and verified. Migration fidelity reviewed on the owner's real data. The section I must-verify list passes. Remaining rows Deferred or Dropped only with recorded owner approval.

**Stage 3: Final cutover (M10).** All of: every ledger row Migrated and verified, Deferred with approval, or Dropped with approval, and zero rows Open or unapproved; migration fidelity verified on real data with disclosed losses accepted; backup, restore and undo validated; GPS and steps acceptance satisfied on the target device; core journeys J1 to J8 tested; no unresolved critical data-loss issue; CI green on the release commit and a release build produced; real-device testing complete; production identity and signing in place; explicit owner approval recorded in `docs/log/`. Legacy stays installed, untouched and usable until then, and cutover never removes it.

Visual completion is not feature completion. UI milestones do not close ledger rows; a row closes only with its evidence.

**Release 1 scope line \[I\] (owner decides, D14).** Must have: Plan (all of it), strength session, run with GPX and recovery, steps, Today, Progress basics (history, PRs, totals), Me basics, backup and legacy import, reminders. After Release 1, deferred only with approval: hands-free, online library, body map, weekly card, widgets, app icons, weather, file sync, help layer. Proposed to drop, only with approval: Glass studio and skins (replaced by the theme system), and the loading gate and PWA items (obsolete in native). Appendix 3 lists every row.

## L. Immediate next actions

1. **Owner:** review v1.1. Decide the Approve-now group in Appendix 1 (D4, D10, D11, D14, D17, D18). Depends on: nothing. Files: none.
2. **Owner (one-time, after D18):** paste the revised `.github/workflows/apply-update.yml` by hand in the GitHub editor, and create the token secret yourself. Never share its value. Depends on D17, D18.
3. **Design, text only:** `AERUNO_HANDOFF/specs/G01_TASK3_FULL_PLAN_CALENDAR_SPEC.md` (proposed path) using the E10 brief template, with visual states, the ignore list and `MonthGrid` cases. Depends on `design/plan-screen/G01_V06.1C_TASK_1_2_APPROVED_STATUS_2026-11-29.md` and `AERUNO_HANDOFF/CURRENT_DESIGN_STATE.md`. No HTML.
4. **Docs (after approval):** `AERUNO_HANDOFF/FEATURE_LEDGER.md` from Appendix 3; `AERUNO_HANDOFF/CURRENT_STATE.md`; B9 fixes in `AERUNO_HANDOFF/DESIGN_SYSTEM.md`, `AGENTS.md` (sections 0 and 7), `START_HERE.md`, `AERUNO_HANDOFF/ARCHITECTURE.md`, the closed-day wording in `design/plan-screen/G01_V06.1C_TASK_1_2_APPROVED_STATUS_2026-11-29.md`, and the header comment of `app/src/main/java/com/aeruno/nativeprototype/ui/glass/GlassSurface.kt`; a new `docs/log/2026-11-30_*.md` entry.
5. **P0 (after approval):** `.github/workflows/build.yml` (`unit` job), `settings.gradle.kts` (`:domain`), `domain/build.gradle.kts`, `gradle/libs.versions.toml`, `app/build.gradle.kts`. Depends on D15, D17.
6. **P1.1–P1.4:** `domain/src/main/kotlin/` and `domain/src/test/kotlin/` with the E12 fixtures. Depends on P0.
7. **Spike builds S2 and S3** (proposed `app/src/spike/`), then the owner carries the phone per F8 and F7. Depends on P0 only.
8. **P2a:** `app/src/main/java/com/aeruno/nativeprototype/ui/theme/` and `ui/glass/`; move `ui/cardtest`, `ui/specimen`, `ui/topblur` to `app/src/debug/`. Depends on P0, D11, D18 (for the move).
9. **Owner:** export one real legacy backup, redact it, keep it outside the repo, and supply the redacted copy for fixtures. Depends on D1 for where it is stored.
10. **Owner:** N04 phone check (D4), and say whether a PC with Android Studio is available.

## Appendix 1. Decisions requiring owner approval

### A. Already decided by the owner

| ID | Decision | Source |
| --- | --- | --- |
| O1 | Path A: native Kotlin and Jetpack Compose | `AERUNO_HANDOFF/OWNER_ARCHITECTURE_DECISION_2026-11-23.md` |
| O2 | Legacy stays untouched and available as fallback until the owner approves cutover | same; review text |
| O3 | Forest palette; Big Shoulders Display Black, Instrument Serif Italic, Inter | `AERUNO_HANDOFF/CURRENT_DESIGN_STATE.md` |
| O4 | Variant C ×1.14 for designated hero uses | same |
| O5 | Session-pill timer: Big Shoulders Display Option 2 | `AERUNO_HANDOFF/TIMER_FONT_DECISION_2026-11-21.md` |
| O6 | Five tabs: Today, Plan, Train, Progress, Me; not reopened without evidence | same; review text |
| O7 | G01 Task 1 and Task 2 approved. Closed-day semantics as in E12 (settles D5) | `design/plan-screen/G01_V06.1C_TASK_1_2_APPROVED_STATUS_2026-11-29.md`; review text |
| D9 | Forest is the production identity; tokens are theme-ready | review text |
| D16 | Compose-first by default; HTML by exception; Task 3 is spec, domain tests, Compose | review text |
| D15 (first part) | Update-ZIP-only flow preserved unless a limitation is demonstrated | review text |
| O8 | Three stages (beta, Release 1 candidate, cutover); no feature silently dropped | review text |
| O9 | Second palette is test-only; further palettes, dark themes, fonts are owner decisions | review text |

### B. Approve now (needed before P0 starts or finishes)

| ID | Decision | Recommendation | Needed by |
| --- | --- | --- | --- |
| D4 | N04 and N05: close, replace or waive | Close N04 on the phone; replace N05 with spike S1 | P0 exit |
| D10 | Overlap design and foundation work | Yes | P0 start |
| D11 | Navigation: fixed floating nav or retreat on scroll | Fixed (G01 is newer). Revisit only when Today and Train exist | P2a |
| D14 | Stages, Release 1 scope line, `FEATURE_LEDGER.md` | As in K and Appendix 3 | P0.8 |
| D17 | Pre-flight test gate, or last-green tag, or neither | Pre-flight for zips that touch `app/`, `domain/`, `gradle/` | P0.4 |
| D18 | Restore `DELETE.txt` and token-based `.github/` updates in the native `apply-update.yml` | Yes, with a fine-grained token limited to this repo; one-time manual paste | P0.4 and P2a.7 |

### C. Can wait until the phase that needs it

| ID | Decision | Recommendation | Needed by |
| --- | --- | --- | --- |
| D1 | Production app ID, signing custody, repository, distribution | Choose the ID early; beta is ID plus `.beta` | Before P4.7 and any real import |
| D19 | Stable beta signing key and where it lives | Dedicated beta key as a secret, owner keeps a copy | Before the first dogfooding build |
| D2 | Import semantics: add or replace | Add by default; replace-all with snapshot | P4.7 |
| D12 | Manage Plan: approve V05.2.1 or revise | Revise sample data on Task 1 metrics, then approve | P4.5 |
| D22 | Weekly Rhythm hit-region approach | Full-bleed tiles, no drag-scrub (E8) | P2b |
| D20 | Retention of discarded runs | Hidden, kept 30 days | P6.6 |
| D21 | Signal-gap bridging policy | Legacy parity for class 9, flagged | P6.1 |
| D6 | Steps approach | Evidence from S2 decides | After S2 |
| D3 | `allowBackup` and extraction rules | No cloud restore unless export reminders exist | P10 |
| D7 | Include, defer or drop optional features | Per item, using Appendix 3 | P11 |
| D8 | minSdk 31 for release | Keep unless older or low-end users exist | P12 |
| D13 | Additional production palettes, dark themes, font customisation | After the Release 1 candidate | M9 |

Unverified technical assumptions are not decisions. They are listed in Appendix 4.

## Appendix 2. Evidence ledger

- **\[V\] Source read:** native Kotlin, Gradle, manifest, workflows; G01 canonical-model code; both `apply-update.yml` files, `delete-files.yml` and its doc, legacy `docs/WORKFLOW.md`; legacy `RunService`, `RunTrack` (including gap logic), `StepsPlugin`, `store.js`, `data-io.js`, `state.js`, `profile.js`, `swap.js` header, onboarding data model.
- **\[S\] Run in the sandbox:** 16 legacy Node test files pass; G01 final QA file byte-identical to Attempt 4 (same SHA-256); Visual Reference Pack manifest hashes match (21 of 21); approved run CTA labels found in the approved HTML by text search. Nothing else was run. Fixture arithmetic was read from code, not executed \[U\].
- **\[D\] Documented only:** owner device facts, legacy CI build #128, N01 to N03 results, Android platform behaviour at targetSdk 36.
- **\[U\] Not verified:** see Appendix 4.

## Appendix 3. Proposed `FEATURE_LEDGER.md`

Proposed project document at `AERUNO_HANDOFF/FEATURE_LEDGER.md`. The 34 rows come from `AERUNO_HANDOFF/FEATURE_INVENTORY.md` (section C). Allowed states at cutover: **Migrated and verified**, **Deferred with owner approval**, **Dropped with owner approval**. Open is the only other state and must be zero at cutover. Stage codes: B Native Beta, R1 Release 1 candidate, LATER after Release 1, DROP? proposed drop. The stage is a proposal. Deferred and Dropped need a recorded owner approval (date and document). Every row starts Open.

| # | Feature | Proposed stage | State | Evidence to close |
| --- | --- | --- | --- | --- |
| 1 | Today dashboard | B | Open | Today on the phone; ViewModel tests per day state |
| 2 | Readiness | R1 (confirm wanted) | Open | characterization tests from legacy `calc`; owner confirms |
| 3 | Plan, plan list, day view | B | Open | P4 acceptance; J4 walkthrough |
| 4 | Plan generator, first-run wizard | R1 (default plan in B) | Open | golden parity with legacy `plangen` |
| 5 | Plan builder | R1 | Open | `vplan` tests; builder walkthrough |
| 6 | Smart Week | R1 | Open | `coachcalc` golden; apply and undo test |
| 7 | Workout session, set log, progression | B | Open | P5 acceptance; golden progression |
| 8 | Timers, wake lock | B | Open | drift tests; screen-lock test |
| 9 | Hands-free player | LATER | Open | approval to defer, or build checklist |
| 10 | Exercise library (108, 62 with pictures) | B catalogue, R1 UI | Open | all 108 load; image licence check \[U\] |
| 11 | Online library | LATER | Open | approval to defer; INTERNET decision |
| 12 | Swap exercise | B | Open | Day Actions swap tests; schema carries swaps |
| 13 | GPS run tracking | B | Open | P6 acceptance; F7a observed |
| 14 | Run summary, PRs, route map, share, GPX | B summary, route, GPX; R1 share | Open | golden `runcalc` and GPX; share checklist |
| 15 | All-day steps | B | Open | S2 pass rules |
| 16 | Progress, history, analytics | B history; R1 trends | Open | P8 acceptance |
| 17 | Body map and heat | LATER | Open | approval to defer |
| 18 | Weekly review card | LATER | Open | approval to defer |
| 19 | Streaks and goals | R1 | Open | streak definition approved; recomputed values match legacy on real data |
| 20 | Backup export and import | B | Open | P4.7 and P10 acceptance; H7 controls |
| 21 | File sync | LATER | Open | approval to defer, or replaced by manual backup |
| 22 | Storage safety, migrations | B | Open | migration tests; snapshot and recovery test |
| 23 | Notifications, nudges | R1 | Open | boot re-arm and delivery tests |
| 24 | Widgets | LATER | Open | approval to defer |
| 25 | Voice cues | B | Open | audio focus and TTS device check |
| 26 | App icon picker | DROP? | Open | approval to drop or defer |
| 27 | Run weather | LATER | Open | approval; network and location decision |
| 28 | Settings, Glass studio, Lite mode, skins | R1 minimal settings and FX level; Glass studio and skins DROP? | Open | settings checklist; approval for each drop |
| 29 | Help layer | LATER | Open | approval to defer |
| 30 | Loading gate | DROP? (obsolete, platform splash) | Open | approval |
| 31 | Offline/PWA | DROP? (obsolete in native) | Open | approval |
| 32 | Android shell | B | Open | edge-to-edge, insets, predictive back on the phone |
| 33 | Motion | R1 | Open | animation checklist; reduced-motion test |
| 34 | Build and CI tooling | B, continuous | Open | CI jobs green; release pipeline in P12 |

## Appendix 4. Unverified assumptions and what would prove them

| # | Assumption | Proof | Phase |
| --- | --- | --- | --- |
| 1 | Haze 1.7.2 progressive blur compiles and renders on SDK 36 | CI build of N04 and the owner phone check | P0, S1 |
| 2 | Variant C scaling does not clip at font scale 1.3 and 2.0 | Compose layout test and phone | P2a |
| 3 | Weekly Rhythm tiles: width at least 48 dp, no overlap, mis-tap at most 2% at 360, 390, 412 dp | bounds test, 70-tap protocol, Accessibility Scanner | P2b |
| 4 | System gesture zones do not disturb the outer tiles | phone test with gesture and three-button navigation | P2b |
| 5 | Robolectric works with API 36, Kotlin 2.3.0, current Compose | S4 | P0 |
| 6 | Room with KSP works on Kotlin 2.3.0 | CI build with Room | P3 |
| 7 | Navigation library versions and predictive back at targetSdk 36 | S5 and the phone | P2a |
| 8 | Step event timestamps are trustworthy | S2-11 | spike |
| 9 | Snapshot alarm lateness under Doze is acceptable | S2-04, S2-06 | spike |
| 10 | Force-stop and reboot recover steps as claimed | S2-08, S2-09 | spike |
| 11 | A sticky service restart can or cannot read location | S3 | spike |
| 12 | Foreground-service start rules for a location service at targetSdk 36 | S3 | spike |
| 13 | Swipe from recents keeps the run alive on the owner phone | S3 | spike |
| 14 | `ApplicationExitInfo` gives usable exit reasons | S3 | spike |
| 15 | Battery saver with screen off still delivers GPS fixes | S3 | spike |
| 16 | The apply workflow can run tests before pushing | trial run on the owner repo | P0 |
| 17 | The secret `ARYA_PAT` exists in the native repo | owner confirms by name only | P0 |
| 18 | A stable beta key installs over the previous build | two builds installed in place | P0, P4 |
| 19 | Legacy exports hold routes longer than 520 points | inspect a redacted real backup | P3 |
| 20 | Where legacy defines streak | trace the legacy code | P1, P9 |
| 21 | Meaning of `h<n>`, `fit`, `body`, `brain`, `reps` | trace the legacy UI code | P3 |
| 22 | Licence status of exercise images and of scaling the display font | owner or licence review | P2a, P4 |
| 23 | Fixture arithmetic equals code output when run | P1 unit tests in CI | P1 |
| 24 | Legacy Python UI tests pass | run in a browser sandbox | optional |
| 25 | Blur performance on the owner phone and a lower-end device | S1 | P2a |
| 26 | Legacy minSdk and whether older-device users exist | owner answer | before P12 |
| 27 | Native importer on real data | redacted real backup | P4, P10 |
| 28 | A PC with Android Studio is available | owner answer | now |
| 29 | Gradle wrapper jar can be produced and is needed | owner has local builds, or CI generates it | P0 |
| 30 | The owner's JavaScript `update.zip` generator behaves as the workflows expect | owner supplies it, or a test zip is applied | P0 |

## Appendix 5. Requirement crosswalk

| # | Requirement in the review | Where |
| --- | --- | --- |
| 1 | Executive summary | A, Verdict |
| 2 | Current verified project state | B, You are here |
| 3 | Objectives and scope | A, K |
| 4 | Architecture overview | F1, F2 |
| 5 | Module responsibilities | F1, F2, F4 |
| 6 | Dependency graph | G1 |
| 7 | Phased roadmap | G |
| 8 | Feature inventory | C, Appendix 3 |
| 9 | UI and design system strategy | E |
| 10 | G01 continuation | E10, E12, P4.6 |
| 11 | Data migration | H |
| 12 | Steps architecture and acceptance | F8, I3 |
| 13 | GPS architecture and recovery | F7, F7a, I2 |
| 14 | Testing strategy | F12, I |
| 15 | Build and CI | B4, F13 |
| 16 | Existing update-ZIP workflow | B11, F13 |
| 17 | App identity | H3, H3b |
| 18 | Release gates | K |
| 19 | Risk register | J |
| 20 | Decision register | Appendix 1 |
| 21 | Unverified assumptions | Appendix 4 |
| 22 | Owner approval checkpoints | K gates; Appendix 1 'Needed by' |
| 23 | Changelog | Changes from v1.0 |
