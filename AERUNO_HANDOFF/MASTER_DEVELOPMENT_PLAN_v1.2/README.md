# AERUNO Native — Master Development Plan v1.2

**Status:** working draft; sections 1–23 exist, but the complete plan is not approved or frozen.  
**Current owner-decision baseline:** 13 December 2026.  
**Repository baseline checked:** `d53db87d0c6c9617334b47b1f1f7531869ceab06`.

## Read order

1. `OWNER_APPROVED_INTEGRATION_2026-12-13.md` — controlling record of the owner's current approvals, overrides and unresolved decisions.
2. `05_SECTION_19_OWNER_DECISIONS.md` — original decision-register structure; reconcile its older OPEN labels with the 13 December integration record.
3. `01_SECTIONS_1-4_INTEGRATED.md` — product, architecture and system overview.
4. `02_SECTIONS_5-9_INTEGRATED.md` — settings, data model, Authority Transfer, migration, backup and restore.
5. `03_SECTIONS_10-16_CLEAN.md` — identity, signing, security, CI, GPS/steps, QA, tasks and gates.
6. `04_SECTIONS_17-18.md` — feature ledger and risk register.
7. `06_SECTION_20_MILESTONES.md`, `07_SECTION_21_EVIDENCE_UNVERIFIED.md`, and `08_SECTIONS_22-23.md` — milestones, evidence, traceability and governance.
8. `09_APPENDICES.md` and `SUPPORT/` — conventions, tests, audit reports, patch history and source material.

## Current authority

The 13 December owner integration record supersedes earlier conflicting statuses and proposal labels where it explicitly records a decision. Historical checklists remain as historical evidence; they are not the current decision register. No approval is inferred from silence.

Individual decisions approved so far include Path A carry-forward, signing Option A subject to tests, the agreed backup/privacy rules, Authority Transfer rules, the Release 1 feature dispositions and the multi-theme direction with Old Money Light first. The exact production application ID, device-evidence-dependent choices, migration-field dispositions, actual transfer/retirement approvals and whole-plan approval remain open. See the integration record for the full list.

## Important boundaries

- The plan is not an implementation authorisation by itself. A-01 (whole-plan approval/freeze) remains open.
- Do not edit the Legacy reference source.
- Do not modify app code, Gradle, workflows or manifests during documentation reconciliation.
- Keep `[O]`, `[I]`, `[OPEN]`, `[U]` and `[S]` evidence meanings intact. A planned test is not a passed test.
- Reconcile the current integration record into the individual canonical sections, regenerate the combined plan and counts, perform an independent consistency check, then present the complete plan for explicit owner approval.

## Plan files

- `01_SECTIONS_1-4_INTEGRATED.md`
- `02_SECTIONS_5-9_INTEGRATED.md`
- `03_SECTIONS_10-16_CLEAN.md`
- `04_SECTIONS_17-18.md`
- `05_SECTION_19_OWNER_DECISIONS.md`
- `06_SECTION_20_MILESTONES.md`
- `07_SECTION_21_EVIDENCE_UNVERIFIED.md`
- `08_SECTIONS_22-23.md`
- `09_APPENDICES.md`
- `MASTER_DEVELOPMENT_PLAN_v1.2_DRAFT_SECTIONS_1-16.md` — combined reading copy; regenerate after section-level reconciliation.
