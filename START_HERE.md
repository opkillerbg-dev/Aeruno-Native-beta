# START HERE — AERUNO Native project

**Status updated: 29 November 2026**  
**Current repository:** `opkillerbg-dev/Aeruno-Native-beta`, branch `main`  
**Initial repository snapshot used for the 29 November G01 context refresh:** `701ae952fe4e2255eb75ebc9ef266e80cf7a1747` (23 November 2026).  
**This follow-up package:** adds the complete visual reference pack and corrects the remaining outdated migration/documentation references; it is intended for the current `main` branch.

You are continuing the existing AERUNO project. Do not restart completed research, redesign approved work, or assume that a visual prototype is already a native feature. Read this file and the current handoff documents before proposing or changing anything.

## Product direction and architecture

AERUNO is a personal Android fitness app. The owner currently has a **working legacy AERUNO application** built with Capacitor/WebView. The project is developing **AERUNO Native as a complete native alternative** intended eventually to provide the same essential capabilities with a new, deliberately redesigned experience.

**Path A is selected: Kotlin + Jetpack Compose.** The native app is a separate development effort while the existing legacy app remains usable and untouched. Do not change the legacy repository, its application ID, signing, `aryaApp2` storage key/schema, backup format or native services from this repository. Do not claim that native feature parity or cutover has happened. Final production identity, release signing, exact migration/import workflow and cutover remain separate owner decisions.

The current `Aeruno-Native-beta` app is still a **prototype**, not the finished alternative. Its Kotlin/Compose foundation, bundled fonts, theme and glass experiments are useful starting assets. Do not treat the prototype as a complete app or begin broad feature implementation without the gates in the Path A plan.

HTML/CSS/JavaScript files are visual and interaction specifications. They are not automatically converted into Kotlin and must not be embedded as production WebView screens. Recreate each approved screen in Compose and implement its state, domain rules, persistence, Android integrations and tests deliberately.

## Current status — read this first

1. **Architecture:** Path A selected by the owner on 23 November 2026. See `AERUNO_HANDOFF/OWNER_ARCHITECTURE_DECISION_2026-11-23.md` and `AERUNO_HANDOFF/ARCHITECTURE_DECISIONS.md`.
2. **Current G01 Plan checkpoint:** Task 1 (canonical day model and progress metrics) and Task 2 (Weekly Rhythm and its interactions) are complete and approved at the design-prototype level. Full details and evidence are in `AERUNO_HANDOFF/CURRENT_DESIGN_STATE.md` and `design/plan-screen/G01_V06.1C_TASK_1_2_APPROVED_STATUS_2026-11-29.md`.
3. **Latest Plan prototype:** `design/plan-screen/aeruno_g01_v06_1c_2_2_e_final_qa.html`. This is the latest approved HTML/interaction reference for the G01 Main Plan + Weekly Rhythm checkpoint. Its internal document title still carries the functional source version `2.2d` because Attempt 5 introduced no source changes; the file name identifies the final QA package.
4. **Next design task:** Task 3 — Full Plan Calendar. This has **not started**. It must use actual calendar months and dates, not programme-week indexing.
5. **Native implementation:** The G01 design checkpoint is not yet implemented in Compose. Native proof tasks N04/N05 and the broader Path A foundation/feature slices have separate gates; see `AERUNO_HANDOFF/IMPLEMENTATION_PATH_A_PLAN_2026-11-23.md`.
6. **Visual authority:** The complete eight-image pack and its design rules are now included in the repository at `AERUNO_Visual_Reference_Pack_v1/`. It remains the primary art-direction benchmark. See `AERUNO_HANDOFF/VISUAL_REFERENCE_PACK_GUIDE.md` for how to interpret and use it.
7. **Functional authority:** The frozen legacy V1 source under `AERUNO_HANDOFF/legacy-reference/` is a read-only reference for existing behaviour, data formats and Android integrations.

## Read these first

