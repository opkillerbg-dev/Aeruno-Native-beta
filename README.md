# AERUNO Native Android — development workspace

> **Start with [START_HERE.md](START_HERE.md).** The canonical v1.2 review draft is linked there.

**Architecture:** Path A — Kotlin + Jetpack Compose (owner-selected 23 Nov 2026).  
**Product scope:** private, single-user Android app.  
**Code status:** Native prototype only; not feature-complete.  
**Plan status:** v1.2 consolidated review draft; A-01 whole-plan approval remains open.

## Canonical development plan

Use [MASTER_DEVELOPMENT_PLAN_v1.2_CANONICAL_REVIEW_DRAFT.md](AERUNO_HANDOFF/MASTER_DEVELOPMENT_PLAN_v1.2/MASTER_DEVELOPMENT_PLAN_v1.2_CANONICAL_REVIEW_DRAFT.md) as the single plan review document. Source section files and the FINAL_INTEGRATION directory remain available for audit history; do not use them as competing current reading copies. In case of discrepancy, follow the precedence rules at the beginning of the canonical draft.

## Current design checkpoint

G01 Plan Task 1 (canonical day model and progress metrics) and Task 2 (Weekly Rhythm) are approved at the HTML prototype level. Task 3 (Full Plan Calendar) and the connected Plan journey review remain pending. Manage Plan V05.2.1 must be revised to the approved Plan logic/metrics before it is submitted for approval. HTML references are design/interaction specifications, not native Compose screens.

## Visual reference pack

The art-direction pack is in [AERUNO_Visual_Reference_Pack_v1/](AERUNO_Visual_Reference_Pack_v1/). See [VISUAL_REFERENCE_PACK_GUIDE.md](AERUNO_HANDOFF/VISUAL_REFERENCE_PACK_GUIDE.md).

## Build the prototype

GitHub Actions builds the debug APK through **Build debug APK**. A green run confirms compilation and configured checks only; it does not establish feature completeness, device behaviour or smoothness.

## Repository updates

The **Apply update** workflow expects one root-level `update.zip` with exact repository-relative paths and no enclosing folder. `.github/` entries are skipped and must be applied separately by the owner. Review every ZIP before upload. The Legacy reference folder is read-only and must never be included.

## Safety and identity boundaries

- Current prototype ID: `com.aeruno.nativeprototype` (temporary; not production identity).
- Production app ID and signing-key custody remain owner decisions; signing Option A is selected but its approval-path tests remain pending.
- Legacy app identity, signing, storage key/schema, backup format and source remain frozen.
- No secrets, keystores, tokens, personal data or backups belong in this public repository.
