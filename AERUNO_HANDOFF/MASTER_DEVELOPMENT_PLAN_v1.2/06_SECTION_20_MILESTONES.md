# AERUNO Native — Master Development Plan v1.2 — PART 3, section 20
## 20. Milestones and delivery plan
No dates, no effort estimates. Order is by dependency; §14.1's table remains authoritative, amended only by GC items if approved (§23.4).

**You are here (12 Dec 2026):** Part 3 drafted, independently reviewed once, and corrected after a second full read of §6–§15 (`SUPPORT/PART3_SECOND_READ_REPORT_S6-15.md`). Corrections to §1–16 are proposals in `SUPPORT/PART3_INTEGRATION_PATCH_LIST.md`; none is applied or approved. Done: Path A; G01 Task 1–2; sections 1–16. No product code [V].

### 20.1 Milestones
| M | Content (tasks) | Entry | Exit | Owner actions | If it fails |
|---|---|---|---|---|---|
| M0 Baseline | P0.1–P0.11 (P0.8 includes the count-generation script, GC-12) | v1.2 approved; GC-01–GC-05 answered | **SG-PRE** | N04 check; paste workflows; Environment click; OD-07, OD-08 | Old workflow stays pasteable |
| M1 Domain + shell | P1.1–P1.13, P2a.1–P2a.7, P2b.1–P2b.6 | P0.3 (P0.11 before P1.8/1.9) | E12 fixtures; P2b approval | S1 phone check; Task 1–2 review; EP-01 | Code only; revert |
| M2 Persistence | P3.1–P3.12 | P1, S4, S3-core, S2h-core | SDR written; P3 tests | Supply RF1 | Schema still cheap to change |
| M3 Plan slice | P4.1–P4.9 | P2b, P3.1–P3.4, S5 | Production-ID APK | **G-ID, G-KEY**; first G-USE pass; D12 | Stay on debug ID, disposable data |
| M4 Train | P5.1–P5.8 | P4.3–P4.4 | P5 acceptance | Session device test | Fix forward |
| M5 Run | P6.1–P6.10 | P3.3, P2a, S3 | T1–T4 logged | S3 protocol; D20, D21 | Gaps shown; T1 change only with evidence |
| M6 Steps + Today | P7.1–P7.10 | P0.5, P1.12, P3.3 | 12.2.14 (D17–D19 per GC-02) | S2 series; OD-03/04/05 | Health Connect only |
| M7 History + engines | P8.1–P8.5, P9.1–P9.12 | P5.3, P6.2, P7.4 | Oracle parity | Settings round trip; OD-12 or deferral | Re-golden; no data change |
| M8 Beta readiness | P10a.1–P10a.7 | M3–M7 | **SG-BETA** | Rehearsal on production build | Reset test data |
| M9 Pre-transfer | P10a.8–P10a.12 | SG-BETA | **SG-AT** | G-USE, G-DISP, G-PRIV, OD-06, OD-09, OD-12 (or recorded deferral), two key copies; **G-AT is recorded last (SG-AT-11)** | Legacy stays authoritative |
| M10 Authority Transfer | PAT.0–PAT.5 (**PAT.0 runs before SG-AT closes**, needs P10a.5 and a candidate date, GC-01) | SG-AT for PAT.1 onward | `AT_COMPLETE` | Owner runs it | Before commit: abort, PRE_AT. After: resume tasks, fix forward |
| M11 Native-only Beta | P10b.1–P10b.4 | PAT | **SG-NB** | Daily use; Legacy shutdown evidence | Add-only; snapshot restore |
| M12 Release 1 candidate | P11.1–P11.10, P12.1–P12.7 | SG-NB | **SG-R1C** | D7 per row; OD-10 | Fix forward |
| M13 Cutover | P12.8, observation | SG-R1C | **SG-CUT** | OD-11; approval | Extend observation |
| M14 Retirement | P12.9, P12.10 | SG-CUT | **SG-RET** | G-RET; uninstall | Do not uninstall |

Gates are exactly §16: SG-PRE, SG-BETA, SG-AT, SG-NB, SG-R1C, SG-CUT, SG-RET. Milestones add no gate condition.

### 20.1a Gate ordering under the proposed corrections (not approved)
1. P10a.5 (wizard with dry-run mode) → **PAT.0** (non-final export, candidate date C, read-only) → report in hand (SG-AT-02, SG-AT-12).
2. P7.9 (code, unit tests) → P10a.5 → P10a.11 (`T-STP-D17..D19` in the rehearsal) → SG-AT-07.
3. SG-AT-01…10, 12 green → **G-AT recorded (SG-AT-11)** → PAT.1.
4. P9.12 refusal gate closes at SG-BETA; OD-12 (or recorded deferral) is due at SG-AT-05.
The cycle check of 12 Dec finds 3 cycles in the text as written and none under items 1–3 [S: `SUPPORT/PART3_GRAPH_CHECK_SCRIPT.txt`, static, limited to the cross-references it lists].

### 20.2 Parallel work and critical path
- §14.2 unweighted path to SG-AT: P0, S1, P2a, P2b, P4, P5, P7t, P10a-core, SG-BETA, P10a-final, SG-AT [S in the 6 Dec audit; not re-run here].
- Start early: P9 engines (after P1.7), P6 (after P3 and S3), S2/S3 device series, P10a.12 (needs only P0.1), G-ID/G-KEY.

### 20.3 Owner long poles
| Item | Lead | Start | Needed |
|---|---|---|---|
| S2/S2h: 8 h idle, 5 nights, 24 h battery runs | ≥7 days | M0 | M6 |
| S3 walks and kills | sessions | M0 | M5 |
| Computer for key generation, two copies | once | M0 | M3 |
| RF1 redacted export, private | once | M1 | P3.12 |
| 34-row usage inventory; 70 dispositions | hours | M3 | SG-AT |
| Observation (OD-11) | calendar | SG-R1C | SG-CUT |

### 20.4 Immediate next actions
1. Owner: review the second-read report, the patch list and the consistency report; answer `SUPPORT/PART3_APPROVALS_REQUIRED.md` item by item (silence approves nothing).
2. After approval: final integration (§23.6) applying only the approved patches. No code before it.
3. P0.1 against commit `11d0327…`.
4. P0.2–P0.4, P0.11; then P0.5 spikes so owner device time starts.
5. P0.6 documentation supersession (`AGENTS.md`, `START_HERE.md`, Path A line 81).