1. `AERUNO_HANDOFF/CURRENT_DESIGN_STATE.md` — current G01 status, locked distinctions and immediate next task.
2. `design/plan-screen/G01_V06.1C_TASK_1_2_APPROVED_STATUS_2026-11-29.md` — completed Task 1/2 work, attempt history, QA evidence and limitations.
3. `AERUNO_HANDOFF/CONTINUATION_UPDATE_2026-11-29.md` — why this repository update exists and what must happen next.
4. `AERUNO_HANDOFF/OWNER_ARCHITECTURE_DECISION_2026-11-23.md` — the owner's native architecture decision and boundaries.
5. `AERUNO_HANDOFF/IMPLEMENTATION_PATH_A_PLAN_2026-11-23.md` — design-to-Compose workflow, domain/data foundations and native implementation gates. For the *current G01 sequence*, the newer Current Design State document takes precedence over older sequence wording in this plan.
6. `AERUNO_HANDOFF/ROADMAP.md` — current phased product and implementation roadmap.
7. `AERUNO_HANDOFF/DESIGN_SYSTEM.md` and `AERUNO_HANDOFF/VISUAL_REFERENCE_PACK_GUIDE.md` — design tokens, type, materials and visual authority.
8. `AERUNO_HANDOFF/FEATURE_INVENTORY.md` and `AERUNO_HANDOFF/ARCHITECTURE.md` — legacy capability/source map and native integration facts.
9. `AERUNO_HANDOFF/DATA_AND_MIGRATION.md` — legacy data/schema facts. Its data research remains useful; any pre-23-November statement that architecture is undecided is superseded by the owner's Path A decision. Migration details remain open.
10. `AGENTS.md` — mandatory repository, source-inspection, evidence and update-workflow rules.

Older dated design notes (including G01 V03/V04 planning, the 22-November Product and Development Plan, and the earlier Plan README status) are retained as history. They are not the current task queue. Do not follow their old “V04”, “Day Actions next” or “architecture undecided” status where it conflicts with this 29-November checkpoint.

## G01 calendar distinction — do not conflate these

- **Programme Week / Weekly Rhythm:** seven consecutive programme days. Week 1 is programme indexes 0–6, Week 2 is 7–13, and so on. It is not aligned to Monday–Sunday. Actual weekday abbreviations are derived from each date.
- **Full Plan Calendar:** actual calendar-month grids with real month boundaries, a Sunday–Saturday header, and correct leading/trailing blanks. This is Task 3 and is not yet implemented in the prototype.

Both views must read the same canonical programme-day model. They are different visual groupings of the same dates, not separate plans or progress systems.

## Working roles and evidence

- Owner: final product, design, architecture and release decisions; verifies real-device behaviour.
- ChatGPT: product direction, visual critique, planning and independent review.
- Claude: product architecture, master planning, source audit, technical critique and (when separately approved) implementation planning.
- Gemini / coding tools: bounded implementation tasks, tests and concise reports against an approved plan.

Use evidence tags consistently: **[V]** read in repository source; **[S]** executed in a sandbox/browser; **[D]** documented but not rechecked now; **[O]** owner decision; **[I]** inference/recommendation; **[U]** unknown or untested. A browser test is not an Android phone test. A successful CI build is not proof of smoothness or feature completeness.

## Non-negotiable boundaries

- Path A is selected; do not silently switch to Path B.
- Keep the legacy reference folder read-only and the separate live legacy repository untouched unless the owner gives an explicit, separate instruction.
- Keep the temporary native app ID `com.aeruno.nativeprototype`; do not promote it to a production ID without a decision.
- No secrets, keystores, passwords, tokens, personal data or personal backups in this public repository.
- Work in small, reviewable tasks. Inspect actual source before changing anything. Preserve working behaviour and established project rules.
- Do not claim that an HTML design is a migrated/native feature.
- The repository `Apply update` workflow expects one `update.zip` at the root. ZIP entries must be exact repository-relative paths with **no enclosing project folder**. `.github/` paths are skipped by the workflow and must be added manually.

## Latest G01 design checkpoint (2026-11-29)

Task 1 and Task 2 Weekly Rhythm are approved in the HTML prototype/design-reference workflow. The final prototype and incremental approved references are included under `design/plan-screen/`, especially `g01-approved-prototypes/` and `G01_APPROVED_HTML_REFERENCE_INDEX_2026-11-29.md`. The next design phase is Full Plan Calendar. These HTML references are not native Compose implementation.
