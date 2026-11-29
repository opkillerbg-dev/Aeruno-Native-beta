# G01 Approved HTML Design/Interaction References — 2026-11-29

These files are **HTML prototype references**, not native Android screens. AERUNO Native must deliberately recreate approved UI and behaviour in Kotlin/Jetpack Compose; do not embed these prototypes as a WebView shortcut or automatically convert their JavaScript.

## Approved reference sequence

Stored under `design/plan-screen/g01-approved-prototypes/`:

1. `aeruno_g01_v06_1c_2_1_state_metrics.html` — Task 1 canonical day model and progress metrics baseline.
2. `aeruno_g01_v06_1c_2_2_a_week_navigation (2).html` — Task 2 Attempt 1 week navigation, source-level reviewed.
3. `aeruno_g01_v06_1c_2_2_b_rhythm_grid.html` — Attempt 2 fixed seven-column Rhythm and trailing inert placeholders.
4. `aeruno_g01_v06_1c_2_2_c_day_state_mapping.html` — Attempt 3 canonical state visuals, temporal mapping and edited/swapped indicators.
5. `aeruno_g01_v06_1c_2_2_d_selection_sync.html` — Attempt 4 selection decoupling and synchronization.
6. `aeruno_g01_v06_1c_2_2_e_final_qa.html` — Attempt 5 final QA filename; byte-for-byte identical to Attempt 4 because no defects/fixes were found.

## Evidence and limitation

Task 2 was independently browser-tested during review after Gemini reported its browser runtime unavailable. The final QA file is unchanged from Attempt 4. The reference sequence records the incremental design decisions and is retained for traceability; the final file is the current consolidated approved baseline.

## Key model distinction

Programme weeks are consecutive groups of seven programme-day indexes (Week 1 = 0–6), not calendar-aligned Monday–Sunday weeks. Task 3 Full Plan Calendar must be a separate actual-month calendar view, sharing the same canonical programme data and day model.
