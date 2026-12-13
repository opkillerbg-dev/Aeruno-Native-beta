# AERUNO Native — v1.2 final reconciliation layer

**Document status:** reconciled working draft for owner review. **Not approved or frozen.**  
**Decision authority:** owner decisions dated 13 December 2026.  
**Repository baseline inspected:** `741fd67c194ccf8d08e1c3ef349fb987b52c9cfd` (`main`).

## Purpose and how to read this pack

The original v1.2 section files contain detailed requirements, task specifications, tests and data contracts. This integration pack applies the later owner decisions to those sections without deleting the prior review history. It is the **normative amendment layer**: where an original section, 12 December checklist, older handoff or historical note conflicts with a decision recorded here, this 13 December reconciliation controls.

Read in this order:

1. `OWNER_APPROVED_INTEGRATION_2026-12-13.md` — complete owner-decision source record already in the plan folder.
2. `FINAL_INTEGRATION/01_SECTIONS_1-16_AMENDMENTS.md` — exactly where the first 16 sections change and what now controls.
3. `FINAL_INTEGRATION/17_FEATURE_LEDGER.md` — current owner-approved feature dispositions and corrected counts.
4. `FINAL_INTEGRATION/18_RISK_AMENDMENTS.md` — risk changes caused by the approved decisions.
5. `FINAL_INTEGRATION/19_OWNER_DECISION_REGISTER.md` — current decision register; it supersedes stale OPEN labels in the 12 December register.
6. `FINAL_INTEGRATION/20_MILESTONES_AND_GATES.md` — corrected sequence, entry conditions and task dependencies.
7. `FINAL_INTEGRATION/21_EVIDENCE_STATUS.md` — verified repository/build evidence and remaining unverified work.
8. `FINAL_INTEGRATION/22-23_TRACEABILITY_AND_GOVERNANCE.md` — correction statuses, change control and traceability requirements.
9. `FINAL_INTEGRATION/REMAINING_OWNER_APPROVALS.md` — concise list of what still needs a choice, evidence or approval.

The original detailed files remain at the parent folder (`01_SECTIONS_1-4_INTEGRATED.md` through `09_APPENDICES.md`). They are retained as the detailed baseline and review history; use them **together with this integration layer**, not by themselves. The old `SUPPORT/PART3_APPROVALS_REQUIRED.md` and 12 December approval wording are historical question lists, not current status.

## What is finished in this documentation pass

- All owner decisions recorded on 13 December have been mapped to affected sections.
- The 34-row feature ledger has current dispositions: **23 R1, 7 LATER, 4 DROP**.
- The selected signing route is Option A; Option B is contingency only.
- Backup privacy, retention/capacity, platform quota and completeness rules are aligned.
- The Authority Transfer cutoff, step-arming record and rehearsal method reflect the approved decisions.
- All GC corrections have a current disposition; GC-09 stays open because it depends on A-01.
- Old assertions that decisions were open or approved by silence are superseded.

## What is deliberately not claimed

- A-01 (approval/freezing of the complete v1.2 plan) is still open.
- The exact production application ID is not chosen.
- The final Android Auto Backup quota is not known until testing on the relevant Android/device path.
- The step-source fallback, scheduled-export destination/settings, 70 K/UK/AL field dispositions, actual Authority Transfer and Legacy retirement remain open.
- No application code, Gradle file, manifest, GitHub workflow or Legacy source file is changed or authorised by this package.
- Passing GitHub CI does not equal a phone test, production signing test, migration test or backup-restore test.

**Meaning of “final” here:** the decisions and section-level amendments are reconciled into a reviewable v1.2 draft. “Final” does not mean owner-approved, frozen, built or ready for real data.
