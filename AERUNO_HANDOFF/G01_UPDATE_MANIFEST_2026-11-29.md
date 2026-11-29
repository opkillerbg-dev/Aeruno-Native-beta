# AERUNO Native repository update manifest — 29 November 2026 (visual-pack follow-up)

**Target:** `opkillerbg-dev/Aeruno-Native-beta`, branch `main`.  
**Delivery:** cumulative `update.zip` for the current repository `main`. Every ZIP entry is a repository-relative path; there is no enclosing project folder. The package safely includes the approved G01 update already prepared earlier on 29 November, plus the visual-reference and documentation corrections in this follow-up.

## Newly included visual-reference pack

All 22 original files from `AERUNO_Visual_Reference_Pack_v1.zip` are expanded under `AERUNO_Visual_Reference_Pack_v1/` so they can be browsed directly in GitHub and read by Claude:

- `01_visual_references/` — eight original JPEG visual references.
- `02_image_reviews/` — eight corresponding image-review notes.
- `03_design_rules/AERUNO_VISUAL_DIRECTION.md`.
- `03_design_rules/CLAUDE_VISUAL_HANDOFF.md`.
- `03_design_rules/NAVIGATION_SPEC.md`.
- `MANIFEST.json`, `README.md` and `VISUAL_REFERENCE_INDEX.html`.

The files were checked against the uploaded source ZIP; all 22 source files match byte-for-byte. The source ZIP itself is not nested inside the repository folder.

## Documentation corrections and updates in this follow-up

- `AERUNO_HANDOFF/DATA_AND_MIGRATION.md` — corrected to state that Path A (native Kotlin + Jetpack Compose) was selected on 23 November 2026. Legacy storage/schema observations remain; no migration method is selected. M1/Path B is retained only as historical comparison.
- `AERUNO_HANDOFF/VISUAL_REFERENCE_PACK_GUIDE.md` — clarifies the pack's in-repository location, visual authority and use with the current G01 checkpoint.
- `START_HERE.md` — points to the included folder and clarifies the initial baseline versus this follow-up package.
- `README.md` — links directly to the visual pack and its guide.
- `AERUNO_HANDOFF/PROJECT_OVERVIEW.md` — points to the expanded visual pack folder instead of a separately supplied ZIP.
- `AERUNO_HANDOFF/CONTINUATION_UPDATE_2026-11-29.md` — documents both the first G01 context refresh and this follow-up revision.
- `AERUNO_HANDOFF/CURRENT_DESIGN_STATE.md` — records the in-repository visual pack as the primary art-direction source.

## Retained from the earlier 29 November G01 update

- `AERUNO_HANDOFF/CONTINUATION_UPDATE_2026-11-29.md`
- `AERUNO_HANDOFF/CURRENT_DESIGN_STATE.md`
- `AERUNO_HANDOFF/PROJECT_OVERVIEW.md`
- `AERUNO_HANDOFF/ROADMAP.md`
- `AERUNO_HANDOFF/G01_UPDATE_MANIFEST_2026-11-29.md` (this cumulative manifest)
- `START_HERE.md` and `README.md`
- `design/plan-screen/G01_V06.1C_TASK_1_2_APPROVED_STATUS_2026-11-29.md`
- `design/plan-screen/G01_APPROVED_HTML_REFERENCE_INDEX_2026-11-29.md`
- `design/plan-screen/README.md`
- `design/plan-screen/aeruno_g01_v06_1c_2_2_e_final_qa.html`
- All six incremental approved prototypes under `design/plan-screen/g01-approved-prototypes/`.

These HTML files are design/interaction references only. They are not native Compose screens or evidence of feature parity. Attempt 5's final QA HTML is byte-identical to Attempt 4 because no source changes were required.

## Intentionally untouched

- Kotlin/Compose app source, Gradle files, dependencies and Android manifest.
- `.github/workflows/` (the Apply update workflow skips workflow files).
- The frozen legacy reference source, its app identity, storage schema, signing, backup format and services.
- Production app identity, release signing, data migration/import decisions and release configuration.

## Application instructions

Upload `update.zip` to the root of the repository. The existing Apply update workflow extracts entries at their repository-relative paths, commits them and attempts to start a debug APK build. This ZIP contains no `.github/` workflow files, secrets, keys, personal data or personal backups. It does not change native application source or claim feature parity.
