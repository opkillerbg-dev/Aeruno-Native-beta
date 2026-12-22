# Claude Account 2 — Independent audit findings relevant to v1.2 Parts 1–2

**Origin:** Consolidated restatement of the read-only static audit Claude Account 2 supplied for v1.2 sections 1–9. The original report stated it inspected pinned snapshot `f96535a1d9c10e1f6a95aa979db76d7d0804e8bf`, ran static checks in a Claude sandbox on 5 Dec 2026, and did not run Android builds, CI, repo workflows or phone tests. Revalidate source claims against the exact snapshot where possible. These are audit finding IDs, not the separate D-number decisions in V11/V12.

## High-level verdict from the original audit

The audit considered D23–D26 mostly consistent across sections 1–9, and reported that key-register and preference row counts mostly reproduced. It identified high-risk gaps around step baseline ordering, irreversible AT rehearsal, deterministic migration IDs, incomplete Legacy key discovery, route loss and pairing, backup finalization, Layer B sequencing, late Legacy records and encryption timing.

## C. Findings in sections 1–9

### C1 — Medium: stale repository docs conflict with owner decisions
- Path A plan still describes DataStore as the proposed settings store, contrary to D23 (portable settings belong in Room; DataStore is device-local).
- AGENTS.md prototype restrictions still say no GPS, steps, database or migration. P0.6 must explicitly supersede the prototype-only wording, or implementation agents may incorrectly treat it as a permanent prohibition.
- Clarify the earlier statement that repository credentials are unnecessary: the production-signing path needs a secret only inside a gated Environment. Keep secrets out of source and untrusted jobs.

### C2 — Medium: Legacy app ID can be resolved by evidence
- Legacy `build.yml` accepts an `app_id` input and patches Capacitor's package ID. `DATA_AND_MIGRATION.md` already records this.
- Treat actual installed Legacy package ID as an evidence check on the owner's phone, not an unresolved architecture question.

### C3 — Medium: recovery scope is incomplete
- S-RECOV only inspects `shared_prefs/`, which contains step/voice/widget/sync preferences.
- Several migration-relevant records live in WebView localStorage/LevelDB, including swaps and plan state. Recovery inventory must cover both stores.

### C4 — High: key census incomplete and `born` writer missed
- Writers hidden behind local aliases were not found by a narrow `PR.key=` grep: `v2Liquid` (`ui/v2-liquid.js:244`), `v2LiquidP` (`ui/v2-liquid.js:166`), and `v2Rst` (`ui/v2-core.js:25`, `core/sheets-views.js:266`).
- `born` has a writer: `pr.born=Date.now()` at `core/sheets-views.js:266`, with consumers in `axQuiet()`, `ui/help.js` and `ui/settings.js`.
- Fallback preference keys `PR.schedMap`, `PR.workoutEdits`, `PR.routes` / `d.prefs.schedMap` are outside K/UK/M.
- M26 also misses `axHomeMore`, `axIcon`, `axIconMatch`, `arya28v1` localStorage keys.
- The original audit concluded the “6 known outside keys” count and related disposition count were understated. Re-run AST-based census and update all counts, not just a regex.

### C5 — High: Legacy route recording is already lossy; arrays cannot be paired by ordinal
- `saveRoute` (`core/run-extras.js:31`) decimates each recorded route to about 501 points or fewer and drops runs with fewer than 5 points. There is no reliable “exactly 520 points means truncated” detector.
- `routes[dy]` and `rsum[dy]` are independent arrays. `rsum` is pushed for each run and capped at 10; `routes` gets a run only when it has at least 5 points. A shared ordinal can pair a route with the wrong run summary.
- Record-time decimation/drop must be represented honestly as irreversible lossy history; revise M09/M10, AL14 and T-MIG-07.

### C6 — High: deterministic IDs are not deterministic across exports
- `run` IDs based on `planKey + dayIdx + ordinal` are unstable if arrays are truncated/edited or ordering changes.
- `rep_history` uses a rolling last-400 slice, so sequence ordinals shift between exports and duplicate imports can be misidentified as new.
- Plan-key fallback `("p"+n)` inside `doImport` appears to use `n=0` until after the loop, making fallback effectively `p0`; collisions can overwrite silently.
- `day_progress` based on `dayIdx` can shift when a plan is rescheduled.
- Define stable source identity/canonical ordering, collision handling and a two-distinct-export idempotency test.

### C7 — Medium: schema shape contradictions
- Part 1 `setting(key TEXT PRIMARY KEY...)` conflicts with the `id` primary-key rule and UUIDv5 identity used elsewhere.
- `import_meta` is missing from the entity/infrastructure list despite having an ID rule and being exported.
- T-PRV-05 would fail as currently described.

