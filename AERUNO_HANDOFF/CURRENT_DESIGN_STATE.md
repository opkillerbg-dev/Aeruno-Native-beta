# AERUNO — current design state

**Updated:** 29 November 2026  
**Current architecture:** Path A — Kotlin + Jetpack Compose (owner-selected 23 November 2026).  
**Current design phase:** G01 Plan experience — Weekly Rhythm checkpoint complete; Full Plan Calendar next.

## Product and architecture context

AERUNO Native is being built as a complete native alternative to the currently working legacy AERUNO Android app. The legacy app remains separate, usable and untouched while the native alternative is developed. The legacy source copy in `AERUNO_HANDOFF/legacy-reference/` is read-only and is the functional/data/native-integration reference.

The current native repository contains a Kotlin/Compose prototype and visual-quality experiments. It is not yet a complete fitness app and does not yet provide feature parity. HTML/CSS/JavaScript prototypes are visual and interaction specifications only; approved designs must be recreated in Compose with Kotlin state/domain logic, persistence, Android integrations, tests and owner device verification.

Production application ID, signing, distribution, detailed database schema, data-import UX and cutover remain open decisions. The temporary prototype ID `com.aeruno.nativeprototype` must not be treated as the release identity.

## G01 Plan — latest authoritative checkpoint

| Area | Status | Notes |
|---|---|---|
| Visual direction | Locked | Old Money × Liquid Glass; use the Visual Reference Pack as art-direction authority |
| Manage Plan | Existing reference | V05.2.1 remains the documented candidate/baseline in the older design record; do not silently reclassify historical proposals as owner-approved |
| Task 1 — canonical day model and progress metrics | **Complete / approved** | One canonical `getDayViewModel(i)` status model and four pure progress helpers; see the Task 1/2 status record |
| Task 2 — Weekly Rhythm | **Complete / approved** | Week navigation, exact seven-column grid, trailing partial-week placeholders, canonical state visuals, edit/swap markers, independent selection, explicit Day Actions entry points and progress synchronization |
| Task 3 — Full Plan Calendar | **Next / not started** | Actual calendar months, dates and Sunday–Saturday columns; must remain distinct from programme weeks |
| End-to-end Plan review | Pending | Required after the calendar is designed and integrated with Weekly Rhythm, Session Card and Day Actions |
| Native Compose G01 implementation | Not started | The approved HTML is not a native screen; implementation needs its own vertical-slice plan and gates |

Latest approved prototype: `design/plan-screen/aeruno_g01_v06_1c_2_2_e_final_qa.html`. Detailed attempt history and QA boundaries: `design/plan-screen/G01_V06.1C_TASK_1_2_APPROVED_STATUS_2026-11-29.md`.

### Programme weeks versus calendar months

These are two different groupings of the same canonical programme dates:

- **Programme Week / Weekly Rhythm:** exactly seven consecutive programme days. Week 1 = indexes 0–6; Week 2 = 7–13; and so on. No Monday/Sunday alignment placeholders. The weekday abbreviation displayed on each day comes from its actual date.
- **Full Plan Calendar:** real calendar months with month headings, Sunday–Saturday columns and correct leading/trailing blank cells for the month's actual weekday alignment. Do not derive calendar-month grouping from programme-week indexes.

Do not create separate sources of truth, duplicate progress calculations, or fabricated dates for blanks. Both views must use the canonical programme-day model and the existing progress helpers.

## Approved Task 2 scope

1. Canonical day model and progress metrics remain the authority for status and completion calculations.
2. Week navigation uses consecutive 7-day programme ranges, previous/next controls, boundary disabled states and selectable week pills.
3. Weekly Rhythm always has seven equal grid tracks. Partial final weeks append inert, `aria-hidden` placeholders after real programme days only.
4. Day visuals distinguish complete, in-progress, closed, rest and ready states. Temporal styling must not override authoritative status. Edited and swapped markers use canonical flags.
5. Selecting a Rhythm day updates selection, the Session Card and Progress Card without opening Day Actions. The main CTA and three-dot control remain explicit Day Actions entry points.
6. Commit flows refresh canonical state and metrics. Nested Swap stays part of its parent Edit transaction until the parent is saved.

