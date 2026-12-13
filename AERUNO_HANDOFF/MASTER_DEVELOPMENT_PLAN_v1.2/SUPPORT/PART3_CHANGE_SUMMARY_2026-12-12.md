# Part 3 change summary, 12 Dec 2026
**Base:** the independently reviewed package (`AERUNO_Part3_update_reviewed_2026-12-12.zip`); its corrections (EV-01/02 wording, EV-08, EV-09, U-SRC-1/4 closed, CF-01/20/22 wording) are kept. **Not frozen, not approved. No application code, no workflow change, sections 1–16 untouched.**

## Added files (SUPPORT/)
- `PART3_SECOND_READ_REPORT_S6-15.md`: full second read of §6–§15 (and §16, front matter): ranges, method, limits, findings with quoted anchors, checks that found nothing.
- `PART3_INTEGRATION_PATCH_LIST.md`: 34 patch items PL-01–PL-34, each with section/ID, existing wording, exact proposal, reason/impact, approval needed.
- `PART3_CHANGE_SUMMARY_2026-12-12.md`: this file.
- `PART3_GRAPH_CHECK_SCRIPT.txt`, `PART3_REF_CHECK_SCRIPT.txt`: the two static checks (saved as `.txt`, not executable).
## Updated Part 3 files
- `04` §17–18: task owners for L14 share (P6.8), L32 (P2a.4), L33 (P2a.1, P12.1); the draft's "P8.4" removed (it is PR screens); L21 label conflict noted; risks R-SIGNB, R-COUNT, R-GATE updated.
- `05` §19: DEC-02 strengthened (no default by silence), DEC-02a operating states; EP-01 same-day explicitly not adopted; EP-08 widened to GC-01–GC-17, each answered separately; EP-09 added; D22 note.
- `06` §20: gate ordering 20.1a; M0, M9, M10 aligned with the proposals.
- `07` §21: EV-10 (second read), EV-11 (cycle check), EV-12 (reference check); new unverified items U-STP-22, U-SIGN-1, U-SHELL-1, U-SHARE-1, U-CNT-1, U-GATE-1.
- `08` §22–23: 22.6 traceability deltas; 23.4 rewritten as GC-01–GC-17 with class and approval; 23.8 count-script assignment (path, AC1–AC6); freeze reading.
- `09` appendices: status vocabulary, PL/GC/approval IDs.
- `SUPPORT/PART3_CONSISTENCY_REPORT.md`: 34 rows (33 findings, CF-12 split): RESOLVED 16, PROPOSED 15, OPEN 3.
- `SUPPORT/PART3_APPROVALS_REQUIRED.md`: rebuilt around explicit items A, B (B-01 same-day, B-02 signing, B-03 `armed_at_utc`, B-04 GC list, B-05 EP), C (ledger rows), D, E.

## What the second read changed
- **New findings:** CF-27 (G-PRIV defaults adopted by silence), 28 (proposals missing from §19), 29, 30, 31, 32, 33.
- **Confirmed and sharpened:** CF-02/03 are real cycles (3 found, 0 after GC-01/02); CF-06 reaches P4.8, P10a.9, P12.6, BKX-08, SG-PRE-01; CF-24 is a literal contradiction in 12.2.11/ATX-06 INV-3; CF-12 split into silence (resolved) and tag (open).
- **Corrected from my first draft:** CF-20 task assignment (P8.4 was wrong).

## Not done (by instruction)
Sections 1–16 not edited. No GC, ledger disposition, signing option, backup/migration/AT policy or same-day cutoff is approved. v1.2 not marked frozen or approved.
