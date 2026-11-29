# AERUNO — Consolidated Visual Direction

## 1. Core identity

AERUNO should feel like an **editorial fitness journal**: athletic, architectural, premium, calm, expressive and unconventional. The interface should look art-directed, not assembled from a generic dashboard kit. Large typography, strong solid surfaces, graphic storytelling and deliberate layering give the app its personality.

The target is not maximal decoration or a campaign poster pasted into an app. It is a usable mobile interface whose hierarchy and compositions have the confidence of editorial design.

## 2. Palette

- Ivory `#F3EFE4` — primary screen background.
- Deep Forest `#1F3B30` — major headings, primary buttons, dark hero surfaces.
- Terracotta `#C97855` — restrained accent for action markers, route points, lines and selected decorative emphasis.
- Surface `#FFFEFA` — solid information cards.
- Surface Alt `#E7E2D6` — quiet neutral fills and ghost numerals.
- Sage `#DCE5D7` — soft fills and secondary graphic elements.
- Text `#202A23` — primary text.
- Muted `#646E65` — secondary text where contrast is suitable.

Keep the palette stable. Terracotta must not be used as ordinary small text on light surfaces. The Foundation's pair-by-pair contrast rules remain authoritative. Generated reference images are not evidence that a colour pairing passes accessibility contrast.

## 3. Typography

- **Big Shoulders Display Black** — expressive, oversized, condensed uppercase display type for short hero/category words and selected large figures. Variant C (×1.14 vertical scale) is the chosen visual direction for selective display use only; Android implementation and scaling behaviour remain untested.
- **Instrument Serif Italic** — restrained editorial accent, usually a short phrase and at most one standout accent per screen.
- **Inter** — functional UI: body, labels, buttons, metrics, forms and controls.

Typography is compositional. Large words can dominate a screen, crop intentionally or interact with graphic layers. Do not apply the expressive treatment to ordinary controls or dense body text.

**Timer decision:** the owner locked Option 2 — Big Shoulders Display for the session-pill timer. Do not silently substitute Inter or reopen the choice. This timer choice is distinct from Variant C scaling: do not apply the ×1.14 display scaling to the timer unless separately approved.

## 4. Signature depth techniques

### Depth B — numeral behind a card

Use an oversized decorative numeral behind a solid card. Let the card occlude part of the numeral. The real value must also appear as accessible readable content; the decorative numeral is not the data source. Use selectively for progress, milestones or summaries, not every card.

### Depth C — route over title

Use a route graphic that crosses in front of oversized running typography. A forest/sage casing beneath a terracotta route can create a clean gap through letterforms. Keep the word recognizable and metrics separate/readable. The route is decorative and must not carry essential information by itself.

### General depth principles

Use overlap, clipping, scale, foreground/background ordering and occlusion. Avoid fake 3D extrusion, heavy shadows and arbitrary floating shapes. One major depth composition per screen is usually enough.

## 5. Graphic language

- **Topographic contours:** fine, low-contrast terrain lines. Crop them, fade them toward edges or let them occupy a controlled part of a hero.
- **Running routes:** organic thin paths with restrained terracotta waypoints and occasional location pins. They may interact with typography.
- **Ghost numerals:** oversized, muted numbers used as a structural layer behind cards or hero content. Keep the actual data in text.
- **Progress graphics:** week segments, restrained bars, circular progress and milestone markers. Keep them legible and purposeful.
- **Terracotta markers:** small dots, action circles, route points and selected markers. Avoid using the accent as low-contrast text.
- **Editorial labels:** tracked uppercase Inter for week/day/activity context and section metadata.

Do not use every graphic motif at once. Motifs should reinforce the screen's meaning and hierarchy.

## 6. Surface and component language

- Solid forest and ivory surfaces carry the important information.
- Warm-white cards are quiet, readable foreground surfaces; not every section needs its own card.
- Forest hero cards can hold oversized type, metadata, contours, metrics and a large cream CTA as one composition.
- Primary CTAs should be large and comfortable, with a cream surface and terracotta action element where appropriate.
- Secondary information should remain visually subordinate.
- Glass is selective: floating navigation, session controls, sheets and chosen overlays. Do not make every card translucent.
- Avoid repetitive white rounded-card stacks, generic calendar widgets and stock dashboard layouts.

## 7. Screen composition principles

A screen should be composed as a whole, not assembled from equal-weight tiles. Use clear focal moments, expressive section titles, varied surface scales, asymmetry where useful, and intentional negative space. A dominant workout hero can coexist with weekly progress, live-session controls and navigation without every element competing equally.

## 8. Canonical navigation

Use exactly five destinations: **Today · Plan · Train · Progress · Me**. See `NAVIGATION_SPEC.md`. The generated references contain inconsistent navigation labels and item counts; those are illustrative errors, not design decisions.

## 9. What not to copy literally

- Do not copy the moodboard's giant wordmark or mountain photography into app screens by default.
- Do not treat generated sample dates, numbers, percentages, workouts, week states or metrics as real requirements.
- Do not copy the generated four-item navigation or labels such as Home, Workout, Move, Run or Profile.
- Do not treat image-generated typography as proof of exact bundled-font rendering.
- Do not translate every graphic specimen into a live UI element.

## 10. Decision status

**Selected/locked from owner decisions:** palette and three font families; Variant C as selective display visual direction; Depth B and Depth C as preferred techniques; session-pill timer Option 2 (Big Shoulders Display); five-tab navigation Today · Plan · Train · Progress · Me.

**Visual references, not independent approvals:** exact crop amounts, exact card proportions, exact numeral size/opacity, exact route geometry, exact spacing, exact metric values and exact visual layouts in AI-generated images. Keep existing Foundation Approved / Proposed / Open tags for implementation details.