### C8 — High: step data contributes to readiness
- `readiness.js:40` and `features/weekly.js:21` read `PR.ds`.
- Part 1 readiness oracle rows omitted this step input. Add steps to readiness/weekly parity where applicable and make the comparison clock/date injectable and deterministic.

### C9 — Medium: feature-ledger data mapping incomplete
- Original Part 1 matrices failed to cite L1, L5, L6, L9, L18, L22, L30, L31, L32 and L34.
- Rows involving persisted plan data (especially L5/L6/L12) require mapping or an evidence-backed stateless disposition.
- The Part 2 phase table listing all 34 rows is not by itself a substitute for Part 1's entity/data mapping.

### C10 — Low/Medium: smaller source/test inconsistencies
- AL03 says `ds` holds 500 days, but `stepsPrune` keeps 400 days; 500 is the Legacy import slice.
- S-TRIG should cover triggers surviving both `MigrationTestHelper` and a restore file swap.
- REP-05 prohibits repair inserts, but Part 1 section 6.4 offers repair for missing route rows.
- “One historical migration” wording needs to distinguish the single owner-approved Legacy cutover from controlled P10b/recovery/post-cutoff adoption processes.
- Part 1 header references filenames not present in the handoff pack; fix stale source names/cross-references.

## D. Authority Transfer and data-integrity risks

### D1 — Blocker: step baseline is captured after the irreversible authority commit
- P1 section 7.2 places `step_baseline` inside the append-only `authority` row.
- Procedure commits AUTHORITATIVE at step 8, then captures the step baseline at step 9. This leaves the field empty at commit or requires mutating an append-only record.
- A boot-relative step counter cannot be credited from a UTC cutoff unless the baseline and credit interval are defined at a matching instant. Steps between export/capture/cutoff can be lost or misattributed.
- DataStore DL-06 has no atomic relationship with Room.
- AT-date step totals may need an explicit partial/composite policy. Options require technical modelling and, where the counted day/gap is a product policy, owner decision.

### D2 — High: rehearsal contradicts irreversible AT
- SG-BETA / H1 require a full rehearsal of AT steps 1–10 on the production build then “Reset test data”.
- But ATR-01/ATR-06 and P1 section 7.8 forbid reversal after AUTHORITATIVE.
- Introduce a distinct AT rehearsal that never writes AUTHORITATIVE or identify a safe, explicit disposable state; do not assume production AT can be reversed.

### D3 — High: cutoff time and commit time are unconstrained
- No invariant ensures AT commit before cutoff starts; records in the export-to-commit interval may belong to neither system.
- A Native record dated C-1 after commit has no defined owner.
- Legacy `exported` is UTC but “export's local date” needs a timezone not present in Legacy export.
- Planned transfer ID versus ID created at commit is inconsistent.
- No-split checks after freeze can force a Legacy edit/re-export prohibited by ATC-12; perform dry-run validation before final freeze.

### D4 — High: in-memory route points can be lost
- P1 backup barrier can buffer route points in memory while P2 says run data writes to Room as it happens.
- Process death during the barrier can lose those points. AT/restore also needs a rule for active runs.
- Specify durable spool/replay or an explicit accepted-loss boundary.

### D5 — High: AT commit crash recovery incomplete
- After step 8, receipt/snapshot/export/baseline/marker work has no idempotent crash-recovery state machine.
- A missing routes DB after irreversible commit has no safe repair path under current REP-05.
- Keep post-commit progress in a separate state record rather than mutate authority row.

### D6 — High: late Legacy data classification incomplete
- Plan-relative `setLog`, `reps`, `rd` records can be entered after cutoff and later appear in export as `new`; classifying solely by plan index as pre-AT is unsafe.
- Legacy may continue accruing step history through `StepsPlugin.Svc` and Boot receiver after AT; “frozen source” does not stop installed Android services.
- Define a verifiable shutdown and late-export policy.

### D7 — Medium: restore matrix omissions
- No restore case for a different application ID or signing certificate.
- WAL/SHM companion handling needs an explicit rule for pre-restore backups.
- Distinguish checks enforceable by the app from owner-attested independent backup copies.

## E. Backup, privacy and security risks

### E1 — High: SAF finalization is not atomic
- P1 section 9.4 fallback (“create final name then delete partial”) can expose a partial file under final name.
- `ACTION_CREATE_DOCUMENT` gives a final name immediately; rename is not guaranteed by every provider.
- Define provider-independent validity: archive/manifest completion marker plus checksum/backup-record verification; restore and retention reject unverified files regardless of filename; account for orphan partials.

