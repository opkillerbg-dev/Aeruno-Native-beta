# AERUNO continuation update — 29 November 2026

**Initial context-refresh baseline:** live GitHub `main` at `701ae952fe4e2255eb75ebc9ef266e80cf7a1747` (23 November 2026).  
**Follow-up revision:** 29 November 2026 — the complete visual reference pack is now included in the repository, and the migration note is corrected to reflect the owner's selected Path A architecture.  
**Purpose:** bring the native repository's project context and G01 Plan design checkpoint up to date before the full product/engineering plan is reviewed with Claude.

## Product direction — important context for the next planning session

AERUNO Native is not a disposable UI experiment or a second unrelated fitness app. It is the new native app being developed as a **complete alternative to the currently working legacy AERUNO app**. The legacy app remains operational in its separate repository while the new native app is designed, implemented and validated. It is the functional source of truth during the transition and must not be modified from this repo.

The owner selected Path A (Kotlin + Jetpack Compose) on 23 November 2026. The native repository is still a prototype, not a feature-complete application. HTML prototypes describe approved visual and interaction behaviour; the corresponding app screens and logic must be implemented natively. The goal is eventually to achieve essential feature parity, validate data import, and only then make separate production/cutover decisions.

## Latest G01 work completed

### Task 1 — canonical day model and progress metrics

Approved. A single `getDayViewModel(i)` model provides the programme-day state; the progress helpers calculate Week Progress and Programme Progress from the established source of truth. Status priority and denominator rules are recorded in the current G01 status document.

### Task 2 — Weekly Rhythm

Approved after five controlled attempts:

1. Programme-week navigation.
2. Fixed seven-column Weekly Rhythm, with trailing inert placeholders only for partial final weeks.
3. Canonical day-state visual mapping using `getDayViewModel(i)` (`status`, `temporal`, `edited`, `hasSwaps`).
4. Day selection decoupled from Day Actions; the Session Card and Progress Card refresh while the sheet remains closed. Main CTA and three-dot control remain explicit entry points. Existing commit flows refresh canonical state and progress.
5. Final regression QA. Attempt 5 made no functional source changes; its HTML is byte-identical to Attempt 4. The internal document title consequently still identifies the source as `2.2d` even though the file name uses `e_final_qa`.

Final artifact: `design/plan-screen/aeruno_g01_v06_1c_2_2_e_final_qa.html`.

### QA evidence and limits

- Source/structure checks, canonical-state mapping, week indexing, placeholder logic and transaction call chains were checked.
- Independent Chromium review exercised the ten QA states, week navigation, selection/explicit Day Actions entry points, standalone Edit Save and Swap Save, nested Swap parent-transaction isolation, Finish/Reopen, Reschedule and 360/390/412 px layouts.
- The browser run reported no application JavaScript exceptions or horizontal overflow. One external Google Fonts request was unavailable; that was a font-network issue, not an app exception.
- Static simulations cover 28-, 29- and 31-day plan lengths. The browser reschedule path exercised 28 → 29 days. Do not claim a full 31-day interactive browser fixture or Android phone test.
- No Android device validation of this HTML or native Compose implementation has been performed by this update.

See `design/plan-screen/G01_V06.1C_TASK_1_2_APPROVED_STATUS_2026-11-29.md` for the detailed attempt-by-attempt record.

## Immediate next task

**Task 3 — Full Plan Calendar — has not started.** Define its experience before writing implementation prompts. It must group by actual calendar months and dates, use a Sunday–Saturday month grid, calculate leading/trailing blank cells from real weekday alignment, and map every real date to the existing canonical programme day. It must not change the Weekly Rhythm's consecutive 7-day programme-week model.

After Task 3, review the complete Plan journey (main Plan, Manage Plan, Weekly Rhythm, Day Actions and Full Plan Calendar) as one system. Only then define the native Compose Plan implementation slice.

## Guidance for Claude's master planning work

Claude should act as product architect and planning lead first, not start coding immediately. The planning session should:

1. Read `START_HERE.md`, `CURRENT_DESIGN_STATE.md`, the Task 1/2 status record, `OWNER_ARCHITECTURE_DECISION_2026-11-23.md`, `IMPLEMENTATION_PATH_A_PLAN_2026-11-23.md`, `ROADMAP.md`, `FEATURE_INVENTORY.md`, `ARCHITECTURE.md`, `DATA_AND_MIGRATION.md`, `DESIGN_SYSTEM.md` and the Visual Reference Pack guide.
2. Inspect the actual native Compose repository and identify what is implemented versus only documented or prototyped.
3. Inspect the frozen legacy feature map and source references; distinguish preserved business rules from old UI structure.
4. Separate approved owner decisions, proposed directions, historical notes, inferred recommendations and unknowns.
5. Produce an end-to-end product/engineering roadmap with dependencies, milestones, acceptance gates, risks, migration strategy, test strategy and explicit non-goals.
6. Identify contradictions or stale docs rather than silently reconciling them. Ask the owner only for genuinely unresolved decisions.
7. Do not start implementation or change architecture, app identity, storage, data migration or legacy code without a separate approval.

The next plan should account for the whole app: Today, Plan, Train/workout, Running/GPS, Steps/activity, Progress/history, Me/profile/settings, onboarding/plan creation, exercise library, timers, notifications, widgets, backup/import/export and Android lifecycle/services. The detailed feature inventory is the source for what actually exists in the legacy app; do not invent parity claims.

## Repository update contents and follow-up revision

The first 29 November update added the current G01 Task 1/2 approval record, final QA HTML, approved HTML reference index, all six incremental Gemini prototypes, and refreshed the project status documents (`START_HERE.md`, `README.md`, `CURRENT_DESIGN_STATE.md`, `ROADMAP.md`, `PROJECT_OVERVIEW.md` and the Plan README).

The follow-up revision adds the complete `AERUNO_Visual_Reference_Pack_v1/` folder (all 22 original pack files: eight images, eight image reviews, three design-rule documents, manifest, README and visual index). It also corrects `AERUNO_HANDOFF/DATA_AND_MIGRATION.md` to record the owner-selected Path A decision without choosing a migration method, refreshes `AERUNO_HANDOFF/VISUAL_REFERENCE_PACK_GUIDE.md`, and updates `START_HERE.md`, `README.md`, `PROJECT_OVERVIEW.md` and this continuation record so they point to the in-repository pack.

No Kotlin/Gradle source, app ID, legacy reference source, production data, build workflow or GitHub workflow was changed.
