# Sections 22–23 — reconciled traceability, corrections and governance

## 22.1 Feature and count traceability

- The stable feature ledger remains 34 rows (L1–L34).
- Owner-approved dispositions are **23 R1 / 7 LATER / 4 DROP**. The previous 23/8/3 count is superseded because C-03 explicitly drops L21 file sync.
- All 70 K/UK/AL data dispositions remain separate from feature scope and remain open until migration preview/review.
- The previous static review reported 145 task records and 229 table-defined requirement IDs mapped. Those are 12 Dec baseline figures, not regenerated post-reconciliation counts. Regenerate using P0.8 `tools/plan/generate_counts.py` once implemented; the script must be deterministic and fail on seeded mismatches (AC1–AC6 in the original §23.8).
- Requirement/test/task cross-references must be rerun after the actual final section files and this amendment layer are assembled. Do not mark a crosswalk “passed” just because it existed in the old review.

## 22.2 Traceability amendments to carry through

| Requirement/obligation | Authoritative owner/task mapping |
|---|---|
| Settings/theme portability | Room portable settings; export-completeness registry includes any portable theme setting; DataStore stays device-local. |
| `DELETE.txt` | P0.4; ordinary file deletion only; protected paths must be refused. |
| N04 gate | P0.7; owner phone GO/NO-GO or recorded waiver. |
| Count generation | P0.8; `tools/plan/generate_counts.py`; dated Markdown and latest JSON outputs. |
| Environment signing | P0.9; Option A only after required approval tests. |
| Legacy census diff | P0.11/CI-15. |
| Theme roles and motion | P2a.1; Old Money Light first; multiple light/dark variants supported; reduce-motion tokens. |
| Floating navigation / Android shell | P2a.4; edge-to-edge, insets, predictive back and refresh-rate observation. |
| Run share image | P6.8; persisted run to PNG/share sheet; privacy note, bitmap-size/palette test and phone share check. |
| Step arming | P1.8/3.11 and transfer rehearsal; persistent observed-grant start, separate probe timestamp. |
| Migration ID/nudge characterisation | P1.9 and P10a rerun; T-MIG-03 before identity freeze. |
| Scheduled export | refusal gate can pass while OFF; OD-12 must be recorded before enabling. |
| Transfer preflight | PAT.0 depends on P10a.5 and candidate date, read-only; G-AT is recorded last. |
| Transfer rehearsal | R-A separate database; D17–D19 evidence at P10a.11. |
| Release 1 scope | R1 rows in §17; P12.7 also waits for P11 decisions. |
| Cutover | at least 14 consecutive Native-only days before SG-CUT. |

## 23.1 Current precedence

1. Newest dated owner decision in `docs/log/`.
2. `OWNER_APPROVED_INTEGRATION_2026-12-13.md` and this `FINAL_INTEGRATION/` amendment set.
3. Repository safety rules in `AGENTS.md`, except where explicitly superseded by a later owner decision (never use this clause to bypass security).
4. Detailed original v1.2 sections 1–23, read with the amendments above.
5. The V11 passages specifically cited by PL-11 remain normative by reference to `SUPPORT/MASTER_PLAN_v1.1_REFERENCE.md`; all other historical V11/reference material is context only.

Historical checklists, old OPEN labels and pre-answer proposals remain evidence only where a later dated decision has superseded them.

## 23.2 Change control

- **GOV-01:** v1.2 remains a draft until the owner records A-01 approval. The documentation integration package does not freeze it.
- **GOV-02:** after owner approval, non-material engineering findings go to the engineering decision log.
- **GOV-03:** changes to architecture, safety, data integrity, authority model or critical path require a dated plan revision and owner approval.
- **GOV-04:** task, test, requirement, decision and ledger IDs remain stable; never renumber/reuse them.
- **GOV-06:** one implementation card at a time, green CI before a card is counted complete, and a log entry for each card.
- **GOV-07:** schema changes ship with a migration test and export-registry update in the same change.
- **GOV-08:** package ID, signing and app-data changes require explicit owner approval.

## 23.3 GC correction register — current disposition

