# Claude Visual Handoff — AERUNO Reference Pack

Use this pack as a curated visual reference library for all future AERUNO screen design. Read `README.md`, `03_design_rules/AERUNO_VISUAL_DIRECTION.md` and `03_design_rules/NAVIGATION_SPEC.md` first. Then inspect every image in `01_visual_references/` alongside its corresponding review in `02_image_reviews/`.

## Reference priorities

- Overall visual identity: Image 1 (moodboard), with the explicit warning not to copy it as an app layout.
- Typography and editorial scale: Image 2.
- Depth B: Image 3.
- Depth C / running route interaction: Image 4.
- Today workout hero: Image 5.
- Whole Today screen composition: Image 6.
- Reusable graphic system: Image 7.
- Plan screen composition: Image 8.

## Non-negotiable direction

Do not reduce AERUNO to a conventional fitness dashboard. Use poster-like editorial hierarchy, oversized display typography, purposeful asymmetry, solid forest/ivory hero surfaces, meaningful topographic/route graphics, selective Depth B/Depth C layering and restrained glass. Important information must remain clear and accessible. Avoid repetitive rounded-card stacks, generic calendar widgets, random decoration, excessive blur and heavy shadows.

## Canonical navigation overrides reference images

The only canonical top-level navigation is **Today · Plan · Train · Progress · Me**. Some generated images show inconsistent four- or five-item labels; ignore those labels and follow `NAVIGATION_SPEC.md`.

## Functional/product truth

The images are generated visual studies and contain sample dates, workouts, metrics and progress values. Do not treat these as functional requirements. Research actual repository/legacy functionality when a screen requires behavioural detail. Preserve owner-approved functionality and do not invent product semantics based on image artifacts.

## Typography and timer decision

Use Big Shoulders Display Black, Instrument Serif Italic and Inter. Variant C ×1.14 is the selected selective display visual direction only; Android implementation remains untested. The owner separately locked **Big Shoulders Display for the session-pill timer (Option 2)**. Do not reopen that decision or apply Variant C scaling to the timer.

## How to use the pack

1. Treat images as references for composition and design language, not literal screenshots.
2. For each new screen, select only the relevant references and explain how the visual principles were adapted.
3. Preserve approved choices and label new numerical/component details Proposed or Open until reviewed.
4. Keep a review checkpoint after each representative screen.
5. Do not start implementation or architecture changes solely because a visual reference exists.
