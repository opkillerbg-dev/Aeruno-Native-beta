# Decisions that still need your approval (12 Dec 2026)
**Nothing below is approved.** Answer each item YES, NO or CHANGE. Silence approves nothing (DEC-02). "Recommended" is an engineering view [I], not a decision. Exact wording of every correction: `PART3_INTEGRATION_PATCH_LIST.md` (PL-xx). Plan section 23.4 lists the GC items; §19 holds the register.

## A. Plan level
| ID | Item | Recommended [I] | If NO |
|---|---|---|---|
| A-01 | Approve v1.2 after your independent review. Approval **freezes** the plan (01 change-control rule); P12.10 becomes the Release 1 freeze note (GC-09, PL-33) | After B and C are answered | Plan stays a draft |
| A-02 | Confirm DEC-02: approving v1.2 approves no proposal and no default; wording that says "adopted unless objected" is removed (PL-12). Also confirm that `OWNER_DECISIONS_OVERRIDE_2026-11-22.md` line 39 is your D11 (PL-04) | YES | Defaults keep the silent-adoption wording; gate reports must still list them as undecided |
| A-03 | Apply only approved patches at final integration; mechanical PL-01–PL-11, PL-16, PL-19–PL-23, PL-34 need no answer | YES | You list which to hold |
| A-04 | Accept §19.2 (D11 recorded from the override file) and §19.6 (D4, D7, D10, D12, D13, D20, D21, D22 registered as OPEN; none decided) | YES | The register stays as the 7 Dec list, which omits them |
| A-05 | Ledger dispositions: see section C | see C | Rows stay Open and SG-R1C-04 cannot pass |

## B. Proposals that change an owner-controlled decision or an established contract
### B-01 Same-day cutoff (EP-01, with EP-02 late-entry action)
- **Exact proposal.** The final Legacy export and the commit happen on the same local date C. The cutoff instant is the start of C in the AT time zone. The attempt aborts if the date changes or more than 120 min (candidate) pass between export and commit. No cross-midnight transfer is offered. You pick a morning with no Legacy activity before exporting. Native rows dated before C are allowed only through a flagged "late entry" action (7.3, ATR-14, ATX-06, ATX-06a).
- **Status today.** Engineering proposal. Written as a MUST in the draft, and listed as "adopted unless objected" in the 7 Dec list. Part 3 removes the adoption (DEC-02). **Not approved.**
- **If YES.** Tags become [O]; GC-08 aligns `T-STP-D17`; invariants INV-1–INV-4 stand.
- **If NO.** INV-1–INV-4, ATC-12, `T-ATX-02/07`, `T-STP-D17..D19`, §7.3 and the PAT procedure need a different design. The only named alternative is OD-06 option (c) (a composite day: Legacy part plus Native part), which breaks the one-source-per-day rule (STP-05) and is not designed.
- **Recommended.** YES. **Needed before P1.13.**
### B-02 Signing path (OD-02) and GC-05
- **Choose:** A (offline key, two encrypted copies, approval-gated Environment, Zone 4); B (sign on your computer); C (key generated in CI: not recommended); D (reuse Legacy key: rejected).
- **If B:** accept the exact procedure in PL-18 (unsigned artifact from Zone 3 → you sign with pinned `apksigner` → verify digest → signing record). **Consequence:** no GitHub approval gate, so only your review of the BUILD-AFFECTING list stops a bad ZIP-derived build being signed; each release needs your computer (availability unknown, U-ID-3).
- **If A:** no change; Environments must pass `T-CI-ENV-01..03` (U-CI-2). If they fail you choose B then.
- **Recommended.** A, with B as the recorded fallback. **Needed before P4.8** (G-ID, G-KEY).
### B-03 `armed_at_utc` meaning and DL-16 (GC-07, PL-31)
- **Proposal.** `armed_at_utc` = the start of the current unbroken period in which this install observed Health Connect `READ_STEPS` granted with a successful read; stored device-locally (new key DL-16); the STAGE probe time is a separate field. A late observation only enlarges the uncovered interval.
- **If NO.** Either the literal text stands (every AT day `partial`, OD-06 option (a) unreachable) or the ambiguity stays.
- **Recommended.** YES. **Needed before P1.12 closes.**
### B-04 Gate and dependency corrections (each answered separately)
| GC | What changes | Recommended | If NO |
|---|---|---|---|
| GC-01 | PAT.0 needs P10a.5 + candidate date, not G-AT; G-AT recorded last | YES | SG-AT cannot pass as written (waiver only) |
| GC-02 | P7.9/P7.10 close without `D17..D19`; those move to P10a.11 | YES | P7t↔P10a-core cycle stays |
| GC-04 | P9.12 refusal gate closes at SG-BETA; OD-12 due at SG-AT-05 | YES | OD-12 due before SG-BETA |
| GC-08 | `T-STP-D17` rewritten for the same-day rule | YES if B-01 YES | keep text; alternative design needed |
| GC-11 | `T-MIG-03` in P1.9, before P3.11 | YES | R-SHAPE open at identity freeze |
| GC-12 | P0.8 owns the count script (§23.8) | YES | QA-12 has no owner |
| GC-14 | SG-NB-07 "awaiting feature" state | YES | gate cannot pass honestly |
| GC-15 | P12.7 also needs P11 decisions | YES | ledger may close early |
| GC-17 | SG-PRE-01 lists P0.7 (or your waiver, D4) | YES | wording mismatch stays |
Mechanical, no answer needed: GC-03, GC-06, GC-10 (task owners for share image, refresh rate, motion; no new task ID), GC-13 (follows A-02).
### B-05 Other engineering proposals (EP)
EP-03 rehearsal in a separate store on the production build (alternatives R-B, R-C in ATX-04a; you choose); EP-04 backup validity contract, durable GPS spool, post-commit task machine; EP-05 thresholds (boot read 150 ms, import 60 s, payload 1/2 MB, snapshots 7 daily + 4 weekly, 200 MB or 3×, barrier 5 s, `pre_restore` 7 d, dead interval 120 min, arming lead 24 h, `spool_sync_s` 2 s, T1 10 s, pairing 5 min/20%); EP-06 `steps.source_preference` default `auto`; EP-09 data-format proposals (raw preservation, Layer B as logical payload, NDJSON, UUIDv5 IDs with tombstones). Recommended: YES to each, answered at the phase shown in §19.5.

