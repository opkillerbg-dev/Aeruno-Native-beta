# AERUNO Visual Reference Pack v1 — handoff guide

**Status: COMPLETE AND INCLUDED IN THIS REPOSITORY.** The eight-image pack and its supporting design documents are stored in the root folder `AERUNO_Visual_Reference_Pack_v1/`. This guide explains how to use those references alongside the current product and engineering records.

## What the pack contains

Eight original visual references:

1. Visual Language Moodboard
2. Typography Exploration
3. Progress Card / Depth B
4. Tempo Run Hero / route
5. Today Strength Hero
6. Today Dashboard / Full Composition
7. Graphic Language Exploration
8. Plan Screen Reference

The folder also contains individual image reviews, a consolidated visual direction, typography/graphic/depth rules, the canonical navigation specification, coding-AI visual handoff instructions, and a reference index/manifest. Start with `AERUNO_Visual_Reference_Pack_v1/README.md` and `AERUNO_Visual_Reference_Pack_v1/03_design_rules/CLAUDE_VISUAL_HANDOFF.md`.

## Authority and boundaries

- Use this pack as the primary **creative and art-direction benchmark** for the redesign. It captures the level of expression and visual character the owner wants to preserve.
- Use the repository's current handoff documents, owner decisions and source evidence for the actual product state, Plan functionality, preservation rules and technical facts.
- The pack is not a replacement for the legacy app's functional requirements. It is not proof that a visual treatment is implemented or performs well on Android.
- The images are generated visual studies, not production screenshots, final interaction specifications or sources of product metrics. Do not copy sample dates, exercises, progress values or inconsistent navigation labels as requirements.
- Do not reproduce one reference screen literally. Extract the visual language and apply it thoughtfully to the specific information and actions of each screen.
- The pack is complete. Do not generate another moodboard, rebuild the pack or reopen completed image reviews unless the owner explicitly requests a new reference direction.

## Visual language to carry forward

The references establish an expressive AERUNO language rather than a generic fitness dashboard:

- Oversized editorial typography used selectively and with a clear hierarchy.
- Intentional clipping, asymmetry, overlap and occlusion rather than evenly stacked generic cards.
- Quiet ghost numerals with the real metric still stated in readable text.
- Route graphics that interact with or cross in front of large running typography.
- Topographic/contour graphics used with purpose, not as filler.
- Strong solid forest-green surfaces and warm ivory space, with selective liquid glass for functional layers.
- Composition-led layouts with a few strong visual moments, not a dense grid of small cards.
- Refined, restrained details; preserve legibility, touch targets and clear actions.

## Locked decisions that remain authoritative

- Aesthetic: **Old Money × Liquid Glass**.
- Palette: Ivory `#F3EFE4`; Deep Forest `#1F3B30`; Terracotta `#C97855`; Surface `#FFFEFA`; Surface Alt `#E7E2D6`; Sage `#DCE5D7`; Text `#202A23`; Muted `#646E65`.
- Font families: Big Shoulders Display Black, Instrument Serif Italic and Inter.
- Variant C: Big Shoulders Display Black at ×1.14 vertical scale, selectively for hero titles, major workout/category words and at most one hero statistic per screen. Do not apply it to ordinary UI, buttons, navigation, chips, body text, exercise names, forms, settings, timers or secondary statistics. Implementation feasibility remains subject to native Android validation.
- Session-pill timer: Big Shoulders Display (Option 2), locked; outside Variant C scaling.
- Depth B: oversized number partially tucked behind a foreground card.
- Depth C: route graphic crossing in front of large typography.
- Canonical navigation: **Today · Plan · Train · Progress · Me**. Some images may show older or inconsistent navigation labels; those labels are not authoritative. Use the canonical navigation above.

## Current Plan status — 2026-11-29

G01 Plan Task 1 (canonical day model and progress metrics) and Task 2 (programme-week navigation, Weekly Rhythm, canonical day-state visuals, selection decoupling and progress synchronization) are approved at the HTML prototype/design-reference level. The latest approved file is `design/plan-screen/aeruno_g01_v06_1c_2_2_e_final_qa.html`; the incremental sequence is indexed in `design/plan-screen/G01_APPROVED_HTML_REFERENCE_INDEX_2026-11-29.md`.

Task 3 — Full Plan Calendar — has **not started**. It must use actual calendar months and dates, Sunday–Saturday columns and correct date-derived leading/trailing blanks. Do not confuse calendar months with programme weeks: programme weeks are seven consecutive programme-day indexes and are not aligned to Monday–Sunday.

The 22 November concept exploration and earlier G01 V03/V04 notes remain historical context. They do not override the current 29 November G01 checkpoint, the latest approved HTML reference or the current owner decisions. Approved HTML remains a design/interaction specification, not a native Compose implementation.

## New-chat / Claude handoff checklist

The visual reference pack is already included in the repository; it does not need to be uploaded as a separate ZIP when the current repository archive contains the `AERUNO_Visual_Reference_Pack_v1/` folder.

For a complete planning/audit handoff, provide the current repository snapshot from GitHub `main` (including this folder). Ask Claude to read `START_HERE.md`, `AGENTS.md`, this guide, the visual pack's `README.md` and `CLAUDE_VISUAL_HANDOFF.md`, the owner architecture decision, current design-state record, G01 approval record, roadmap, feature inventory, architecture and data/migration notes. Claude should first report what is complete, locked, open and unverified, then audit the actual Kotlin/Compose source and propose a phased native replacement plan. Do not treat the HTML references as implemented app features or begin broad implementation before the owner reviews the plan.
