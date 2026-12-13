# AERUNO Native — new chat handoff prompt

You are continuing work on the private Android app **AERUNO Native**. Start by reading this prompt and inspecting the attached repository ZIP at its exact Stage 1 commit. Do not ask the owner to repeat information already provided here.

## Project identity and boundaries

- Repository: `opkillerbg-dev/Aeruno-Native-beta`, branch `main`.
- Architecture: Path A — Kotlin + Jetpack Compose.
- Product: private, single-user Android fitness app. Public/commercial distribution, multi-user support and Play Store release are out of scope.
- Legacy Capacitor app is frozen and read-only. Never edit Legacy, its signing identity, storage schema, backup format or source from the Native repo. No ongoing sync or dual-write. After a separately verified Authority Transfer, Native becomes the only system of record.
- Current Native prototype ID is `com.aeruno.nativeprototype`, minSdk 31. It is temporary, not the production application ID. Product features, production persistence, migration, backup restore and cutover are not yet complete.
- Inspect the actual repo before making any code change. Preserve working functionality and the GitHub Actions workflow. Work in small, tested increments. Do not use mock-only prototype constraints as the full app feature scope.

## Current repository baseline

- Stage 1 initial documentation consolidation commit: `6b704005819487670747b336fae38475ca8c833c`.
- Stage 1 follow-up reconciliation commit: `e2ecf9e658916f52461b3a5eaaee99022fa15dfc`.
- Stage 1 follow-up documentation reconciliation commit: `e2ecf9e658916f52461b3a5eaaee99022fa15dfc`. It completes the full baseline-register consolidation, EV-17 static validation record and this handoff prompt. Use the actual `main` HEAD in the attached archive as the current source of truth.
- Canonical plan: `AERUNO_HANDOFF/MASTER_DEVELOPMENT_PLAN_v1.2/MASTER_DEVELOPMENT_PLAN_v1.2_CANONICAL_REVIEW_DRAFT.md`.
- Start page: `START_HERE.md`.
- Stage 1 reconciliation log: `docs/log/2026-12-13_stage1-documentation-closure.md`.
- Original plan sections and `FINAL_INTEGRATION/` files are retained for audit history; the canonical review draft is the current reading copy and includes detailed baseline risk, evidence, traceability and governance sections plus current amendments.
- No source code, Gradle, manifest, workflow or Legacy files were changed by Stage 1.

## Stage 1 result

Stage 1 consolidated documentation, resolved known stale status/design wording, preserved the full risk/evidence/traceability baselines, and updated root README, START_HERE, AGENTS, roadmap, Path A companion, design-system guidance and evidence notes.

Static checks recorded in EV-17:
- Task graph: 145 task rows. Original text plus gate edges has three cycles. Applying approved GC corrections yields 149 nodes, 211 edges, zero cycles.
- 282 requirement/gate IDs and 145 task IDs table-defined; no cited-but-undefined task IDs.
- Approved ledger K/UK/AL data references have no unmatched identifiers.
- Feature ledger: 34 rows, 23 R1 / 7 LATER / 4 DROP. L28 remains R1 with Glass Studio dropped as a sub-feature.
- Cross-reference scanner reported one `BKX-2` apparent hit, which is a false positive from the separate unverified identifier `U-BKX-2`. The scanner identified 143 test-ID mentions and 99 explicit table-row definitions; prose/range mentions still need proper structured test-catalog reconciliation. Permanent deterministic count tool remains P0.8.
- Independent review of the complete canonical draft remains open.

## Critical approval gate — do not skip

**A-01, explicit owner approval/freezing of the complete v1.2 plan, is still OPEN.** Do not start M0 or change code until the owner has read the canonical plan and explicitly says approve/freeze (or requests specific amendments). No approval by silence. The owner has not yet approved the entire plan merely by approving individual 13 December decisions.

Once A-01 is explicitly approved, Stage 2 is M0 engineering baseline (P0.1–P0.11) and must follow the exact task sequence/gates in the canonical plan. Do not treat this handoff as approval.

## Locked project decisions to preserve

- Signing: Option A — permanent offline-generated key, two separately encrypted copies, GitHub Environment with owner-required approval. Tests are pending. Option B is only a contingency if A fails or the owner changes the decision. No credentials in public repo.
- Design: Old Money Light first; extensible role-based foundation for future light/dark themes; Forest identity; Big Shoulders Display, Instrument Serif, Inter. Keep basic appearance/FX controls; full Glass Studio editor dropped.
- Storage: Room for portable records and portable settings; DataStore only for device-local preferences/state. Portable settings included in backup/export.
- Backups: both AERUNO-managed snapshots/manual exports and Android Auto Backup. No artificial hard 200 MB cap on local managed backups; do not delete the only verified recovery copy. Android determines cloud quota, which must be tested; no silent truncation. Raw GPS excluded from cloud Auto Backup/transfer; local AERUNO snapshots can include routes. Scheduled export remains off pending OD-12.
- Transfer: same local calendar day and within 120 minutes from export to commit; abort/restart with fresh export if exceeded. R-A rehearsal uses a separate database. Owner separately authorises actual transfer at the gate.
- Steps: Health Connect preferred; OD-03 fallback still open until device evidence. Foreground reads only. Show source. Persist step-access arming continuity. Do not combine Legacy and Native partial daily totals. `steps.source_preference=auto`.
- Runs: discarded runs hidden/recoverable for 30 days. Bridge only short GPS signal gaps and flag bridged distance; never bridge actual run interruptions.
- Weekly Rhythm: seven equal full-width tap regions; no drag-to-scrub.
- Old N05 benchmark card superseded by S1 performance comparison. N04 closes only after the owner's phone GO/NO-GO or a dated waiver.
- Feature ledger: 23 R1 / 7 LATER / 4 DROP; L21 file sync DROP. Feature disposition does not decide the 70 K/UK/AL historical field dispositions.

## Next work sequence

1. Inspect the latest repository snapshot and verify all Stage 1 files and the update ZIP content.
2. Have the owner review the canonical plan and explicitly resolve A-01. Do not guess or silently approve open owner decisions.
3. After A-01 only, execute M0 P0.1–P0.11, respecting SG-PRE and each dependency. Stage 2 is not product implementation yet.
4. Use Pinterest references only for relevant visual inspiration after discovering the connected Composio tool and confirming an active connection; treat pins as inspiration, not project requirements. The owner reports adding Pinterest to Composio, but connection/tool availability must be verified before use.

## Working style

Use plain English, precise status, and direct recommendations. Explain trade-offs without jargon. Do not rush. For visual/design work, the owner values distinctive, editorial, architectural craft rather than generic UI. Preserve the AERUNO visual identity while staying within the current owner-approved theme scope. Always inspect existing work before proposing changes, and never claim a build/device test passed without evidence.
