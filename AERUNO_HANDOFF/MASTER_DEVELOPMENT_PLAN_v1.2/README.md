# AERUNO Native — Master Development Plan v1.2 (working draft)

**Repository baseline inspected:** `opkillerbg-dev/Aeruno-Native-beta`, branch `main`, commit `f96535a1d9c10e1f6a95aa979db76d7d0804e8bf` (live comparison on 10 Dec 2026: identical; zero commits ahead/behind).

## Current document state

- `01_SECTIONS_1-4_INTEGRATED.md` — integrated 7 Dec 2026.
- `02_SECTIONS_5-9_INTEGRATED.md` — integrated 7 Dec 2026, including the corrections and Part 2 amendments.
- `03_SECTIONS_10-16_CLEAN.md` — audit-corrected Part 2 with the obsolete resume/completion/audit appendices removed and its cross-references cleaned on 10 Dec 2026.
- `MASTER_DEVELOPMENT_PLAN_v1.2_DRAFT_SECTIONS_1-16.md` — combined reading copy of the three section files above.
- `SUPPORT/` — audit disposition, change log, open owner decisions, unverified items, Legacy census notes, and historical references.

**Not complete:** Part 3 (sections 17–23), final cross-part assembly, full-plan independent review and owner approval. This folder is not a frozen implementation baseline.

## Important boundaries

- Path A (Kotlin + Jetpack Compose) and owner decisions D23–D26 remain unchanged.
- The 34-row feature ledger remains intact; do not silently remove or redefine a row.
- `[O]` is an owner decision; `[I]` is an engineering proposal; `[OPEN]` requires the owner's decision; `[U]` is unverified; `[S]` means a test was actually run and its command/evidence is recorded.
- A defined test is not a passed test. No Android build, CI workflow, real-device test, Health Connect test, GPS test, migration test or backup-provider test was run by this documentation update.
- The repository remains the native prototype. This package adds planning documents only; it does not implement the listed features or change app code.
- `AERUNO_HANDOFF/legacy-reference/` remains read-only. No Legacy files are included in the update.

## What to read next

Start with the combined reading copy, then consult the relevant part file. Use `SUPPORT/OPEN_OWNER_DECISIONS_UPDATED_2026-12-07.md` (canonical) for owner decisions and `SUPPORT/UNVERIFIED_ITEMS_AFTER_PART2_AUDIT.md` for tests and evidence gaps. Section 17–23 work should begin only from this integrated draft, not from the 5 Dec Part 2 original.
