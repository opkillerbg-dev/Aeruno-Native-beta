# AERUNO Native — Master Development Plan v1.2

**Status:** reconciled working draft, sections 1–23. **Not owner-approved or frozen.**  
**Decision baseline:** 13 December 2026.  
**Repository baseline inspected for reconciliation:** `741fd67c194ccf8d08e1c3ef349fb987b52c9cfd`.

## Read first

1. `OWNER_APPROVED_INTEGRATION_2026-12-13.md` — dated owner decisions.
2. `FINAL_INTEGRATION/README.md` — how the reconciled plan is assembled and which documents control.
3. `FINAL_INTEGRATION/01_SECTIONS_1-16_AMENDMENTS.md` — section-by-section amendments to the detailed first 16 sections.
4. `FINAL_INTEGRATION/17_FEATURE_LEDGER.md` — final owner-approved ledger (23 R1 / 7 LATER / 4 DROP).
5. `FINAL_INTEGRATION/18_RISK_AMENDMENTS.md` — updated risk treatment.
6. `FINAL_INTEGRATION/19_OWNER_DECISION_REGISTER.md` — current owner-decision register.
7. `FINAL_INTEGRATION/20_MILESTONES_AND_GATES.md` — corrected milestone and gate order.
8. `FINAL_INTEGRATION/21_EVIDENCE_STATUS.md` — current repository/build evidence and remaining tests.
9. `FINAL_INTEGRATION/22-23_TRACEABILITY_AND_GOVERNANCE.md` — current GC/PL status and change control.
10. `FINAL_INTEGRATION/REMAINING_OWNER_APPROVALS.md` — open owner/evidence items.

## Detailed source sections

The original detailed files remain in this folder:

- `01_SECTIONS_1-4_INTEGRATED.md`
- `02_SECTIONS_5-9_INTEGRATED.md`
- `03_SECTIONS_10-16_CLEAN.md`
- `04_SECTIONS_17-18.md`
- `05_SECTION_19_OWNER_DECISIONS.md`
- `06_SECTION_20_MILESTONES.md`
- `07_SECTION_21_EVIDENCE_UNVERIFIED.md`
- `08_SECTIONS_22-23.md`
- `09_APPENDICES.md`

They provide the detailed underlying requirements/contracts. Read them with `FINAL_INTEGRATION/`; where an older section, old `PART3_APPROVALS_REQUIRED.md`, or historical note conflicts with a later dated owner decision, the 13 December integration layer controls. The 12 December `05_SECTION_19_OWNER_DECISIONS.md` and `SUPPORT/PART3_APPROVALS_REQUIRED.md` are pre-answer historical versions, not current approval status.

## Key current decisions

- Path A: Kotlin + Jetpack Compose.
- Private, single-user app; public/commercial release and multi-user scope excluded.
- Signing Option A selected: offline key, two encrypted copies, approval-required GitHub Environment; tests pending. Option B is contingency only.
- Old Money Light first; theme foundation supports later light and dark themes. Basic appearance/FX controls remain; full Glass Studio editor dropped.
- Backup Layers A and B retained; generous AERUNO-managed capacity; Android Auto Backup quota remains platform-controlled and test-dependent.
- Approved Authority Transfer cutoff: same local calendar day, within 120 minutes; R-A rehearsal uses a separate database.
- Feature ledger: 23 R1, 7 LATER, 4 DROP.

## Boundaries

A-01 remains open. The plan is not a licence to start product implementation. Exact production ID, actual platform quota, step fallback, scheduled-export configuration, usage/data-field review and eventual transfer/retirement approvals remain open. No app code, Gradle, manifest, workflow or Legacy files are changed by this documentation integration.