## C. Ledger dispositions (EP-07). All are proposals; none approved
| Item | Rows | Proposal | Recommended |
|---|---|---|---|
| C-01 | 23 rows R1: L1–L8, L10, L12–L16, L19, L20, L22, L23, L25, L28 (settings, FX), L32–L34 (L2 readiness: confirm wanted; L12: per G-USE) | Build for Release 1 | YES |
| C-02 | LATER: L9 hands-free, L11 online library, L17 body map, L18 weekly card, L24 widgets, L27 weather, L29 help | Defer after Release 1 unless G-USE says used | YES per row |
| C-03 | LATER: **L21 file sync** (P11.9 says "DROP proposed") | Defer or drop; D26 replaces the function | your choice |
| C-04 | DROP?: L26 app icon picker (V11 K said LATER, Appendix 3 DROP?) | Drop | YES |
| C-05 | DROP?: L30 loading gate (platform splash), L31 offline/PWA (native is offline) | Drop | YES per row |
| C-06 | L28 sub-parts: Glass studio and skins | Drop (separate record per sub-part) | YES per sub-part |
Any answer other than "build" changes the generated counts (today 23 / 8 / 3) and is recorded with your date. G-DISP (70 K/UK/AL rows) and G-USE remain separate gates.

## D. Owner gates and open decisions (unchanged; latest safe points)
Before P3.11: EP-03, EP-04, EP-09. Before P0 closes: OD-07, OD-08, D4, D10. Before P4.8: G-ID/OD-01, G-KEY/OD-02, G-PRIV per channel. P7: OD-04, OD-05; after S2: OD-03. P4.5: D12. P6: D20, D21. P2b: D22. Before SG-AT: G-USE, G-DISP (with G-RECOV), OD-06, OD-09, OD-12 (or recorded deferral), G-AT (recorded last). P12: OD-10. SG-CUT: OD-11. After SG-R1C: D13, G-RET. Conditional: R-ATTR, D-D2D.

## E. Actions (not decisions)
RF1 redacted export; two key copies; S2/S3 device series; repository security settings (U-CI-4) and secret names (U-CI-5); an Android 13-or-lower device if you have one (OD-10).

**v1.2 is not marked frozen or approved.**
