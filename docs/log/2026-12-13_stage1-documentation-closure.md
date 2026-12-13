# Stage 1 — documentation consolidation and reconciliation

**Date:** 13 December 2026  
**Repository source inspected:** `5bc619056b6789d5b54dca19c010c14354017428` on `main`.  
**Scope:** documentation only. No app source, Gradle, manifest, workflows, production secrets or Legacy reference files were changed.

## What changed

- Consolidated detailed sections 1–16, the 13 December owner decisions, authoritative amendments, sections 17–23, remaining approvals and appendices into one canonical review draft.
- Made the canonical draft the sole current reading copy; retained original section files and FINAL_INTEGRATION source files for audit history.
- Corrected root README and START_HERE status and linked them to the consolidated draft.
- Reconciled AGENTS.md, the high-level roadmap, Path A companion, design-system note and version evidence note with current owner decisions.
- Updated the evidence addendum to the latest pre-Stage-1 snapshot and known Apply update #30 / Debug APK #36 runs.

## Owner decisions preserved

- A-01 remains OPEN; no approval by silence.
- Path A; private single-user product scope; no Legacy sync or dual-write.
- Option A signing path selected, subject to Environment tests.
- Old Money Light first with an extensible theme foundation; basic appearance/FX controls retained; full Glass Studio editor dropped.
- Room for portable data/settings; DataStore for device-local state.
- Layer A and Layer B backup; Android quota still requires evidence; GPS privacy by channel.
- Same-day / 120-minute Authority Transfer limit; separate-store R-A rehearsal.
- Feature ledger remains 34 rows: 23 R1 / 7 LATER / 4 DROP.

## Static reconciliation performed

- Checked that §17 has 34 numbered rows and disposition counts 23 R1 / 7 LATER / 4 DROP.
- Checked the canonical structure includes the owner decision record, §1–§16 baseline/amendments, current §§17–23, remaining approvals and appendices.
- Updated stale status and decision language in entry points and execution companions.
- Did not mark graph/reference/count validation as passed.

## Still open

- Independent review of the consolidated draft.
- Final dependency-graph, requirement/test/task reference and generated count checks. P0.8's deterministic count script remains a later engineering task; static checks must be rerun before A-01/M0.
- Owner review and explicit A-01 approval.
- Device/environment evidence in §21; exact production ID and other later choices remain open.
- Stage 2 (M0 engineering baseline) must not begin until A-01 is recorded and M0 entry conditions are met.

## Evidence boundary

Apply update #30 and Debug APK #36 ran on source snapshot `5bc619056b6789d5b54dca19c010c14354017428`. They predate this documentation-only commit. They prove only that the update workflow completed and the then-current debug prototype built/passed configured APK checks. They do not test this documentation, a phone, production signing, GPS, steps, migration or backup restore.