| GC | Current status | Integration treatment |
|---|---|---|
| GC-01 | APPROVED | PAT.0 read-only preflight needs P10a.5 and candidate date; G-AT recorded last; PAT.1 onward after SG-AT/G-AT. |
| GC-02 | APPROVED | P7.9 unit tests close earlier; D17–D19 evidence moves to P10a.11 rehearsal. |
| GC-03 | APPROVED — mechanical | Add P10a.12 to SG-AT phase list. |
| GC-04 | APPROVED | Scheduled-export refusal path can close while scheduling remains off; enabling/encryption waits for OD-12. |
| GC-05 | NOT APPLICABLE UNDER SELECTED OPTION A | No local-signing path-B patch now. Revisit only if the owner changes from Option A or Option A tests fail and the fallback is recorded. |
| GC-06 | APPROVED — mechanical | Observation length is OD-11, not a silent default. OD-11 is now approved at 14 consecutive days. |
| GC-07 | APPROVED | Separate persisted `armed_at_utc`/DL-16 from STAGE `probe_at_utc` and probe status. |
| GC-08 | APPROVED | Rehearsal follows same-day cutoff; no “next midnight” cutoff. Depends on approved EP-01. |
| GC-09 | OPEN | Whole-plan freeze remains tied to A-01; do not mark complete. |
| GC-10 | APPROVED — mechanical | Assign share image, shell/refresh and motion work to P6.8, P2a.4, P2a.1 and P12.1. |
| GC-11 | APPROVED | Run T-MIG-03 in P1.9 before P3.11 identity freeze, then rerun in P10a. |
| GC-12 | APPROVED | P0.8 owns deterministic count-generation script and outputs. |
| GC-13 | APPROVED THROUGH A-02 | Remove “adopted unless objected” wording; no approval by silence. |
| GC-14 | APPROVED | Use “awaiting feature” for work waiting on a future feature. |
| GC-15 | APPROVED | P12.7 waits for P11 optional-feature decisions. |
| GC-16 | APPROVED WITH C-01–C-06 | Release 1 scope follows the final §17 ledger. L21 is DROP under C-03. |
| GC-17 | APPROVED | SG-PRE-01 includes P0.7 N04 result or a recorded owner waiver. |

## 23.4 PL patch disposition — current reading

- **PL-01–PL-11:** approved mechanical/document corrections; use the exact changes described in the original patch list, except where the later specific decisions below supersede a row.
- **PL-12:** approved through A-02; no approval by silence.
- **PL-13:** approved through EP-01; same-day rule is now an owner-approved requirement, not merely [I].
- **PL-14/PL-15:** approved through GC-01/GC-02.
- **PL-16:** approved mechanical addition of P10a.12 to SG-AT list.
- **PL-17:** approved through GC-04.
- **PL-18:** not applied under current Option A selection; contingency only if Option B is later selected.
- **PL-19:** approved through OD-11; 14 consecutive Native-only days.
- **PL-20–PL-23:** approved mechanical task assignments for run-share image, Android shell and motion/accessibility.
- **PL-24/PL-25:** approved through GC-11/GC-12.
- **PL-26/PL-27/PL-28:** approved through GC-14/GC-15/GC-16.
- **PL-29:** superseded by C-03; L21 file sync is DROP, not LATER.
- **PL-30/PL-31/PL-32:** approved through GC-17/GC-07/GC-08.
- **PL-33:** OPEN with A-01; it cannot declare the plan frozen before owner approval.
- **PL-34:** approved mechanical update to the dependency-check description. Rerun the check after the final texts are assembled.

## 23.5 Integration/approval state

The 13 December decision record, current feature ledger, section amendments, risks, owner register, milestones, evidence addendum and governance/correction register form the reconciled v1.2 working draft. The original detailed section files are retained as baseline sources and must be read together with the amendment layer. This package is not a claim that every original paragraph was destructively rewritten or that all static checks have been rerun.

**Still required:** independent review of the reconciled plan; rerun graph/reference/count checks against the assembled final text; owner review of unresolved items; explicit A-01 decision. No app code, Gradle, manifest, workflow, signing key or Legacy change is authorised until that approval and the M0 entry gates are complete.
