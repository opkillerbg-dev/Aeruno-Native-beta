# Part 3 research notes (resume record), 11 Dec 2026
Baseline: zip comment 11d0327e3b9743de2c1ec1767a4772034864b1d8; SHA-256 23e4b0338559ff39439a258b46b5bf6742c937f3e23262dc0ca2df9939171769; 599 files, 691 entries.
Scope: §17 ledger, §19 decisions, §23 "what changed" are fixed by forward refs (§1, §2, §3 row 10, Part 1 conventions, P0.8, SG-PRE-05).
§18 risks, §20 milestones, §21 evidence, §22 traceability: inferred from V11 J, K/L, Appx 2/4, 5 and the assignment order [I].
Files: 04 (§17-18), 05 (§19), 06 (§20), 07 (§21), 08 (§22-23), 09 (appendices), SUPPORT/PART3_CONSISTENCY_REPORT, SUPPORT/PART3_APPROVALS_REQUIRED.
Key findings: see consistency report CF-01..CF-26. Sections 1-16 files were not modified.


## Independent review addendum — 12 Dec 2026

- Live GitHub `main` independently checked at `11d0327e3b9743de2c1ec1767a4772034864b1d8` (EV-08). Comparing the previous baseline `f96535a1d9c10e1f6a95aa979db76d7d0804e8bf` to that commit returns 2 commits ahead, 0 behind, and 26 changed paths; every changed path is `.md` or `.txt`.
- The incremental Part 3 ZIP supplied for review is a separate archive from the full-repository baseline ZIP described in EV-01/EV-02. Its SHA-256 and structural inspection are recorded in EV-09.
- Corrected the CF-20 note: P8.4 in §15/§16 is the PR-screens task and should not be assigned to run-share image work without a separate task-mapping review. CF-20 remains open.
- No task dependency, gate, cutoff, signing, data-migration or owner-disposition decision was changed in this review. CF-02, CF-03, CF-06, CF-12, CF-24 and remaining proposal/owner items stay for Claude and owner review.

## Update 12 Dec 2026 (resume record)
Base: reviewed package. Second full read of §6–§15 done (SUPPORT/PART3_SECOND_READ_REPORT_S6-15.md). New findings CF-27–CF-33. Patch list PL-01–PL-34, GC-01–GC-17, EP-09 added. Checks: PART3_GRAPH_CHECK_SCRIPT.txt, PART3_REF_CHECK_SCRIPT.txt. Still open for the owner: see PART3_APPROVALS_REQUIRED.md. Sections 1–16 unchanged. v1.2 not frozen or approved.
