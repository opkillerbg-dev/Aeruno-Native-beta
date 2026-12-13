# Engineering decision log

This log records engineering choices and evidence under the owner-frozen v1.2 plan. It does not replace owner decisions or close OPEN items. Every change must retain its task/gate ID, evidence and untested items.

## 13 December 2026 — M0 start

- **A-01:** Owner explicitly approved and froze the complete v1.2 plan. See `docs/log/2026-12-13_A01-owner-approval.md`. M0 is authorized; SG-PRE remains the gate before P1.
- **P0.1:** Live main HEAD and baseline comparison are recorded in `docs/CURRENT_STATE.md`. The repository is public; default branch is main; secret scanning and push protection are enabled; repository secret list is empty and `ARYA_PAT` is absent as a repository secret.
- **D23:** Room is the source of truth for portable app data and portable settings; DataStore is limited to device-local preferences/state. Portable settings belong in the AERUNO-managed export/round-trip path.
- **D24:** After verified Authority Transfer, Native is the sole system of record. Legacy remains frozen and read-only; no dual-writing or routine re-imports.
- **D25:** Legacy retirement is a distinct later stage after cutover acceptance, two verified archives, field dispositions, restore checks and owner approval.
- **D26:** Retain both AERUNO-managed backups and Android Auto Backup, with their distinct coverage, privacy and completeness constraints.
- **OD-02 / signing:** Option A remains selected: offline permanent key, two independent encrypted copies, owner-approved GitHub Environment. No key or signing secret is created in this M0 work.

## Open owner/evidence items retained

OD-01 production application ID; OD-03 fallback step-source decision after phone evidence; OD-12 scheduled-export policy (scheduled export stays off); G-USE; G-DISP/G-RECOV; G-AT; G-RET; R-ATTR if triggered; D-D2D if needed; P0.7 N04 phone result/dated waiver; P0.9 Environment approval tests; phone-only steps/GPS/backup/performance tests. This log does not resolve them.