### E2 — High: encryption decision is too late
- AT makes daily scheduled exports start, possibly to a user-selected cloud-synced folder.
- P1 says D-ENC is not needed for AT / Part 2 gates it at Release 1 candidate, which permits plaintext health and GPS exports before privacy/encryption policy is settled.
- Require G-PRIV/D-ENC before first scheduled export or keep scheduled export disabled until decided. Owner decides route inclusion, encryption/passphrase and cloud-folder acceptance.

### E3 — Medium: Layer B retention/shedding dependency
- Layer B shedding order may drop older `import_meta`, potentially the only copy of lossy raw values if Layer A is not retained.
- Acceptable only with explicit dependency on separate Layer A archive. Quota, sideload restore and certificate dependence remain unverified pending B1–B8 tests.

### E4 — Medium: CI and supply-chain hardening
- ZIP-derived Gradle scripts must never run in job with signing material.
- Build unprivileged/unsigned, then sign in a separate gated job.
- Apply-update needs branch restriction and protected paths including `AERUNO_HANDOFF/legacy-reference/**`; inspect actual workflow, not just delete workflow.
- Pin Node version used in Legacy oracle comparison.

### E5 — Low: SQLite compatibility
- `VACUUM INTO` requires SQLite 3.27+. Confirm target-device SQLite version via S-VAC; retain [U] until measured.

## F. Roadmap dependency corrections

### F1 — Before schema freeze (P3)
Resolve: steps model/baseline; durable GPS spool and `run_point`; stable ID keys; schema shape (`setting`, `import_meta`); authority vs post-commit state table; AT rehearsal mode; late-record attribution. GPS/step spikes and section 12 decisions must precede schema freeze.

### F2 — Before importer implementation (P4.7/P10a)
- AST-based key/localStorage census.
- Legacy route/summary characterisation and pairing algorithm.
- Two-distinct-export stable ID test.
- S-REAL fixture/source attribution rehearsal.

### F3 — Before AT
- Step baseline protocol, rehearsal mode, post-commit recovery and step readiness oracle.
- Clock-injected today index for parity.
- ATC-04 independent copies criterion.
- Verifiable Legacy step service shutdown.
- G-PRIV and D-ENC before first scheduled export.

### F4 — Before production rehearsal
- B8 requires signed builds; G-KEY/production signing must precede any gate that requires a production-signed build.

### F5 — Backup tests
- Required B1–B8 tests need to run on the production-signed build where the gate requires that evidence.

### F6 — High: Layer B sequencing conflict
- Earlier plan placed Layer B payload and B1–B8 in P12, but SG-AT requires those outcomes. Move the required Layer B implementation and proof before SG-AT; verify the entire required test set, not just the writer, is correctly sequenced.

## G. Genuine owner decisions from the original audit

1. G-ID / G-KEY: final production package ID, key custody and rotation.
2. G-PRIV with D-ENC: route inclusion by channel, plaintext vs passphrase/encryption, acceptance of cloud-synced destination.
3. G-AT: cutoff date and policy for the AT-day steps / export-to-cutoff gap.
4. G-DISP / G-USE: whether swaps and appearance values matter; R-ATTR only if real fixture shows multiple active plans.
5. G-RET: Legacy retirement observation period.

The original audit treated AST census, migration pairing, deterministic IDs, SAF completion mechanics, rehearsal protocol, step baseline mechanics, VACUUM compatibility, Layer B quota and D-D2D as engineering/evidence questions, not owner decisions.

## H. Questions the earlier audit asked Claude Account 1 to answer

1. Where does step baseline live at commit, and how is `credited_from_utc` honoured? Give state sequence, AT-date `steps_day` schema and loss window.
2. What is AT_REHEARSAL vs AT? Does rehearsal ever write AUTHORITATIVE?
3. Define commit/cutoff invariant, treatment of C-1 data after commit, export timezone, planned transfer ID vs ID created at commit.
4. Replace ordinal route and rep-history IDs; define routes/rsum pairing; fix `p0` fallback.
5. Reconcile setting and import_meta shapes with provenance and T-PRV-05.
6. Re-run AST key census and update UK/AL/64-key counts.
7. Revise route migration and truncation detection for record-time decimation.
8. Re-scope S-RECOV to WebView LevelDB; resolve Legacy app ID from build/phone evidence.
9. Include `PR.ds` in readiness and weekly oracle rows; define parity clock.
10. Specify SAF validity for ACTION_CREATE_DOCUMENT and providers without rename.
11. Confirm scheduled plaintext exports begin at AT and gate AT on privacy/encryption.
12. Re-sequence Layer B ahead of SG-AT; move section 12 dependencies ahead of schema freeze.
13. Define post-commit state machine; reconcile repair rules.
14. Define ATC-04 independence and a verifiable Legacy steps service/Boot shutdown procedure.
15. Map each of 34 ledger rows to data mappings or evidence-backed stateless statements, starting with the missing ten rows.
