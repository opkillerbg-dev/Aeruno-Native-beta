# AERUNO Native Android — development workspace

> **Start with [`START_HERE.md`](START_HERE.md).** It identifies the current repository baseline, the v1.2 plan and the project boundaries.

**Architecture:** Path A — Kotlin + Jetpack Compose (owner-selected 23 Nov 2026).  
**Current code status:** Native prototype, not feature-complete.  
**Current plan status:** v1.2 sections 1–16 integrated draft; Part 3 (sections 17–23), final review and owner approval remain pending.

## Current master development plan

The working documents are in [`AERUNO_HANDOFF/MASTER_DEVELOPMENT_PLAN_v1.2/`](AERUNO_HANDOFF/MASTER_DEVELOPMENT_PLAN_v1.2/). Start with its `README.md` or open the combined reading copy. The plan is not frozen. Do not treat engineering proposals as owner decisions or defined tests as passed tests.

## Current G01 design checkpoint

G01 Plan Task 1 (canonical day model and progress metrics) and Task 2 (Weekly Rhythm) are approved at the HTML prototype level. Task 3 — Full Plan Calendar — has not started. Latest approved reference: [`design/plan-screen/aeruno_g01_v06_1c_2_2_e_final_qa.html`](design/plan-screen/aeruno_g01_v06_1c_2_2_e_final_qa.html). The HTML is a design/interaction reference, not a native Compose screen.

## Visual reference pack

The art-direction pack is in [`AERUNO_Visual_Reference_Pack_v1/`](AERUNO_Visual_Reference_Pack_v1/). See [`AERUNO_HANDOFF/VISUAL_REFERENCE_PACK_GUIDE.md`](AERUNO_HANDOFF/VISUAL_REFERENCE_PACK_GUIDE.md).

## Build the prototype

GitHub Actions builds the debug APK through **Build debug APK**. A green run confirms compilation and configured checks only; it does not establish feature completeness or smoothness.

## Repository updates

The **Apply update** workflow expects one root-level `update.zip` with exact repository-relative paths and no enclosing folder. `.github/` entries are skipped and must be added manually. Review the ZIP before upload. The Legacy reference folder is read-only and must never be included in an update ZIP.

## Safety and identity boundaries

- Current prototype ID: `com.aeruno.nativeprototype` (temporary; not production identity).
- Production app ID and signing-key custody remain owner decisions.
- Legacy app identity, signing, storage key/schema, backup format and source remain frozen.
- No secrets, keystores, tokens, personal data or backups belong in this public repository.