Do not rework these accepted Task 2 behaviours while building Task 3 unless a reproducible defect is found and separately scoped.

## Locked visual direction

- Aesthetic: **Old Money × Liquid Glass**. Solid surfaces carry important information; glass is selective and functional.
- Palette: Ivory `#F3EFE4`; Deep Forest `#1F3B30`; Terracotta `#C97855`; Surface `#FFFEFA`; Surface Alt `#E7E2D6`; Sage `#DCE5D7`; Text `#202A23`; Muted `#646E65`.
- Fonts: Big Shoulders Display Black, Instrument Serif Italic and Inter. Bundled fonts are the native source; no network font dependency in the app.
- Navigation: Today · Plan · Train · Progress · Me.
- Variant C: Big Shoulders Display Black at ×1.14 vertical scale, used selectively for hero titles/major workout words, not ordinary UI or timers.
- Session-pill timer: Big Shoulders Display Option 2, locked and outside Variant C scaling.
- Preserve purposeful Depth B (number partially behind a foreground surface) and Depth C (route crossing type) where relevant. Do not use every motif at once.
- Keep information readable. Avoid generic glassmorphism, excessive decoration, bright blue/neon and unnecessary card repetition.

## Visual Reference Pack

`AERUNO_Visual_Reference_Pack_v1/` in the repository is the primary creative/art-direction source. It contains all eight original images, individual reviews, visual direction and design rules. Its guide is `VISUAL_REFERENCE_PACK_GUIDE.md`. Do not regenerate it or replace individual image references with a contact sheet when detailed visual review is needed.

## Functional authority and preservation

- Legacy V1 in `AERUNO_HANDOFF/legacy-reference/` is frozen and read-only.
- Use `FEATURE_INVENTORY.md`, `ARCHITECTURE.md` and the actual legacy source to verify feature behaviour before specifying it.
- Do not modify the live legacy repository, app ID `com.arya.fit3`, signing, storage key `aryaApp2`, data schema, backup format or services without explicit owner approval.
- Do not assume private app storage can be shared with the native app. Migration needs a deliberate, validated import/export path.

## Native proof and implementation gates

- N04 progressive top-blur work exists in the native prototype; the owner build/device approval gate remains pending unless a later evidence log confirms it.
- N05 benchmark and owner device measurement remain pending unless later evidence confirms completion.
- Native Compose G01 Plan implementation has not started.
- A green CI build proves compilation only. It does not prove device rendering, smoothness, feature parity, GPS/steps lifecycle, data migration or production readiness.

## Evidence discipline

Use `[V]` verified in repository source, `[S]` executed in a sandbox/browser, `[D]` documented but not rechecked, `[O]` owner decision, `[I]` inference and `[U]` unknown/untested. Browser QA is not Android device QA. Keep Approved / Proposed / Open / Untested distinct.

## G01 Task 1 and Task 2 status update — 2026-11-29

Task 1 canonical day model/progress metrics and Task 2 Weekly Rhythm (programme-week navigation, fixed seven-column rhythm, trailing placeholders, canonical status mapping, edited/swapped indicators, selection decoupling, and progress synchronization) have been approved. The consolidated final QA prototype is `design/plan-screen/aeruno_g01_v06_1c_2_2_e_final_qa.html`; the incremental approved prototype sequence is archived at `design/plan-screen/g01-approved-prototypes/` for traceability. See `G01_APPROVED_HTML_REFERENCE_INDEX_2026-11-29.md`.

Next design work is Full Plan Calendar (actual calendar months), followed by end-to-end Plan integration review. Programme weeks and actual calendar months are distinct views over the same programme data.
