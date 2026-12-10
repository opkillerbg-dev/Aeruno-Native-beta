# AERUNO Native — Master Development Plan v1.2 — PART 2 (sections 10–16)

**Status:** PART 2 OF 3. DRAFT FOR INTEGRATION. Not final, not frozen.
**Date:** 5 Dec 2026. **Continues:** sections 1–4 (`02_PARTIAL_MASTER_PLAN_v1.2_SECTIONS_1-4_ONLY.md`) and Part 1 (sections 5–9, delivered 4 Dec 2026, unchanged). **Covers:** 10 Identity and signing · 11 Security, CI and the update ZIP · 12 GPS and steps · 13 Quality assurance · 14 Dependency graph and critical path · 15 Phases and tasks (P0–P12, with P10a and P10b) · 16 Stages and gates.
**Documentation only.** Nothing in the repository, the application, Gradle, the manifest, CI or Legacy was modified, built, zipped or committed to produce this file.

---

## Part 2 conventions (moves to Appendix A at integration)

**Evidence tags** as in the v1.2 header: [V] verified in a named file · [S] actually run, with what was run · [D] documented by an authoritative source, URL and date checked · [O] explicit owner decision · [I] engineering recommendation or inference · [U] unknown or untested, with the test that settles it. A test that exists but has not run is never [S].

**Decision-status tags (added in Part 2, because owner-approved items and proposals must not blur).**

| Tag | Meaning |
|---|---|
| **[O]** | Owner-approved decision already in V12P section 2, or an owner instruction in the prompt |
| **[OR]** | Owner-requested requirement received on 4 Dec 2026 (step tracking). It fixes the direction. It does not approve the engineering detail that implements it |
| **[I]** | Engineering proposal. Not approved. Changes only on owner or evidence input |
| **[OPEN]** | Outstanding owner decision. Part 2 recommends but never resolves it (list in this front matter and in section 19, Part 3) |

**Path abbreviations.** `LEG` = `AERUNO_HANDOFF/legacy-reference/`. `V11` = `01_MASTER_PLAN_v1.1.md` (unchanged). `V12P` = v1.2 sections 1–4. `P1` = Part 1 (sections 5–9).

**Identifier families.**

| Family | Meaning |
|---|---|
| IDN-nn, CI-nn, GPS-nn, STP-nn, QA-nn | Normative requirements (MUST, SHOULD) for identity, CI and security, GPS, steps, QA |
| T-IDN, T-CI, T-GPS, T-STP-Unn, T-STP-Dnn | Proposed tests. **T-STP-U** = software test with fakes (CI). **T-STP-D** = device protocol. All proposed; none has run |
| S2, S2h, S2r, S3, S4, S5, S1, S-CI-ENV | Spikes (section 14). Part 1 spikes (S-BOOT, S-TRIG, S-VAC, S-RECOV, S-REAL, S-QUOTA) are scheduled in section 15 |
| OD-nn | Open owner decisions raised or touched by Part 2 (below) |
| P0.n … P12.n, P10a.n, P10b.n, PAT.n | Phase tasks (section 15). Task IDs are stable |
| SG-PRE, SG-BETA, SG-AT, SG-NB, SG-R1C, SG-CUT, SG-RET | Stage gates (section 16) |

Stage gates (SG-) are sets of measurable conditions. Owner gates (G-ID, G-KEY, G-PRIV, G-USE, G-DISP, G-AT, G-RET) and open decisions (OD-) are decisions only the owner can make. G-RECOV is a sub-decision of G-DISP (Part 1, A2).

---

## Resume record: what was found and what is complete

**Found on resume (5 Dec 2026) [S: `ls`, `find`, `grep` run in the workspace].**
- `part2/` held only `notes.md` (research notes and design decisions, 2,040 words). **No section file for sections 10–16 existed.** Completion of sections 10–16 at resume: 0 of 7.
- Part 1 is saved and unchanged: `AERUNO_Native_Master_Development_Plan_v1.2_PART1_sections_5-9.md` (16,299 words) in the outputs folder.
- The two uploads are unchanged: `AERUNO_Native_Planning_Handoff_Pack.zip`, `Aeruno-Native-beta-main__13_.zip`.
- **The independent audit by Claude Account 2 is not present** in the uploads, the outputs, the workspace, the extracted handoff pack or the repository snapshot. A search for file names containing "audit" and for the strings "Account 2" and "independent audit" found nothing [S]. Part 2 therefore **cannot** be cross-checked against that audit's content. The cross-check below uses the meanings of D1, D3, D5 and D6 in V11 Appendix 1 and V12P sections 2 and 3, and says so. If the audit uses its own numbering, the owner must supply it; until then every "audit position" cell reads "not provided".

The completion status of each section is recorded in the assembly report at the end of this file (section "Part 2 completion report").

---

## Cross-check against D1, D3, D5 and D6

**What the IDs mean here [V].** D1 production app ID, signing custody, repository, distribution (V11 Appendix 1 C; reframed by the owner as D1/D19, V12P section 2). D3 `allowBackup` and extraction rules (V11 Appendix 1 C; V12P conflict 2). D5 closed-day semantics (settled by O7, V12P section 2; E12). D6 steps approach, "evidence from S2 decides" (V11 Appendix 1 C and F14).

| ID | Status of the decision | What the step-tracking design touches | Result | Audit position |
|---|---|---|---|---|
| **D1** | **[O]** for the principle: the first real-data build uses the final production ID and a stable production key. **[OPEN]** for the package name (G-ID), key custody (G-KEY), distribution | Health Connect grants, the sensor baseline and Recording API subscriptions are all per application ID. A grant made to a debug or spike ID does not carry to the production ID. Step arming for AT must therefore happen on the production-ID build. Distribution outside Google Play is [U] for Health Connect grants (T-STP-D01) | No conflict. Adds a dependency: arm steps only on the production-ID build (STP-18). D1 is not resolved by Part 2 | not provided |
| **D3** | v1.1 recommendation (no cloud restore) is **superseded** by **[O]** D26 (both backup layers). **[OPEN]**: the Layer B design in P1 section 9.5 (logical payload) is an engineering proposal [I], not an approved decision | The Layer B payload carries `steps_day` totals, which are health data. Sensor baselines and Health Connect state are device-local and excluded (P1 DL-06, DL-13) | No conflict. Raises OD-09: the owner should confirm that daily step totals may travel in Android Auto Backup | not provided |
| **D5** | **[O]** settled (O7, E12). Part 2 does not reopen it | Day status depends on ticks, rest and closed flags only. No step value is an input to `DayStatusResolver` | No conflict by construction. `T-STP-U20` asserts that no step value reaches the day-status resolver | not provided |
| **D6** | **[OPEN]**. V11 rule: "no background-attribution architecture is chosen before S2 evidence" | The owner's 4 Dec requirement **[OR]** names Health Connect as the preferred source. That fixes the primary direction. It does **not** choose the fallback for Android 13 and lower, nor for devices where Health Connect is unavailable or denied | D6 is split: **D6-primary** (Health Connect preferred) is directed by [OR]. **D6-fallback** stays [OPEN] and evidence-gated (OD-03). **Premise correction:** V11 option C ("snapshots") assumed the step counter keeps counting while no app listens. Current Android documentation says the sensor "should only count steps while the sensor listener is registered" [D, section 12.2.3]. Option C is therefore unverified and is not pre-selected | not provided |

---

## Open owner decisions raised or touched by Part 2

Part 2 gives a recommendation for each. **None is resolved here.** Each carries into section 19 (Part 3).

| ID | Decision | Part 2 recommendation [I] | Needed by |
|---|---|---|---|
| OD-01 | Production application ID (G-ID, D1) | Decide before P4.8. Choose a stable reverse-DNS ID the owner controls; never the Legacy IDs; avoid `nativeprototype` | before P4.8 |
| OD-02 | Signing-key custody (G-KEY, D1/D19) | Offline-generated key, two encrypted offline copies, CI signing only in an approval-gated environment (section 10.3) | before P4.8 |
| OD-03 | Step fallback source for Android 13 and lower, and for Health Connect unavailable or denied (D6-fallback). Includes whether the Recording API on mobile, which depends on Google Play services, is acceptable | Decide after spike S2 on the owner phone. Implement Health Connect first; do not build a fallback until S2 or S2r evidence exists | after S2 |
| OD-04 | How steps are labelled when Health Connect totals include other apps and devices ("phone and connected apps") and how they are presented if hardware limits apply (D6, V11 F8) | Label the source on Today and in history detail | P7.7 |
| OD-05 | Whether to request Health Connect background read, so the goal-reached alert can fire while the app is closed | Do not request at first (least privilege). Foreground refresh only. Revisit after P7 | P7.3 |
| OD-06 | The step gap between the final Legacy export and the cutoff (section 12.2.11) | Accept that steps in that gap are not counted, show it in the AT wizard, allow a manual correction | before SG-AT |
| OD-07 | Whether the new apply workflow supports `DELETE.txt` (D18 detail), within protected paths | Yes, bytes-only, with the protected-path list in 11.4 | P0.4 |
| OD-08 | Use of a GitHub Environment with required reviewers for signing | Yes, once T-CI-ENV-01 passes on this repository | P0.9 |
| OD-09 | Daily step totals inside the Layer B payload (D3, D26 detail) | Allow, with the privacy note in 12.2.9 | before SG-AT |
| OD-10 | Support level for Android 12 and 13 (minSdk 31, D8) | "Supported, device-unverified" unless an Android 13 or lower device is available | P12 |
| OD-11 | Length of the observation period before cutover acceptance and retirement (D25 requires one but gives no length) | At least 14 consecutive days of Native-only use. A period, not a quota of workouts (QA-01) | SG-CUT |

---

## Owner-requested step requirements [OR] and where they are met

| # | Requirement received 4 Dec 2026 | Section |
|---|---|---|
| R1 | Health Connect as preferred source of daily step totals; use `aggregate()`, not hand-summed records; on-device tracking on compatible Android 14+ devices; investigate the Android 13 and lower fallback including the Android Recording API; no deprecated Google Fit APIs; inspect the existing implementation first; one source of truth, never add overlapping sensor and Health Connect totals; offline-first with graceful denial, revocation, unavailable Health Connect and missing data | 12.2 |
| R2 | Step accuracy tests: normal walking, phone movement without walking, screen-off, background, restart, permission changes, duplicate sources, daily reset and time zone; no promise of perfect accuracy; known sensor limitations documented | 12.2.13 and 13.3 |
| R3 | Migration and AT: how existing step history and baselines are preserved; no conflict with D24 | 12.2.11 |
| R4 | Dependencies, permissions, privacy, phases, acceptance criteria, failure handling; device-dependent items marked unverified | 12.2.5 to 12.2.14, 15 (P7), 16 |

---

## 10. Identity and signing

**Objective.** Fix the application identity and signing identity so that the first build that holds real data can be updated in place for the life of the product. **Why.** Android ties installed data to the application ID and the signing certificate. Changing either later means uninstall and data loss, or a new data silo. D1 and D19 were reframed by the owner (V12P section 2). **Unblocks.** Production-ID rehearsals (SG-BETA), the Authority Transfer identity check (P1 ATC-01), Health Connect and sensor arming (section 12), the release pipeline (11.5). **Needed by.** The package name (G-ID, OD-01) and key custody (G-KEY, OD-02) before P4.8; neither is resolved here.

### 10.1 Requirements

| ID | Requirement | Status |
|---|---|---|
| IDN-01 | The first build that holds real data uses the final production application ID and a stable production signing key. No `.beta` ID for the authoritative data build | [O] |
| IDN-02 | Debug and spike builds may use separate IDs and disposable data | [O] |
| IDN-03 | The package name and offline key custody are owner gates before the first real-data build (G-ID, G-KEY) | [O] |
| IDN-04 | Native never uses a Legacy application ID, and never touches Legacy data, before retirement is approved. The Legacy ID itself is unresolved: `com.arya.fit3` in the Legacy docs, `com.arya.fit` in `LEG/capacitor.config.json` [V] (P1 A5). Settled on the owner phone with `adb shell pm list packages` | [O], A5 [U] |
| IDN-05 | Build types: `debug` gives `<PROD>.debug`, `spike` gives `<PROD>.spike`, `release` gives `<PROD>`. Until OD-01 is decided, `debug` keeps `com.aeruno.nativeprototype` [V `app/build.gradle.kts`, `build.yml`] so nothing churns before the decision | [I] |
| IDN-06 | The code package (`namespace`) and the `applicationId` are independent, so choosing the production ID does not require moving source files. The Gradle behaviour is confirmed by the first build with the new ID | [I], [U] until P0.4 |
| IDN-07 | No key, keystore, passphrase or token is committed, logged or exposed to a job that runs untrusted code (CI-02, 11.5). The existing key-file guard stays | [I] |
| IDN-08 | The expected production certificate SHA-256 is public data. It is recorded in `docs/IDENTITY.md` (proposed) and in a build constant `PRODUCTION_CERT_SHA256` | [I] |
| IDN-09 | `AT_ALLOWED` is true only in `release` builds. ATC-01 compares the installed signing certificate with `PRODUCTION_CERT_SHA256` through `PackageManager` signing info | [I], P1 ATR-03 |
| IDN-10 | A production-ID build signed with any other key must never be installed on the owner's phone. If one is, the data is disposable (PRE_AT) and the app is uninstalled before AT | [I] |
| IDN-11 | Health Connect permissions, Recording API subscriptions and sensor baselines belong to one application ID. Rehearsal on a `.debug` build does not arm the production build (STP-18) | [I], section 12 |

### 10.2 Application ID by build type [I]

| Build | Application ID | Key | Data | Used for |
|---|---|---|---|---|
| prototype today | `com.aeruno.nativeprototype` [V] | fresh debug key every CI build [V `build.yml`] | none kept | current N02–N04 tests |
| `debug` | `<PROD>.debug` after OD-01 | debug key | disposable | feature work, CI |
| `spike` | `<PROD>.spike` | debug key | disposable | spikes S1–S3, S2h, S2r (section 14) |
| `release` | `<PROD>` | production key | PRE_AT rehearsal, then real after AT | SG-BETA onwards |

### 10.3 Key custody options (OD-02) [OPEN]

| Option | How | Strength | Weakness | Part 2 view |
|---|---|---|---|---|
| A | Key generated offline, two encrypted offline copies, base64 held as a secret in a GitHub Environment with required reviewers; signing job separate from the build job (11.5) | Key never in untrusted CI; approval before every signature | Depends on Environments for this repository (T-CI-ENV-01); needs a computer once to generate the key | **Recommended** [I] |
| B | Sign locally on the owner's computer | Key never leaves the owner | Needs a computer for every release; the owner's computer availability is [U] (V11 asked) | Acceptable fallback |
| C | Generate the key inside CI | No computer needed | The key exists only in CI | Not recommended |
| D | Reuse the Legacy key | In-place update from Legacy | V11 records the Legacy key as a fixed debug keystore [V V11 H3]; the Legacy ID is also never reused [O]. No key file was found in the uploaded snapshot [S: scan, P1 front matter] | Rejected |

Whatever option is chosen: at least two independent encrypted offline copies, the passphrase kept apart from the keystore, and a written recovery note. Losing the key means a new ID and a restore from a Layer A export (P1 section 9). APK signature rotation with a lineage may soften that; it is [U] and is not relied on.

### 10.4 Choosing the production ID (OD-01) [OPEN]

Criteria, not a choice: stable reverse-DNS name the owner controls; short; never `com.arya.fit3` or `com.arya.fit`; not containing `prototype` or `beta`; no later rename. The decision is needed before P4.8 and before any real import.

### 10.5 Tests, device checks, acceptance

| ID | Test (proposed, none run) | Pass condition |
|---|---|---|
| T-IDN-01 | `aapt2 dump badging` per build type in CI | package equals the table in 10.2 for each type |
| T-IDN-02 | `apksigner verify --print-certs` on the release APK | certificate SHA-256 equals `PRODUCTION_CERT_SHA256` |
| T-IDN-03 | Unit: identity guard | false for `debug` and `spike`; true only for a `release` build with the matching certificate |
| T-IDN-04 | Device: install the release APK over a debug-signed build with the same ID | install is refused (documents the uninstall requirement) |
| T-IDN-05 | Device: the in-app certificate check on the production build | digest equals the constant |

**Owner device check (SG-BETA).** Install the release APK; open Me, Data, Authority; confirm "identity: production" and the certificate digest. **Acceptance (measurable).** T-IDN-01 to T-IDN-05 pass; OD-01 and OD-02 recorded in the decision log before P4.8; two verified offline key copies exist (owner attestation). **Evidence.** CI run URLs, the digest, the owner's record. **Risks.** Key loss; ID chosen too early or too late; GitHub Environment unavailable (then option B). **Rollback.** Before real data exists the ID can change freely; after AT it cannot without a new data silo (P1 section 9 restore path).

---

## 11. Security, CI and the update ZIP

**Objective.** Keep the proven update-ZIP workflow while making sure that no untrusted content can run with write access or signing secrets. **Why.** The update ZIP is produced by an assistant session and uploaded by the owner. Its contents, including Gradle scripts, are code that nobody has reviewed. The owner's principles (D17/D18 as reframed in V12P section 2) are: separate the read-only preflight from the privileged apply, run no untrusted code with write or signing privileges, keep `.github/workflows/` outside normal ZIP restores. **Unblocks.** Safe use of ZIP updates through the whole roadmap, and the release signing path. **Needed by.** The split pipeline in P0.4; the Environment check in P0.9; the signing path before P4.8.

### 11.1 Requirements

| ID | Requirement | Status |
|---|---|---|
| CI-01 | A read-only preflight is separate from the privileged apply stage | [O] |
| CI-02 | No script or build file from an uploaded ZIP runs in a job that has write access or signing secrets | [O] |
| CI-03 | Changes to `.github/workflows/` stay outside normal ZIP restores by default | [O] |
| CI-04 | The update-ZIP workflow is preserved where it remains safe | [O] D15 |
| CI-05 | Four trust zones (11.2) | [I] |
| CI-06 | The apply job copies bytes only: exactly the files listed in the preflight manifest, each checked against its SHA-256. It executes nothing from the ZIP | [I] |
| CI-07 | The scripts that guard the pipeline (`.github/**`, `tools/update/**`) are not changeable through a ZIP, so the guard cannot be removed by the thing it guards | [I] |
| CI-08 | ZIP caps: at most 2,000 files and 50 MB expanded; no symlinks, absolute paths, `..`, backslashes, NUL, case-folding collisions or device files | [I] |
| CI-09 | Release signing is two jobs. The build job has no secrets and produces an unsigned APK. The signing job references the approval-gated environment, never checks out repository code, never runs Gradle, and signs the artifact with pinned build-tools | [I] |
| CI-10 | Every workflow sets `permissions: {}` at the top and grants per job; third-party actions are pinned by commit SHA; `persist-credentials: false` on checkouts; no `pull_request_target`; no self-hosted runners | [I] |
| CI-11 | A `deprecated-fit-guard` job fails the build if a deprecated Google Fit API appears (12.2.4) | [OR] direction, [I] mechanism |
| CI-12 | Dependency versions are pinned in `gradle/libs.versions.toml` and reviewed by hand. The exact stable version of the Health Connect client library is chosen at P0 (1.1.0 is stable [D]; newer stable [U]) | [I] |
| CI-13 | The key-file guard stays. Secret scanning and push protection are used if the repository offers them (availability [U]). `AGENTS.md` is corrected in P0.6 (V12P conflict 8) | [I] |
| CI-14 | Native does not rely on the secret `ARYA_PAT`; whether it exists in this repository is [U] | [I] |
| CI-15 | `build.yml` gains per-build-type ID assertions and the jobs `unit`, `export-completeness`, `oracle-diff` (P1) and, optionally, `connected` | [I] |
| CI-16 | A failed preflight leaves `update.zip` in place with a report. A failed apply leaves the repository unchanged. A concurrency group prevents two applies at once | [I] |

### 11.2 Trust zones and flow [I]

```
Zone 0  update.zip  (untrusted: written by an assistant, uploaded by the owner)
   |  push touching update.zip
   v
Zone 1  PREFLIGHT   contents: read, no secrets, no write token
   |  - unpack to a temp folder, validate paths, caps, deny-list, protected paths
   |  - overlay on a checkout and run unit tests and lint (untrusted code runs HERE only)
   |  - emit manifest (path + SHA-256 of every file) and the zip as an artifact
   v  (needs: preflight success)
Zone 2  APPLY       contents: write, actions: write, no secrets
   |  - uses the TRUSTED script from the pushed commit (zip not yet applied)
   |  - copies manifest files only after re-checking SHA-256; executes nothing
   |  - commits [skip ci], removes update.zip, dispatches build.yml
   v
Zone 3  BUILD       contents: read, no secrets; assembleDebug / release-unsigned, tests
   v  (release only, owner approval)
Zone 4  SIGN        environment: production-signing (required reviewer); secrets present
                    no repo code, no Gradle; apksigner + digest check on the Zone 3 artifact
```

**Current pipeline [V, re-read 3 Dec 2026, P1 front matter and V12P section 3].** One job holds `contents: write` and `actions: write`, extracts bytes with Python and runs no Gradle (so the present apply job is already bytes-only). There is no preflight, no tests before commit, no deletion support, no ID assertion beyond `com.aeruno.nativeprototype`. `delete-files.yml` is a separate manual workflow with protected paths. `.github/` files in a ZIP are skipped with a warning.

### 11.3 What changes from v1.1 [I]

| v1.1 | v1.2 | Why |
|---|---|---|
| D17: run tests inside the privileged apply job | Tests run in the read-only preflight (Zone 1) | Untrusted code never meets the write token |
| D18: `.github/` files by ZIP using a PAT | `.github/workflows/` by manual paste in the GitHub editor; no PAT in Native | The built-in token cannot change workflow files [V both workflows]; a PAT in a ZIP-driven job is a privileged path for untrusted content |
| Signing: "stable beta key as a secret" | Zone 4, approval-gated, no repo code | A build script in the repository could otherwise read the key |

### 11.4 Update ZIP rules [I]

- **Layout.** Repo-relative paths, no enclosing folder (unchanged, V11 B11).
- **Protected paths** (a ZIP may not add, change or delete them): `.github/**`, `tools/update/**`, `AERUNO_HANDOFF/legacy-reference/**` (the golden-test oracle, D25), any key-like file (existing deny-list: `.jks .keystore .p12 .pfx .pem keystore.properties local.properties google-services.json .env`). `docs/log/**` may receive new files but existing entries are never changed or deleted.
- **Deletion (OD-07 [OPEN]).** If approved, `DELETE.txt` (one repo path per line) is validated in Zone 1 and executed in Zone 2 with the same protected-path list. Needed, for example, to move N02–N04 out of `app/src/main` (P2a.7). A deletion that touches `app/`, `domain/` or `gradle/` requires the preflight report to show a green build of the result.
- **Workflow changes.** The owner pastes a changed workflow by hand. An optional later workflow that applies `.github/` changes under Environment approval is not part of v1.2.
- **ZIP generator.** None exists in either repository and the owner's generator was not supplied [V search, V11 B11], so ZIP creation rules are enforced by Zone 1, not assumed.

### 11.5 Release signing path [I]

1. **Zone 3** builds the unsigned, zip-aligned APK from the approved commit and uploads it as an artifact. No secrets.
2. **Zone 4** (`release.yml`, proposed) runs only on manual dispatch from `main`. It references the environment `production-signing`; a reviewer approves; only then are the secrets available. It downloads the artifact, signs it with `apksigner` from pinned build-tools, verifies the certificate SHA-256 against `PRODUCTION_CERT_SHA256`, verifies the repository is public (11.6), and uploads the signed APK.
3. The job never runs `./gradlew` and never executes anything from the checkout.

### 11.6 GitHub Environments: what is verified and what is not

**Documented [D, fetched 4 Dec 2026].** Environments, environment secrets and deployment protection rules are available in public repositories on all current GitHub plans; on Free, Pro and Team plans required reviewers exist only for public repositories; up to six reviewers; a job cannot read environment secrets until a required reviewer approves it; a "prevent self-review" option exists; converting a repository from public to private makes protection rules and environment secrets ignored; self-hosted runners are not isolated (`https://docs.github.com/en/actions/how-tos/deploy/configure-and-manage-deployments/manage-environments`, `https://docs.github.com/actions/reference/deployments-and-environments`). This confirms the claim in V12P section 3 at the level of GitHub's documentation.

**Not verified for this repository [U].** Whether this repository is public today (V12P says `build.yml` and the apply message state it is, [V]), which plan the owner's account is on, and whether the Environment actually pauses a job. **Do not assume.** Tests:

| ID | Test (proposed, none run) | Pass condition |
|---|---|---|
| T-CI-ENV-01 | Create environment `production-signing` with the owner as required reviewer; dispatch a no-op workflow that references it | the job waits for approval and does not start before it |
| T-CI-ENV-02 | A second workflow that does not reference the environment tries to read a test secret stored in it | the secret is empty |
| T-CI-ENV-03 | Query the repository's visibility in the signing job (`gh api repos/<owner>/<repo>`) and fail when it is private | job fails on a private repository |

Notes. With a single owner, leave "prevent self-review" **off**, or the owner could never approve their own run [I]. If the repository ever becomes private on a plan without Environments, protection and secrets are ignored [D], so the signing job refuses to run (T-CI-ENV-03). If T-CI-ENV-01 fails, key custody falls back to option B (10.3).

### 11.7 Tests, device checks, acceptance

| ID | Test (proposed, none run) | Pass condition |
|---|---|---|
| T-CI-01 | Preflight against crafted ZIPs: `..`, absolute path, backslash, symlink, oversized, 2,001 files, protected path, key-like name, `.github/` entry | each rejected with a reason; none applied |
| T-CI-02 | Preflight with a ZIP whose test fails | apply does not run; `update.zip` stays; report shown |
| T-CI-03 | Apply with a manifest hash that does not match the file | apply aborts; repository unchanged |
| T-CI-04 | Apply never executes ZIP content: a ZIP containing a script and a changed `build.gradle.kts` | the script does not run in Zone 2; the Gradle change is exercised only in Zone 1 and Zone 3 |
| T-CI-05 | Concurrent pushes of `update.zip` | one apply at a time |
| T-CI-06 | `deprecated-fit-guard` on a file that references a banned API | job fails |
| T-CI-07 | Zone 4 dry run with a test key | signs the artifact; refuses an artifact built by a different commit |
| T-CI-08 | Permission audit script over the final workflow files (`tools/ci/job_permissions_check.py`) | fails if any job that runs ZIP-derived code has `contents: write`, `actions: write` or a secret |

**Acceptance (measurable).** T-CI-01 to T-CI-07 and T-CI-ENV-01 to T-CI-ENV-03 recorded. No job that runs ZIP-derived code has `contents: write`, `actions: write` or any secret (checked by reading the final workflow files, `T-CI-08`). **Evidence.** Run URLs; the final workflow files; the owner's record of OD-07 and OD-08. **Risks.** Longer apply time (preflight builds); the guard scripts themselves need review because they are protected from ZIP change; an Environment-less fallback (option B) slows releases. **Rollback.** The old single-job `apply-update.yml` is kept in `docs/log/` as a restorable paste for the owner.

---

## 12. GPS and steps

**Objective.** Define how runs are recorded and recovered (12.1) and how daily steps are measured and stored (12.2), inside the approved architecture: Room is the source of truth (D23), one global Authority Transfer (D24), Native is offline-first. **Why.** Both features run in the background, depend on the device, and are where data is most easily lost or counted twice. **Unblocks.** P6 and P7, the AT step arming (12.2.11), widgets later. **Needed by.** S3 and S2 results before P6 and P7 close; the step design before the first production-ID rehearsal.

### 12.1 GPS tracking and recovery

V11 F7 (the event-sourced run model, checkpoints, heartbeat watchdog) and F7a (interruption classes 1–10) are carried forward **unchanged** as engineering proposals [I]. V12P conflict 11 is resolved here: the v1.1 tolerance T2 mixed a time bound with a speed assumption, so it is replaced by four independent measures.

| ID | Requirement | Status |
|---|---|---|
| GPS-01 | A run uses a foreground service of type `location`, started only from visible UI, with persisted checkpoints (candidate interval 5 s, set after S3 measures write cost) | [I] (V11 F6, F7) |
| GPS-02 | The run is event-sourced (Start, Pause, Resume, AutoPause, AutoResume, Interrupt, ResumeAfterGap, SignalLoss, Finish, Discard). Duration is the sum of observed segments. A gap is shown as a gap | [I] (V11 F7) |
| GPS-03 | No distance across an interruption (classes 1–8 and 10). Signal loss while running (class 9) follows Legacy: after a gap over 25 s a straight-line bridge only if displacement is at least 3 m and implied speed at most 4.5 m/s; gaps are counted in the Legacy code [V `LEG/native/java/RunTrack.java`: `GAP_S = 25`, `GAP_MAX = 4.5`, displacement at least 3 m] and Native flags every bridge (V11 D21). A stricter rule is the owner's choice (D21) | [I]; D21 [OPEN] |
| GPS-04 | Route points live in `aeruno_routes.db`; their backup and export privacy follows P1 section 9.3 (G-PRIV) | [O] D23/D26, [I] detail |
| GPS-05 | Fine location and notifications are requested in context. Background location is not requested. Whether a restarted service can read location without it is [U] (S3) | [I] |
| GPS-06 | The recovery sheet offers Resume (new segment after an explicit gap, never silent), Save (finish at the last trusted time) and Discard (confirmed; hidden and kept 30 days, D20) | [I]; D20 [OPEN] |
| GPS-07 | The run records route points only from the platform location provider behind a `LocationSource` interface, with a fake GPX source for tests | [I] (V11 F14) |
| GPS-08 | Run recording is independent of the daily step source. A run in progress does not change `steps_day`, and step totals do not feed run distance | [I] |

**Four independent measures (candidates [I]; thresholds are proposals until S3 supplies data).**

| ID | Measures | Definition | Candidate threshold | Applies to |
|---|---|---|---|---|
| T1 | Loss window | Seconds of observed fixes lost on an abrupt termination | at most 10 s | classes 1–6, 8 |
| T2 | Distance exactness | Distance after a kill and recovery equals the distance computed over the persisted points of the same replay; no distance is invented or duplicated; the bridge distance across an unobserved gap is exactly 0 m. Independent of speed | difference at most 1 m | classes 1–8, 10 |
| T3 | Time accounting | Observed duration equals the sum of observed segments; the gap length is reported and never counted; segments order correctly across a reboot by wall time and boot count | error at most 1 s against replay timestamps | classes 1–8 |
| T4 | Persistence integrity | No duplicate, missing or out-of-order point after recovery; point count and checksum equal the persisted set; splits, best efforts and GPX derive only from persisted points | zero violations | all classes |

None of them applies to what happens while the app is not running, nor to the unobserved gap. No tolerance is claimed there.

**Tests (proposed, none run).** `T-GPS-01` filter, splits, best efforts and GPX equal the Legacy outputs on `LEG/tests/gps_sim.js` tracks (tolerance 1e-6, V11 P6). `T-GPS-02` T1: 20 random kills during a replayed GPX run. `T-GPS-03` T2. `T-GPS-04` T3 including a controlled reboot. `T-GPS-05` T4. `T-GPS-06` one recovery test per interruption class. **Device protocol:** V11 I2 (spike S3) is retained: kills, force-stop, swipe from recents, reboot, permission revoked, location toggled, battery saver, airplane mode, signal-loss injection (30 s and 120 s), storage-failure injection; tracks of 400 m, 5 km, urban canyon, 5 min stationary. **Acceptance (measurable).** The F7a table filled with observed behaviour; T1 to T4 met for the classes they apply to; a 30 min screen-off run without gaps on the owner phone; the recovery sheet works for every class. **Owner gate.** D20 and D21 stay [OPEN].

### 12.2 Step tracking

#### 12.2.1 What is owner-requested, what is proposed, what is open

| Element | Status |
|---|---|
| Health Connect is the preferred source of daily step totals | [OR] |
| Read totals with `aggregate()`, not manually summed records | [OR] |
| Support on-device step tracking on compatible Android 14+ devices | [OR] |
| Investigate the fallback for Android 13 and lower, including the Android Recording API | [OR] (investigation done in 12.2.3, 12.2.4 and 12.2.8) |
| Do not introduce deprecated Google Fit APIs | [OR] |
| Inspect the existing step implementation before proposing its replacement | [OR] (done in 12.2.2) |
| One source of truth; never add overlapping sensor and Health Connect totals | [OR] |
| Offline-first; graceful handling of denial, revocation, unavailable Health Connect, missing data | [OR] |
| Which fallback to build for Android 13 and lower, or when Health Connect is unavailable or denied | **[OPEN]** OD-03 (D6-fallback) |
| Every concrete rule below: one source per day, replace-not-add, finalisation window, no persisted origins, no writes to Health Connect, permission choices, data model, tests, thresholds | [I] |

#### 12.2.2 Inspection of the existing implementation [V]

**Native repository.** No step-tracking code. The only "steps" in the 10 Kotlin files are sample text (`8,420` and "STEPS") in the two test screens `ui/topblur/TopBlurTestScreen.kt` and `ui/specimen/TypeSpecimenScreen.kt` [V grep, 5 Dec 2026]. The manifest declares no permissions, services or receivers [V].

**Legacy** (`LEG/native/java/StepsPlugin.java`, 345 lines, read in full for the accounting and service parts) [V].

| # | What it does | Finding | Verdict for Native |
|---|---|---|---|
| 1 | Listens to `TYPE_STEP_COUNTER` in a health-type foreground service (`ServiceInfo.FOREGROUND_SERVICE_TYPE_HEALTH` on API 34 and up), `START_STICKY`, restarted by a boot and package-replaced receiver | Always-on service with a persistent low-importance notification; battery-optimisation prompt (`keepAlive`) | A service is needed only if fallback A is chosen (12.2.8). Not for the Health Connect primary |
| 2 | Registers with `SENSOR_DELAY_NORMAL` and a 30 s maximum report latency; flushes on screen-on | Readings can be up to 30 s late | Latency is measured in T-STP-D14 |
| 3 | `credit(raw)`: delta = raw − lastRaw; "raw < lastRaw means reboot, so delta = raw"; cap 30,000; first reading adds 0 | **Flaw by logic:** a reboot is missed when the new raw value is at or above the old `lastRaw`. Example: last 5,000, reboot, walk 6,000 steps, raw 6,000 credits 1,000. No boot count or `elapsedRealtime` is used | Replace with boot-count and elapsed-time detection. Regression test `T-STP-U03` |
| 4 | Day key from `SimpleDateFormat` in the device default zone at credit time | Steps are filed under the date on which the callback arrives, not when they were walked | Attribution rules in 12.2.7 (STP-11) |
| 5 | Totals in SharedPreferences `arya_steps`, key `d_yyyy-MM-dd`, plus `lastRaw`; pruned after about 400 days; widgets read the same file | One mutable store with no provenance | Replaced by `steps_day` in Room (P1 section 6) |
| 6 | Backup v2 carries only `prefs.ds` day totals (at most 500 days). `lastRaw` and the SharedPreferences file are not exported | The baseline is not portable (P1 AL03) | History imported; baseline not migrated (12.2.11) |
| 7 | Permissions: `ACTIVITY_RECOGNITION`, `POST_NOTIFICATIONS` | Matches the sensor fallback | Same, requested in context |
| 8 | No Health Connect or Google Fit code anywhere in the Legacy reference [S grep for `healthconnect`, `play-services-fitness`, `GoogleFit`, `gms.fitness`] | Legacy never writes steps to Health Connect | No Legacy-originated duplicate in Health Connect can exist |
| 9 | `RunService.java` also registers the step counter (line 230) | Run-time steps are a separate concern | Out of scope for the daily total (GPS-08) |

**Keep:** the idea of differencing a cumulative counter; the `ds` history; the goal-reached alert behaviour (P1 K08, K40). **Replace:** the always-on service as the primary path, credit-time attribution, value-comparison reboot detection, SharedPreferences storage.

#### 12.2.3 What the platform provides [D, fetched 4 and 5 Dec 2026]

- **Health Connect availability.** From Android 14 (API 34) it is part of the Android framework and cannot be uninstalled. On Android 13 and lower it is an app from Google Play (package `com.google.android.apps.healthdata`), and the client SDK needs a `<queries>` entry for it. It requires Android 9 or higher with Google Play services. `getSdkStatus` reports availability (`https://developer.android.com/health-and-fitness/health-connect/get-started`, `.../guides/health-connect/plan/availability`).
- **On-device steps.** With Android 14 and SDK extension version 20 or higher, Health Connect counts steps itself from `TYPE_STEP_COUNTER`. This is active only when at least one app on the device holds the `READ_STEPS` permission. Steps recorded before the June 2026 update are attributed to the package `android`; afterwards to a device-specific, app-scoped synthetic package name. An `aggregate` read that does not filter by origin includes on-device steps automatically (`https://developer.android.com/health-and-fitness/health-connect/features/steps`).
- **Aggregation.** `aggregate(AggregateRequest(metrics = setOf(StepsRecord.COUNT_TOTAL), timeRangeFilter = …))` returns a total that may be null when there is no data. `aggregateGroupByPeriod` and `aggregateGroupByDuration` return buckets; period buckets need `LocalDateTime` bounds, otherwise an `IllegalStateException` is thrown; bucket lists are sparse. For steps, the Aggregate API removes duplicates across apps by the user's app-priority list and keeps the data of the highest-priority app; only the user can change that list. Other data types are summed across apps (`https://developer.android.com/health-and-fitness/health-connect/aggregate-data.md.txt`).
- **Read limits.** By default an app can read data from up to 30 days before the first permission grant. `PERMISSION_READ_HEALTH_DATA_HISTORY` extends that. Deleting the app revokes permissions; a reinstall starts a new 30-day window. A background-read permission exists (`PERMISSION_READ_HEALTH_DATA_IN_BACKGROUND`, feature check `FEATURE_READ_HEALTH_DATA_IN_BACKGROUND`).
- **Library.** `androidx.health.connect:connect-client` 1.1.0 is stable (announced 3 Nov 2025; version 1.1.0 and later require `compileSdk` 36 and AGP 8.9.1 or higher). The repository baseline has `compileSdk` 36 and AGP 8.13.2 [V], so the requirement is met. Compatibility with Kotlin 2.3.0 is [U] (P0.2). A newer stable version than 1.1.0 is [U] until the releases page is read at P0.
- **Raw sensor.** `TYPE_STEP_COUNTER` reports steps since the last reboot. Android's own sensor guide states that "the step counter sensor should only count steps while the sensor listener is registered" and recommends a foreground service to keep it registered when the app is not in the foreground; some devices have no step counter; sensor events may be batched with a maximum report latency (`https://developer.android.com/health-and-fitness/guides/basic-fitness-app/read-step-count-data.md.txt`; batching: `https://source.android.com/docs/core/interaction/sensors/batching`). **Consequence:** the v1.1 option C ("snapshots, no service") assumed the counter keeps counting while no app listens. That assumption is not supported by this guide and stays [U] until S2-02 (8 hours idle) tests it on the target device.
- **Recording API on mobile.** See 12.2.4.

#### 12.2.4 Source families and the ban on deprecated Fit APIs [OR]

The words "Recording API" name two different things in Google's documentation:

| | Fit Recording API (`Fitness.getRecordingClient`, `RecordingClient`) | **Recording API on mobile** (`FitnessLocal.getLocalRecordingClient`, `LocalRecordingClient`, `LocalDataType.TYPE_STEP_COUNT_DELTA`) |
|---|---|---|
| Status | Part of the Google Fit APIs, **deprecated in 2026**; no new sign-ups since 1 May 2024 [D] | The stated replacement for the Fit Android API; launched with steps [D] |
| Rule here | **Forbidden** | A fallback **candidate only** (12.2.8), not enabled |
| Needs | Google account, scopes | `ACTIVITY_RECOGNITION`; Google Play services at a minimum version; accountless; data on device; only while subscribed; keeps up to 10 days [D] |

`https://developer.android.com/health-and-fitness/health-connect/migration/fit/faq.md.txt`, `https://developer.android.com/health-and-fitness/guides/health-connect/migrate/migration-guide.md.txt`, `https://developer.android.com/health-and-fitness/recording-api` (all [D], fetched 4 Dec 2026).

**Trap to guard.** The Recording API on mobile ships in the Maven artifact `com.google.android.gms:play-services-fitness` (21.2.0 in the guide [D]), the same artifact family that holds the deprecated Fit classes. So the rule is enforced in code, not by dependency name:

| ID | Requirement | Status |
|---|---|---|
| STP-01 | No Google Fit API is used: not `Fitness`, `HistoryClient`, `RecordingClient`, `SensorsClient`, `SessionsClient`, `ConfigClient`, `GoalsClient`, `BleClient`, the Fit REST API, or Google Sign-In for Fit scopes | [OR] |
| STP-02 | The CI job `deprecated-fit-guard` (CI-11) fails on any banned symbol, and fails on the `play-services-fitness` dependency unless the owner's approval of OD-03 is recorded in `docs/log/` | [I] |
| STP-03 | The only `play-services-fitness` classes ever allowed are `FitnessLocal`, `LocalRecordingClient` and the `Local*` data types, and only after OD-03 | [I] |

#### 12.2.5 Permissions, manifest and dependencies [I unless marked]

| Item | Needed when | Note |
|---|---|---|
| `android.permission.health.READ_STEPS` | Health Connect primary | Granted on the Health Connect permission screen; requested in context from Me and onboarding |
| `<queries><package android:name="com.google.android.apps.healthdata"/></queries>` | Android 13 and lower detection | [D] |
| Privacy-rationale activity for `androidx.health.ACTION_SHOW_PERMISSIONS_RATIONALE`, plus an `activity-alias` for `android.intent.action.VIEW_PERMISSION_USAGE` (category `android.intent.category.HEALTH_PERMISSIONS`, permission `android.permission.START_VIEW_PERMISSION_USAGE`) on Android 14 and up | Health Connect primary | The permission screen links to it [D] |
| `android.permission.health.READ_HEALTH_DATA_IN_BACKGROUND` | **Only if OD-05 is decided yes** | Foreground reads suffice otherwise. Feature-checked at runtime [D] |
| `android.permission.health.READ_HEALTH_DATA_HISTORY` | **Not requested** | The default 30-day window covers every day Native owns after the cutoff; earlier history comes from Legacy |
| `android.permission.ACTIVITY_RECOGNITION` | Sensor or Recording API fallback only | Runtime, requested in context |
| `android.permission.POST_NOTIFICATIONS` | Goal-reached alert (P1 K08) | Existing plan |
| `FOREGROUND_SERVICE`, `FOREGROUND_SERVICE_HEALTH`, `RECEIVE_BOOT_COMPLETED` | **Only if fallback A is chosen** | Requirements verified when that decision is made [U] |
| Library `androidx.health.connect:connect-client` (pinned 1.1.0 or a newer stable) | Always | Needs `compileSdk` 36 and AGP 8.9.1 or higher [D] |
| Library `com.google.android.gms:play-services-fitness` 21.2.0 | **Only if OD-03 accepts the Recording API on mobile** | Adds a Google Play services dependency [D] |

**No `WRITE_STEPS`.** AERUNO never writes steps to Health Connect (STP-09). **Distribution.** The Health Connect declaration in the Play Console applies to apps published on Google Play. AERUNO is installed from CI builds, so whether a sideloaded build can obtain the `READ_STEPS` grant is [U] and is the first device test (`T-STP-D01`).

#### 12.2.6 Architecture and source policy [I]

| Component | Lives in | Responsibility |
|---|---|---|
| `StepSource` port | `:domain` `steps/` | `availability()`, `read(day: LocalDate, zone: ZoneId, now: Instant): StepRead` where `StepRead` is `Total(n)`, `NoData`, or `Unavailable(reason)`. No Android types |
| `StepSourcePolicy` | `:domain` | Pure function from device state and preference to the source for one day (below) |
| `StepDayWriter` rules | `:domain` | Replace-only writes, finalisation, write-protection before the cutoff (STP-16, STP-17) |
| `HealthConnectStepSource` | `:app` `platform/steps/` | Adapter over `HealthConnectClient`: availability, permission state, `aggregate()` |
| Fallback adapters | `:app` `platform/steps/` | **Not built until OD-03** (12.2.8): `SensorStepSource`, optionally `RecordingApiStepSource` |
| `StepsCoordinator` | `:app` | Reads on foreground, at day change and on permission change; writes through the repository; exposes state to Today and Me |
| `steps_day` | Room (P1 section 6) | The record (12.2.9) |

**States (`StepSourceState`).** `HC_READY_ONDEVICE` (Android 14 or higher, SDK extension 20 or higher, `READ_STEPS` granted) · `HC_READY_EXTERNAL_ONLY` (Health Connect usable and granted, but no on-device counting, so it only shows what other apps write) · `HC_NEEDS_PERMISSION` · `HC_DENIED` · `HC_REVOKED` · `HC_UNAVAILABLE` · `HC_UPDATE_REQUIRED` · `FALLBACK_READY` · `FALLBACK_NEEDS_PERMISSION` · `FALLBACK_NOT_BUILT` · `NONE`.

**Policy for one day.** With `steps.source_preference` (NS-07, queued for P1; values `auto` default, `health_connect`, `sensor`):

| Preference | Rule |
|---|---|
| `auto` | 1. `HC_READY_ONDEVICE` gives Health Connect. 2. `HC_READY_EXTERNAL_ONLY` gives Health Connect only if at least one aggregate in the previous 3 local days was non-null; otherwise the fallback if ready. 3. Otherwise the fallback if ready. 4. Otherwise `NONE` |
| `health_connect` | Health Connect if ready, else `NONE` |
| `sensor` | The fallback if ready, else `NONE` |

Until OD-03 is decided there is no fallback: the state is `FALLBACK_NOT_BUILT`, and a device without a usable Health Connect shows "Steps need Health Connect on this device" instead of a number.

#### 12.2.7 Source-of-truth rules

| ID | Rule | Status |
|---|---|---|
| STP-04 | Room `steps_day` is the single record of daily step totals (D23). Sources are inputs, never authorities | [OR] |
| STP-05 | Each local day has exactly one source. The stored total is that source's value. Writes **replace**; they never add. Overlapping sensor and Health Connect totals are never added | [OR] |
| STP-06 | The source for a day is fixed at the day's first evaluation by `StepSourcePolicy` and stored in `steps_day.source` | [I] |
| STP-07 | Health Connect totals come from `aggregate()` over `[start of day, now]` in the day's zone. Each read returns the whole day, so a repeated read cannot double count. `aggregateGroupByPeriod` is allowed for multi-day backfill (same deduplication). `readRecords` followed by a manual sum is never used for totals. No `dataOriginFilter` by default, so on-device steps are included [D] | [OR] direction, [I] detail |
| STP-08 | If the day's source becomes unusable mid-day, the total freezes at the last good value with `quality = partial`. The next local day uses the source the policy then selects. Segments from two sources are never added | [I] |
| STP-09 | AERUNO never writes steps to Health Connect. No `WRITE_STEPS`. This prevents feedback loops and duplicates | [I] |
| STP-10 | A day is finalised at the first successful read after 06:00 local time on the following day, or after 3 days, whichever is first. Until then Health Connect may revise it (a wearable syncing late, or the user reordering app priority). After finalisation only an audited repair (P1 REP rules) changes it | [I] |
| STP-11 | A day is a local date in `tz_id` stored with the row. Its range is `[date.atStartOfDay(tz), next date.atStartOfDay(tz))`, so DST days have 23 or 25 hours. A travelling phone keeps each day in the zone that day started in | [I] |
| STP-12 | No data is not zero. `quality = no_data` is stored and shown as "no data" | [I] |
| STP-13 | Offline-first: every step source is on the device; steps never use the network; a finalised day never depends on a source being available | [OR] |
| STP-14 | Origin package names returned by Health Connect are never stored (they would reveal which health apps are installed). Only the source class is stored | [I] |
| STP-15 | A sensor "shadow" run beside Health Connect, for comparison, is a diagnostic: device-local, off by default, never written to `steps_day` | [I] |
| STP-16 | Days before the AT cutoff are write-protected from every step source (P1 ATR-07); the repository refuses the write | [I] |
| STP-17 | `StepDayWriter` is property-tested: for any pair (Health Connect total, sensor total) the stored value is one of them, never their sum (`T-STP-U09`) | [I] |
| STP-18 | Step sources are armed on the production-ID build. A grant, subscription or baseline made on a `.debug` or `.spike` build does not count for AT (IDN-11) | [I] |
| STP-19 | No step value is an input to `DayStatusResolver` or any plan-progress calculation (D5, E12 unchanged; `T-STP-U20`) | [O] by D5, [I] guard |
| STP-20 | The source is labelled on Today and in history detail ("Health Connect: phone and connected apps" or "This phone") | [I]; OD-04 [OPEN] |
| STP-21 | Any sensor accounting detects a reboot from the boot count and elapsed real time, never from comparing counter values alone | [I] |

#### 12.2.8 Fallback candidates and decision rule (OD-03) [OPEN]

Nothing in this table is built or selected. The candidates differ in what they need and what is unproven.

| | A. Health foreground service (Legacy approach, improved) | RA. Recording API on mobile | C. Snapshots without a service |
|---|---|---|---|
| How | A service keeps `TYPE_STEP_COUNTER` registered; AERUNO differences the counter | Google Play services records steps after `subscribe`; AERUNO reads daily buckets with `readData`; collect periodically because only 10 days are kept [D] | Read the counter at app open, boot, day change and from periodic work |
| Needs | `ACTIVITY_RECOGNITION`, `FOREGROUND_SERVICE`, `FOREGROUND_SERVICE_HEALTH`, boot receiver, persistent notification | `ACTIVITY_RECOGNITION`, Google Play services, `play-services-fitness` | `ACTIVITY_RECOGNITION` |
| Sensor registered when AERUNO is closed? | Yes (the service) | Yes, by Play services [U for Android 13 and lower on real devices] | **Not by AERUNO.** Counting then depends on some other component keeping it active. The Android guide says the sensor counts only while a listener is registered [D] |
| Known risks | Battery, notification, OEM kills, foreground-service rules at targetSdk 36 [U] | Play services dependency; subscription must persist; unknown behaviour across reboot [U] | Possible silent undercount (the premise is contradicted by the guide) |
| Status | Candidate, evidence needed | Candidate, evidence needed, owner must accept the dependency | Candidate, **premise unverified** |

**Decision rule (extends V11 F8; evidence, not preference).** A candidate may be proposed to the owner only if, on a device that can run it: S2-01 to S2-03 and S2-07 to S2-10 pass with app total equal to the source's own delta; the S2-04 midnight series passes; **and, for C, S2-02 (100 steps, 8 hours idle with AERUNO closed, 100 steps) shows the total equals the raw delta including the steps taken while AERUNO had no listener.** RA must also survive a reboot (S2-09) and the owner must accept the Google Play services dependency. A must also show a battery cost the owner accepts (S2-12). If no candidate qualifies, the device uses Health Connect only or shows steps as unavailable, and the owner decides the presentation (V11 D6). Spikes: **S2** (sensor candidates, V11 F8 protocol), **S2h** (Health Connect on the owner phone, 13.3), **S2r** (Recording API; only on a device where it is available).

**What the owner phone can and cannot prove.** The reference phone is Android 16 (V11 I8). It can exercise Health Connect and the sensor candidates, so it can decide the primary path and measure sensor behaviour. It cannot show how Android 12 or 13 behave. Those versions can be exercised only on emulators (API 31 and 33) for lifecycle, and emulators do not provide a real step counter [U]. Support for Android 12 and 13 is therefore "supported, device-unverified" unless a device exists (OD-10).

#### 12.2.9 Data model and privacy [I]

**`steps_day` (additive to P1 section 6.1).** `date` (ISO local date), `total` (integer), `source` (`legacy_import`, `health_connect`, `sensor`, `recording_api`), `quality` (`exact`, `partial`, `estimated`, `no_data`, `legacy`), `tz_id`, `read_at`, `finalized_at`, and the provenance block (P1 6.2). `origin = legacy_import` rows are those imported from `prefs.ds` (P1 K39); they carry `source = legacy_import` and `quality = legacy`.

**Settings and device-local keys (queued for P1 5.7).** NS-07 `steps.source_preference` (`auto`, `health_connect`, `sensor`; portable). DL-13 `device.steps.source_state` and DL-14 `device.steps.last_aggregate_at` (device-local). DL-06 `device.steps.baseline` is kept for a sensor fallback.

**Privacy implications.**
- Steps are health data. AERUNO reads only `READ_STEPS`, stores only daily totals, and keeps them on the device. Raw step records and origin names are not stored (STP-14).
- Daily totals are part of exports and of the Layer B payload (P1 section 9). The owner must confirm that this is acceptable for Android Auto Backup (OD-09). Device-local keys and any sensor baseline are never exported.
- A Health Connect total can include a wearable and other apps (deduplicated by the user's priority list [D]), so it can differ from the old phone-only history. The source is labelled (STP-20, OD-04).
- The user can revoke the permission at any time in Health Connect. Deleting AERUNO's data does not delete Health Connect data, and the reverse. No analytics, no network, no third party.
- The permission-rationale screen states: what is read (step counts), why, that it stays on the device, how to revoke.

#### 12.2.10 Failure handling

| Situation | Detection | Behaviour | User sees | Test |
|---|---|---|---|---|
| Health Connect unavailable | `getSdkStatus` = unavailable | Fallback if ready, else `NONE` | "Health Connect is not available on this phone", with an install link on Android 13 and lower | `T-STP-U16`, D08 |
| Update required | provider-update-required status | Prompt to update; fallback meanwhile | Update prompt | U16, D08 |
| Permission not yet asked | `getGrantedPermissions` empty | Explanation sheet, then the Health Connect permission screen, in context | Sheet | D01 |
| Denied | permission result | `HC_DENIED`; fallback or `NONE`; "Try again" and a link to Health Connect settings; no repeated prompting. Whether the system re-prompts after repeated denials is [U] | Status in Me | D07 |
| Revoked while in use | `getGrantedPermissions` on resume; `SecurityException` on read | Freeze today as `partial` (STP-08); next day fallback or `NONE` | Banner | U14, D07 |
| No data (null aggregate) | null result | `no_data`, not 0 | "No data" | U08, D12 |
| Read error, rate limit | exception | Retry with backoff; keep the last good value; mark stale | Stale marker | U16 |
| User clears Health Connect data | totals drop | Finalised days unchanged (STP-13); today may drop | "Health Connect data changed" | D12 |
| User reorders app priority | aggregate changes | Today and the two previous days may change until finalised (STP-10); finalised days do not | none | D09 |
| `ACTIVITY_RECOGNITION` revoked (fallback) | permission check; the process may be ended by the system on revocation [U] | Freeze today `partial`; `FALLBACK_NEEDS_PERMISSION` | Banner | D07 |
| No step counter sensor | `getDefaultSensor` null | Fallback `NONE` | "This phone has no step counter" | U18 |
| Reboot | boot count or elapsed time changes | Health Connect: nothing to do. Sensor: STP-21 | none | U02–U04, D06 |
| Time or zone change | zone or clock change event | STP-11; no duplicate or lost steps | none | U10–U12, D11 |
| Both sources unusable | state `NONE` | No value written. Never 0 | "Step tracking is off" | U18 |

#### 12.2.11 Migration and Authority Transfer (D24)

**What is preserved.**
- **History.** `prefs.ds` (P1 K39, at most 500 days) imports in P10a into `steps_day` as `origin = legacy_import`, `source = legacy_import`, `quality = legacy`, `tz_id` = the AT time zone. The new tracking architecture does not touch it (STP-16). The import is exact for values 0 to 200,000 (P1 K39).
- **Baselines.** Three different things share the word:

| Baseline | What it is | Preserved? |
|---|---|---|
| Legacy `lastRaw` | The last raw counter value, in the Legacy SharedPreferences file; boot-relative and device-specific; not in the Legacy export (P1 AL03) | **No, and not needed.** A raw counter value means nothing to another app or after a reboot. Native starts its own |
| AT `step_baseline` (P1 7.2) | Audit fields in the AT record | **Extended additively** (below) |
| Native sensor baseline (DL-06) | Raw counter, boot marker and elapsed time for a sensor fallback | Device-local; created when a fallback is armed; never exported |

**AT record extension (additive; queued edit to P1 7.2).** `step_baseline` keeps `credited_from_utc` and the sensor fields, and gains `source_plan` (`health_connect`, `sensor`, `recording_api`, `none`), `armed_at_utc`, and `hc { sdk_status, sdk_extension_version, on_device_available, permission_granted }`. No other AT field changes. ATC-11 (P1 7.4) is **extended** (no new ID): the step source is armed on the production build before `cutoff_instant_utc`, meaning Health Connect `READ_STEPS` is granted and one `aggregate()` returned a value, or a sensor baseline was captured. If not armed by the cutoff, the first Native day is stored with `quality = partial`.

**Why this does not conflict with D24.**
1. There is one global AT and one cutoff. Native owns steps from the cutoff instant (P1 7.3). Health Connect and sensors are **inputs**, never authorities; Room is the record (STP-04).
2. Legacy may keep counting until it is frozen. Its `ds` entries dated on or after the cutoff are `post_cutoff` and are never imported by a standard import (P1 7.6).
3. No sync and no write-back: AERUNO never writes to Health Connect (STP-09) and never reads Legacy after AT.
4. No per-source or per-day authority split: the source choice is an input policy inside Native.
5. Health Connect data dated before the cutoff is ignored (STP-16). Legacy history is not "enriched" from Health Connect.
6. A PRE_AT rehearsal holds disposable step rows (P1 ATR-02). Real arming happens on the production build (STP-18).

**The gap (OD-06 [OPEN]).** Steps taken after the final Legacy export and before the cutoff instant are counted nowhere: Legacy is frozen at export time and Native credits from the cutoff. The gap is at most one day, and zero if the export is made late and the cutoff is the next midnight. The AT wizard states it. The owner may correct the imported day by hand (an ordinary Native write, `rev + 1`).

**Double counting: each path closed.**

| Path | Closed by |
|---|---|
| Legacy and Native both counting after AT | Legacy entries on or after the cutoff are ignored |
| Health Connect plus sensor | STP-05 and STP-17 |
| Health Connect plus a wearable or second app | The Aggregate API's priority deduplication [D]; AERUNO stores the aggregate, not records |
| Health Connect data from before AT | STP-16 |
| Reinstall and re-grant | The 30-day read window; missing days become `no_data`, never 0 [D] |

#### 12.2.12 Known limitations (documented, not promised)

AERUNO does not promise accurate step counts. Known limits [D unless marked]: the counter reports cumulative steps since the last reboot and resets at reboot; it counts only while a listener is registered; not every device has the sensor; events can be delayed by batching; the counting algorithm is vendor-specific and accuracy varies by device, placement and gait [I]; non-walking motion (shaking, vehicles) can add steps and slow walking, carrying or pushing a stroller can miss them [I; measured in T-STP-D03]; Health Connect totals can include other apps and a wearable, follow the user's priority list and can change when it changes; on-device Health Connect counting needs Android 14 with SDK extension 20 or higher and at least one app holding `READ_STEPS`; Health Connect reads reach back 30 days before the first grant by default; attribution near midnight depends on timestamps the platform supplies [U]; OEM battery management can stop background work [I]. The owner phone is characterised, not graded (V11 F8 candidate limits of 5% and 10% are acceptance candidates, not promises).

#### 12.2.13 Software tests (CI, fakes; proposed, none run)

All use a fake `HealthConnectClient` port, a fake counter, a fake `Clock` and fake zones. Device protocols T-STP-D01 to D17 are in 13.3.

| ID | Test | Pass condition |
|---|---|---|
| T-STP-U01 | Sensor accounting, normal increments | stored delta equals counter difference |
| T-STP-U02 | Reboot detected from boot count | delta equals steps since boot |
| T-STP-U03 | **Regression of the Legacy flaw:** reboot where the new raw value is at or above the old `lastRaw` | delta is not `raw − lastRaw`; equals steps since boot |
| T-STP-U04 | Reboot detected from elapsed time when boot count is unavailable | as U02 |
| T-STP-U05 | First reading after install | baseline set; credit 0; no negative |
| T-STP-U06 | Implausible jump | flagged; not silently credited |
| T-STP-U07 | Delta spanning local midnight | attributed by the stated rule; `quality = estimated` |
| T-STP-U08 | Health Connect aggregate: value, 0, null | `Total`, `Total(0)` stored as 0 with source, `NoData` stored as `no_data` |
| T-STP-U09 | **Never-sum property:** random (hc, sensor) pairs | stored value is one of the two, never the sum |
| T-STP-U10 | DST start and end in three zones | day ranges of 23 and 25 hours; no lost or duplicated hour |
| T-STP-U11 | Zone change of +3 hours mid-day | the day keeps its `tz_id`; no duplicate or loss |
| T-STP-U12 | Manual clock change forward and back | no negative, duplicate or reused day; flagged |
| T-STP-U13 | Write before the AT cutoff | refused for every source |
| T-STP-U14 | Source lost mid-day | frozen `partial`; next day uses the policy's choice |
| T-STP-U15 | Finalisation window | revisions accepted until finalised; rejected after |
| T-STP-U16 | Health Connect state machine: grant, deny, revoke, unavailable, update required, error | each yields the expected `StepSourceState` and message |
| T-STP-U17 | Static guard: no `readRecords(StepsRecord` sum outside the debug source set; no banned Fit symbol (also CI-11) | zero hits |
| T-STP-U18 | Policy table: every device state by every preference | matches 12.2.6 |
| T-STP-U19 | K39 import: boundaries 0 and 200,000; entries dated on or after the cutoff | exact; later dates ignored |
| T-STP-U20 | No step value reaches `DayStatusResolver` | dependency test passes |

#### 12.2.14 Phases, acceptance, unverified items, rollback

**Phases (detail in section 15).** P0.2 (library compile check), P0.5 (spike builds S2, S2h, S2r), P0.10 (`deprecated-fit-guard`), P1.12 (steps domain), P3.3 (`steps_day`), P7.1 to P7.10, P9.9 (settings UI), P10a.1 (K39 import) and P10a.11 (ATC-11 arming), P12 (privacy disclosure).

**Acceptance criteria (measurable).**
1. T-STP-U01 to U20 green in CI.
2. Owner phone, Health Connect path: after the grant, the stored total for today equals the `aggregate()` value of the same moment exactly, in 10 consecutive checks, and equals the figure Health Connect shows for the day within what its screen displays (T-STP-D02) [U until run].
3. Each availability and permission situation in 12.2.10 reaches the stated state on the device where it can be produced (D01, D07, D08); those that cannot be produced are listed [U].
4. No overlapping totals: U09 and D10 pass.
5. Sensor characterisation recorded for the owner phone (not graded), and the fallback decision (OD-03) recorded with its evidence.
6. K39 import exact (U19) and write protection proven (U13).
7. The AT arming check passes in a rehearsal (D17).
8. The privacy screen and source label are in the app.
9. Every device result is logged with device, Android version, SDK extension, Health Connect version and date; anything not logged stays [U].

**Unverified items (each needs a device or a spike).**

| ID | Item | Settled by |
|---|---|---|
| U-STP-01 | Owner phone SDK extension is 20 or higher | `T-STP-D01` (in-app diagnostic) |
| U-STP-02 | On-device steps appear in Health Connect after the grant | D01, D02 |
| U-STP-03 | A sideloaded build can obtain the `READ_STEPS` grant | D01 |
| U-STP-04 | Aggregate deduplication with two writers; effect of reordering priority | D09 |
| U-STP-05 | Period-bucket and range semantics with zone offsets and DST | D11 |
| U-STP-06 | Background-read flow, if OD-05 is yes | S2h |
| U-STP-07 | Health Connect total against the raw sensor delta | D02 (shadow) |
| U-STP-08 | Whether the counter counts with no listener | S2-02 (D04) |
| U-STP-09 | Android 12 and 13 behaviour | no device: emulator lifecycle only; OD-10 |
| U-STP-10 | Recording API on mobile behaviour and availability | S2r (D15) |
| U-STP-11 | Battery effect of each path | D13 |
| U-STP-12 | Behaviour when the user clears Health Connect data | D12 |
| U-STP-13 | Health Connect counting continuity across reboot and Doze | D05, D06 |
| U-STP-14 | Connect-client compatibility with Kotlin 2.3.0 and AGP 8.13.2 | P0.2 |

**Rollback.** Source adapters sit behind the `StepSource` port. Disabling Health Connect is one preference value (`sensor`) or one build flag. Stored totals are in Room and never depend on a source after finalisation.

---

## 13. Quality assurance

**Objective.** Say what is tested, where, by whom, and what counts as evidence. **Why.** Much of AERUNO depends on the phone: location, step counting, permissions, background limits. CI cannot prove those, and a test that has not run proves nothing. **Unblocks.** Every stage gate (section 16). **Needed by.** The test stack (S4) before P1 closes; the step and GPS device protocols before P6, P7 and SG-AT.

### 13.1 Requirements

| ID | Requirement | Status |
|---|---|---|
| QA-01 | No artificial workout or run quotas. Use synthetic fixtures, GPX replay and controlled interruption tests. Normal real-world use is supplementary evidence only | [O] |
| QA-02 | [S] is used only for a test that was actually run, and the result is logged. A test that exists but has not run is not [S] | [O] (evidence rule) |
| QA-03 | Tests are deterministic: time, zone, sensors, Health Connect and location come from injected fakes | [I] |
| QA-04 | A test that needs a real device is labelled `device-required` and stays [U] until a result is logged | [I] |
| QA-05 | Each device result is PASS, FAIL or INCONCLUSIVE. INCONCLUSIVE means the ground truth was unreliable or the condition was not reproduced; it is repeated, not counted as a pass (V11 I9) | [I] |
| QA-06 | A failing test blocks the gate it belongs to. A waiver needs the owner's recorded decision | [I] |
| QA-07 | Every ledger row in scope at SG-R1C has at least one test or a named device protocol | [I] |
| QA-08 | A flaky test counts as failing until fixed. No retries to turn red into green | [I] |
| QA-09 | No real export or real route enters a public repository (P1 MIG-07). Fixtures are synthetic; the redacted real fixture stays private | [O] by D23/D24 intent, [I] |
| QA-10 | Each device run writes a log entry in `docs/log/` with: date, device model, Android version and patch, SDK extension, Health Connect version, build, procedure ID, ground truth, result, classification, attachments | [I] |

### 13.2 Layers, commands and CI jobs

The repository has no Gradle wrapper and no tests today [V V12P section 3]; CI installs Gradle. Commands below are proposals until P0.2 and P0.9 land them.

| Layer | What | Where it runs | Proposed command | CI job |
|---|---|---|---|---|
| Domain unit | Pure Kotlin: calendar, day status, progress, step policy, importer, authority classifier | CI | `./gradlew :domain:test` | `unit` |
| App unit | Repositories, view models, Room with in-memory database, export registry | CI | `./gradlew :app:testDebugUnitTest` | `unit` |
| Lint and guards | Android lint; `deprecated-fit-guard`; export completeness; permission list per job | CI | `./gradlew :app:lintDebug`; scripts under `tools/` | `unit`, `export-completeness`, `deprecated-fit-guard` |
| Oracle diff | Legacy engines produce goldens; Kotlin compares (P1 8.4) | CI | `node tools/oracle/run.js` then `./gradlew :domain:test` | `oracle-diff` |
| Instrumented | Room migrations, restore protocol, WorkManager helpers, Health Connect permission flow on an emulator image that has Health Connect | Emulator (API 31, 34, 36) [U infrastructure] | `./gradlew :app:connectedDebugAndroidTest` | `connected` (optional) |
| Device protocols | Steps, GPS, lifecycle, battery, backup | Owner phone (Android 16, V11 I8) | manual, logged (QA-10) | none |
| Real-use evidence | Normal days of use | Owner phone | none | none (supplementary) |

### 13.3 Step accuracy: device protocols (R2)

**What is and is not being tested.** Two things are separated, as in V11 F8. **Accounting** (does AERUNO store exactly what its source reported?) is tested for exactness. **Sensor and platform accuracy** (does the source match what the person really walked?) is **characterised, not graded**: AERUNO promises no accuracy (12.2.12). Candidate tolerances from V11 (median error 5%, worst 10%) are reported against, not guaranteed.

**Common method.** Tally counter or video as ground truth where a count is needed; the device in the same carry position for each repeat; for sensor candidates a diagnostic shadow reading (STP-15) kept in a spike build, never in `steps_day`; times from the phone clock with automatic time on. Spike builds use `<PROD>.spike` (IDN-05). All results are [U] until logged.

| ID | Topic (R2) | Procedure | Ground truth | Pass, or what is characterised | Maps to |
|---|---|---|---|---|---|
| T-STP-D01 | Availability and grant (S2h) | On the owner phone, in a spike build: record `SDK_INT`, `SdkExtensions.getExtensionVersion(34)`, `getSdkStatus`, Health Connect version; request `READ_STEPS` from the sideloaded build; walk 100 steps; read `aggregate()` | Tally; the Health Connect app's own screen | PASS if the grant can be obtained and `aggregate()` is non-null after walking. Records whether on-device counting is available | U-STP-01 to 03 |
| T-STP-D02 | **Normal walking** | 5 runs of 100 and 5 of 500 steps, steady pace, phone in a trouser pocket; repeat with the phone in the hand | Tally counter | Accounting: AERUNO stored total minus the source's `aggregate()` is exactly 0. Characterised: error of Health Connect and of the sensor shadow against the tally (median, worst) | S2-01 |
| T-STP-D03 | **Phone movement without walking** | (a) hold and shake the phone 60 s, three times; (b) ride in a car as passenger, phone on the seat, 10 min, three times; (c) bus or train 10 min; (d) seated typing with the phone in a bag 30 min; (e) push a trolley 100 m | No walking steps happened | Accounting exact. Characterised: steps counted per scenario by Health Connect and by the sensor shadow (false positives per minute); no pass or fail on accuracy | S2-13 (new), S2-03 |
| T-STP-D04 | **Screen-off tracking** | 100 steps; lock the screen and leave the phone 8 h with AERUNO closed; 100 steps. Repeat with the phone on the desk and in a pocket | Tally of 200 | Accounting exact. For a snapshot fallback (option C): PASS only if its total includes the steps taken while AERUNO had no listener (tests the premise in 12.2.3). Health Connect: characterised against the tally | S2-02 |
| T-STP-D05 | **Background operation** | 100 steps each under: app swiped from recents; `adb shell am force-stop`; battery saver on; Doze forced (`adb shell dumpsys deviceidle force-idle`); app never opened until evening. If OD-05 is yes: a Health Connect background read every hour | Tally | Accounting exact on reopening. Characterised: missed or late steps per condition | S2-07, S2-08 |
| T-STP-D06 | **Device restart** | 3 controlled restarts (`adb reboot`) and 3 uncontrolled (power-off hold) with steps before and after each; include a case where more steps are walked after the restart than the counter held before it | Tally | No negative, duplicated or lost day; Health Connect continues; for a sensor path the restart is detected by boot count (U03 on device) | S2-09 |
| T-STP-D07 | **Permission changes** | Never asked, grant, revoke in Health Connect settings mid-day, re-grant, deny twice; for a sensor fallback `ACTIVITY_RECOGNITION` grant and revoke | State table 12.2.10 | Each state and message as specified; no crash; no 0 written; the day freezes `partial` on revocation | R2 permissions |
| T-STP-D08 | Unavailable or update-required Health Connect | Producible only on a device with Android 13 or lower and no Health Connect app, or an API 33 emulator | State table 12.2.10 | State and message as specified. On Android 14 and up the framework module cannot be removed, so this is [U] on the owner phone | U-STP-09 |
| T-STP-D09 | **Duplicate data sources** | Install a second writer (a spike-only app with `WRITE_STEPS`, its own ID) that writes overlapping steps; read `aggregate()`; reorder app priority in Health Connect settings; read again | Known written values | `aggregate()` is the deduplicated total, not the sum; AERUNO stores the aggregate; after reordering the total follows the priority | U-STP-04 |
| T-STP-D10 | Never-sum on device | Sensor shadow and Health Connect on together for 3 days | Both readings | `steps_day` holds only the Health Connect value; the shadow never reaches `steps_day` | STP-05, STP-17 |
| T-STP-D11 | **Daily reset and time zone** | Idle across midnight for 5 nights; walk across midnight (start 23:55, end 00:05); change the device zone by +3 h and back; set a zone with a DST change day | Tally and clock | No duplicated or lost steps; each day keeps its `tz_id`; range bounds as STP-11. Characterised: attribution error near midnight in seconds | S2-04, S2-05, S2-10 |
| T-STP-D12 | Missing data | Clear step data in Health Connect; a day with the phone left at home | State table 12.2.10 | `no_data` shown, not 0; finalised days unchanged | U-STP-12 |
| T-STP-D13 | Battery | 24 h each: Health Connect only; each fallback candidate that exists; normal use; read `dumpsys batterystats` | Battery statistics | Characterised. A fallback qualifies only if its cost is acceptable to the owner (V11: C at most A) | S2-12 |
| T-STP-D14 | Timestamps and latency | Compare source timestamps with wall time during walks | Clock | Characterised: delivery delay; end-of-record time against the real stop | S2-11 |
| T-STP-D15 | Recording API on mobile (S2r) | Only if OD-03 allows the spike: `subscribe`, `readData`, reboot, permission revoke, 10-day window | Tally | Per the decision rule in 12.2.8. [U] | U-STP-10 |
| T-STP-D16 | Android 12 and 13 compatibility | D01 to D08 subset on a real device if one exists; otherwise emulator lifecycle only | As above | Result or "not testable" recorded | OD-10 |
| T-STP-D17 | AT arming rehearsal | Production build: grant, run the extended ATC-11 check, run a PRE_AT rehearsal with a cutoff at the next midnight | Cutoff time | The check passes; the first Native day is stored from Health Connect; a deliberately late arming stores `partial` | P1 ATC-11, 12.2.11 |

**Owner time (planning).** D04 needs 8 idle hours; D11 needs 5 nights; D13 needs 24 h per path. The S2 series therefore takes at least 7 calendar days of the owner's phone [I]. It runs in parallel with P1 to P5 (section 14) and blocks only P7.

**Not promised.** Perfect accuracy; agreement between Health Connect and the raw sensor; identical results on other phones; behaviour on Android 12 and 13 without a device.

### 13.4 The other QA areas (carried forward)

| Area | Source | Notes |
|---|---|---|
| Settings, provenance, Authority Transfer, migration, backup | P1: `T-SET-01..08`, `T-PRV-01..09`, `T-ATR-01..08`, `T-MIG-01..10`, `T-BAK-A1..A11`, `T-BAK-B1..B8` | All proposed. The owner-run RF1 parity (`T-MIG-09`) and the independent restore tests are device-required |
| GPS and recovery | 12.1: `T-GPS-01..06` and spike S3 (V11 I2) | T1 to T4 |
| Identity, CI | 10 and 11: `T-IDN-01..05`, `T-CI-01..08`, `T-CI-ENV-01..03` | CI plus owner checks |
| Lifecycle | V11 I4 (rotation, process death, kill and restore, language change, split-screen) | Emulators API 31, 34, 36 plus the owner phone |
| Performance, accessibility, upgrade | V11 I6 and I7 (budgets, TalkBack, large font, contrast, reduce motion); upgrade test: install a new build over the previous one with the same key, with a Room migration test | Thresholds unchanged from V11 [I] |
| Device matrix | V11 I8: the owner phone (Android 16) is the reference; other devices and API levels are compatibility notes, not gates | Android 12 and 13 stay "device-unverified" (OD-10) |
| Toolchain | V11 I10: first runs of Gradle 9.5.0, AGP 8.13.2, Kotlin 2.3.0, Compose BOM 2026.05.00 with the test stack and the Health Connect library (U-STP-14) | P0.2 |

### 13.5 Acceptance for this section

A logged result (QA-10) exists for every protocol a gate names; `unit` is green on every push; the list of `device-required` items still [U] is printed in each gate report. **Evidence.** `docs/log/` entries, CI run URLs, attachments. **Risks.** Owner time for S2 and S3; no Android 13 device; emulators lack a step counter. **Rollback.** A protocol can be re-run with a new log entry; no result is edited after the fact.

---

## 14. Dependency graph and critical path

**Objective.** Rebuild the whole dependency graph from the owner's decisions, show the critical path to Authority Transfer and beyond, and show what moved from v1.1 and why. **Why.** The v1.1 order put the data move (P10) after most features and had no place for provenance, backup, the Authority Transfer wizard or step sources. D24 requires that history needed for correct derived values arrive before AT. Numbering is preserved where the structure was sound; sequencing is not preserved for the sake of numbering. **Unblocks.** The phase and task detail in section 15 and the gates in section 16.

### 14.1 The graph

Nodes are phases, spikes, owner decisions and gates. An edge "A needs B" means A cannot close until B has.

| Node | Needs | Notes |
|---|---|---|
| P0 Engineering baseline | none | Includes the pipeline split (section 11) and spike builds |
| **SG-PRE** | P0 | Stage gate: disposable pre-AT builds |
| S4 test stack | P0 | Closes inside P0.2 and P3 |
| S1 glass and blur spike | P0 | V11 S1, inside P2a |
| S2, S2h steps spikes | P0 | S2 sensor candidates, S2h Health Connect (13.3). Owner time of at least 7 days; run in parallel |
| S3 GPS and run recovery spike | P0 | V11 S3 |
| S5 navigation and predictive back spike | P0 | V11 S5 |
| P1 Domain core | P0 | Calendar, day status, settings registry, importer pure functions, authority classifier, export format, steps domain |
| P2a Shell and visual foundation | P0, S1 | |
| P2b Plan tracer | P1, P2a | |
| P3 Persistence and data foundation | P1, S4 | Room with provenance, snapshots (A1), export writer and reader, completeness guard |
| G-ID, G-KEY | none (owner) | Package name and key custody |
| P4 Plan slice | P2b, P3, S5 | Includes the first importer (REHEARSAL) |
| P4.8 Production identity in use | P4, G-ID, G-KEY | Before any real data (IDN-01) |
| P5 Workout session | P3, P4 | |
| P6 Running | P2a, P3, S3 | Independent of P5 |
| P7d Steps data layer | P1, P3, S2h | Sources, policy, `steps_day`, permissions |
| OD-03 Step fallback decision | S2, S2h | Owner decision; evidence-gated |
| P7t Today screen | P4, P5, P6, P7d | |
| P8 Progress and history | P5, P6, P7d | |
| P9 Profile, settings, onboarding, engines | P1, P2a, P3, P4, P7d | Engine ports need only P1 and the oracle and can start early; only P9.9 (steps settings UI) needs P7d (P7.3) |
| S-REAL, S-RECOV | P3, P0 | Part 1 spikes on the redacted export and Legacy storage |
| P10a-core (P10a.1 to P10a.7) | P3, P5, P6, P7t, P8, P9, P4.8, S-RECOV | Importer, oracle harness, fixtures and RF1 tooling, loss disclosure, AT wizard, undo and repair, restore protocol |
| **SG-BETA** | SG-PRE, P10a-core, P4.8, P7t, P8, P9 | Stage gate: Beta readiness, including a rehearsal on the production build |
| P10a-final (P10a.8 to P10a.11) | SG-BETA, S-REAL, usage-inventory pass (G-USE), S-RECOV | Layer B, independent restore evidence, usage inventory closed, final rehearsal with RF1 |
| G-DISP, G-USE, G-PRIV | S-RECOV and S-REAL (G-DISP); P4 (G-USE); none (G-PRIV) | Owner decisions and the usage inventory |
| **SG-AT** | P10a-final, G-DISP, G-PRIV | Stage gate (section 16); G-USE is closed inside P10a.10 |
| G-AT | SG-AT | Owner decision with the cutoff date |
| **PAT** Authority Transfer (owner event) | G-AT | P1 section 7 |
| P10b Post-AT add-only supplements | PAT | P1 8.5 |
| SG-NB | PAT, P10b | Post-AT Native-only Beta |
| P11 Optional extras | SG-NB | Ledger LATER rows the owner chooses (D7) |
| P12 Hardening and Release 1 candidate | SG-NB, P11 | |
| SG-R1C, SG-CUT, SG-RET | P12; SG-R1C; SG-CUT | Release 1 candidate, cutover acceptance, Legacy retirement (D25) |

```
P0 ─┬─ S1 ── P2a ─┐
    ├─ S4 ──┐     ├─ P2b ──┐
    ├─ S3 ──┼─ P6 │        │
    ├─ S2/S2h ─ P7d        │
    └─ P1 ──┬──────────────┴─ P3 ── P4 ── P4.8 (needs G-ID, G-KEY)
            │                       ├─ P5 ──┐
            │                       ├─ P6   ├─ P7t ── P8 ──┐
            └─ P9 (engines early; P9.9 needs P7d) │              │
                                  P7d ──────┘              ▼
                               P10a-core ◄── S-RECOV
                                      │
                                  SG-BETA (also needs SG-PRE)
                                      │
                               P10a-final ◄── S-REAL
                                      │
                       SG-AT ◄── G-DISP, G-PRIV
                          │
                    G-AT ─ PAT ─ P10b ─ SG-NB ─ P11 ─ P12 ─ SG-R1C ─ SG-CUT ─ SG-RET
```

### 14.2 Checks

- **Acyclic.** A script that builds this graph (41 nodes) and runs a topological sort found no cycle [S: Python, run 5 Dec 2026]. The same check is repeated at integration against the final task table.
- **Critical path (unweighted, by dependency depth) [S: same script].** To SG-BETA: P0, S1, P2a, P2b, P4, P5, P7t, P10a-core, SG-BETA (9 nodes). To SG-AT: the same chain, then P10a-final, SG-AT (11 nodes). To Legacy retirement: the same chain, then G-AT, PAT, P10b, SG-NB, P11, P12, SG-R1C, SG-CUT, SG-RET (20 nodes).
- **Weights are not estimated here.** The unweighted path ranks dependency depth only. Three heavier branches run beside it and can become the real critical path: the engine ports in P9 (plangen, level, retest, Smart Week, readiness, streak, loads), which need only P1 and the oracle and should start as soon as P1 closes; the step spikes S2 and S2h, which need at least 7 days of the owner's phone; and the owner's own long poles below. Effort estimates belong to the milestone plan (section 16).

### 14.3 Owner-side long poles

| Item | Why it is long | Needed by |
|---|---|---|
| G-ID and G-KEY decisions, key generation, two offline copies | Waiting on the owner; a computer is needed once | P4.8 |
| S2, S2h device series | 8 idle hours, 5 nights, 24 h battery runs | P7d |
| S3 GPS and recovery protocol | Walks and controlled kills | P6 |
| Usage inventory against all 34 ledger rows (G-USE) | The owner has to go through each row | SG-AT |
| Disposition approvals for 64 K, UK and AL rows (G-DISP) | Reading and agreeing item by item | SG-AT |
| Redacted real export and its parity run (RF1) | Owner PC or phone, private storage | SG-AT |
| AT rehearsal, then the real AT | Two sessions, a quiet day for the cutoff | PAT |
| Observation period, ledger closure | Real use over time (D25) | SG-CUT, SG-RET |

### 14.4 What moved from v1.1, and why

| Change | Reason |
|---|---|
| P10 split into P10a (before AT) and P10b (after AT) | Owner requirement D24 |
| Provenance, deterministic IDs, snapshots, export format and the completeness guard moved into P1 and P3 | The first importer already needs them (P1 sections 5 to 6) |
| Settings registry, importer pure functions, authority classifier and steps domain added to P1 | Pure logic with golden tests, before any Android code depends on it |
| Production identity (P4.8) before any real data, with G-ID and G-KEY as explicit nodes | IDN-01 |
| Pipeline split, Environment check and `deprecated-fit-guard` moved to P0 | Safe ZIP updates from the first day (section 11) |
| P7 split into a data layer (P7d) and the Today screen (P7t); new spike S2h and decision OD-03 | Health Connect is the preferred source [OR]; fallback is evidence-gated |
| Engine ports (P9) allowed to start after P1 | They are needed for history parity before AT |
| P8 (progress and history) before P10a | History-dependent screens must be correct before AT |
| AT wizard, undo, repair and the restore protocol inside P10a; scheduled export (A3) in P9; Layer B in P10a (not P12) | They are AT preconditions (P1 section 7.4, ATC-09; P1 section 9 "Layer B before SG-AT"). P1's hand-off block listed Layer B under P12; this corrects it |
| SG-PRE and SG-BETA placed inside the chain; P10a split into core and final in the graph | SG-BETA needs the transfer tooling and a rehearsal, so it falls after P10a.1 to P10a.7 and before the final rehearsal |
| Stages: seven gates replace the single "beta" and "release" milestones | Owner requirement; section 16 |

---

## 15. Phases and tasks (P0–P12, with P10a, PAT and P10b)

**Objective.** Give every phase and task an unambiguous scope, order, check and exit. **Why.** The roadmap is the contract between the plan and the work. **Unblocks.** Each phase unblocks what section 14 shows; each stage gate (section 16) is built from phase exits.

**Conventions.**
- **Task IDs** are stable: `P<phase>.<n>`; `P10a.n`, `P10b.n`; `PAT.n` for the owner-run transfer. Renumbering is forbidden after freeze; a retired task keeps its ID.
- **Paths.** `D/` = `domain/src/main/kotlin/com/aeruno/domain/` and `A/` = `app/src/main/java/com/aeruno/nativeprototype/` (the existing app path [V]). Test folders: `domain/src/test/`, `app/src/test/`, `app/src/androidTest/`, `app/src/spike/`. All paths are **proposed** unless they already exist [V].
- **Task table columns.** Needs (prerequisites) · Steps in order, with paths · Tests, commands, owner device checks · Acceptance (measurable) and evidence.
- **Task Definition of Done (applies to every task).** Acceptance met; tests green in CI, or the device result logged (QA-10); evidence in `docs/log/`; no [U] the task was meant to settle left unlogged; no approved decision changed.
- **Phase blocks** state: objective, why, prerequisites, unblocks, ledger rows, contracts, tests and CI jobs, owner device checks, acceptance, evidence, risks and rollback, Definition of Done, and what blocks the next phase.
- **Decision tags** as in the front matter. A task never resolves an [OPEN] decision; it names the decision it waits for.

### P0. Engineering baseline and gates

- **Objective.** A trustworthy repository, pipeline and test stack before feature code. **Why.** Everything later depends on safe updates, tests and facts about the real repository. **Prerequisites.** None. **Unblocks.** P1 to P3 and every spike. **Ledger rows.** L34 (build and CI tooling), L32 (Android shell, partly).
- **Contracts.** Build types `debug`, `spike`, `release` (IDN-05); trust zones (11.2); module graph per V12P section 4.
- **Tests and CI.** `unit` (new), `build.yml` assertions, `T-CI-01..08`, `T-CI-ENV-01..03`, `T-IDN-01`.
- **Owner device checks.** N04 blur check (P0.7); Environment approval click (P0.9).
- **Acceptance.** `unit` green on a trivial test; preflight and apply split working on a crafted ZIP set; Environment check recorded; spike APK installs beside the prototype; `docs/CURRENT_STATE.md` written.
- **Evidence.** CI run URLs; `docs/log/` entries. **Risks and rollback.** Pipeline change locks the owner out of updates; the old single-job workflow stays pasteable (11.7). **Definition of Done.** All P0 tasks done.
- **Blocks the next phase until.** P0.2, P0.3, P0.4 are done (P1 may start on P0.3). P0.9 and P0.10 can finish during P1 but must finish before P3.

| ID | Task | Needs | Steps and paths | Tests, commands, device | Acceptance and evidence |
|---|---|---|---|---|---|
| P0.1 | Snapshot diff and repository facts | Owner gives `git rev-parse HEAD` of the default branch, or a fresh ZIP | Compare with commit `f96535a1d9c10e1f6a95aa979db76d7d0804e8bf`; record visibility, default branch, plan, secret-scanning availability, whether `ARYA_PAT` exists; write `docs/CURRENT_STATE.md` | none | Identical, or a list of changed paths; V12P section 3 [U] items closed or restated |
| P0.2 | Test stack and toolchain (S4) | P0.1 | Add test dependencies in `gradle/libs.versions.toml` (JUnit, coroutines-test; Turbine, Robolectric and Konsist only if justified [U]); first run of Gradle 9.5.0, AGP 8.13.2, Kotlin 2.3.0, Compose BOM 2026.05.00; compile-only `androidx.health.connect:connect-client` 1.1.0 or a newer stable; add job `unit` | `./gradlew :app:testDebugUnitTest` on a trivial test | Green; U-STP-14 settled; versions pinned; log entry |
| P0.3 | `:domain` module | P0.2 | `domain/build.gradle.kts` (Kotlin JVM); `include(":domain")` in `settings.gradle.kts`; a build check that rejects any Android import | `./gradlew :domain:test` | Builds; zero Android imports |
| P0.4 | Pipeline split and ID assertions | P0.2 | Write `tools/update/preflight.py` and `tools/update/apply.py`; workflows for Zones 1 and 2 (owner pastes `.github/workflows/*.yml`); per-build-type package assertions; build types with placeholder IDs until OD-01; `DELETE.txt` if OD-07 is yes; ZIP caps; concurrency group | `T-CI-01..05`, `T-IDN-01` | All pass on a throwaway branch; criteria in 11.7 |
| P0.5 | Spike builds | P0.2 | `spike` build type; `app/src/spike/` with a Health Connect diagnostic screen (D01), a sensor shadow reader, a GPS harness for S3; a separate module `spikewriter/` with its own ID and `WRITE_STEPS` for D09; CI check that the release APK has no spike code | `./gradlew :app:assembleSpike`; `T-IDN-01` | Spike APK installs beside the prototype; release has no spike code |
| P0.6 | Documentation fixes | P0.1 | Correct `AGENTS.md` and `START_HERE.md` (stale items in V12P section 3), `docs/VERSIONS.md`; create `docs/ENGINEERING_DECISION_LOG.md` | review | Stale items listed in V12P are fixed; log exists |
| P0.7 | N04 owner check (carried from V11 P0.7) | prototype APK | Owner runs the N04 blur test on the phone and records GO or NO-GO | owner device | Decision recorded in `docs/log/` |
| P0.8 | Ledger and evidence templates | P0.1 | Create `AERUNO_HANDOFF/FEATURE_LEDGER.md` (34 rows, v1.2 form, section 17), `docs/log/_TEMPLATE.md` with the QA-10 fields | none | 34 rows present; template used by the first log |
| P0.9 | Gradle wrapper and Environment verification | P0.4 | Add `gradlew` and `gradle/wrapper/`; create environment `production-signing`; run `T-CI-ENV-01..03` (owner approves once) | the three tests | Outcome recorded; OD-08 can be decided |
| P0.10 | Guards | P0.4 | `tools/ci/deprecated_fit_guard.py`, `tools/ci/job_permissions_check.py` (T-CI-08); keep the key-file guard | `T-CI-06`, `T-CI-08` | Guards fail on seeded violations |

### P1. Domain core

- **Objective.** All rules that must be right independent of Android, as pure Kotlin with golden tests. **Why.** The most tested code in the project is the code that decides what the owner's data means. **Prerequisites.** P0.3. **Unblocks.** P2b, P3, P9 engines, everything that reads the day model, settings, import rules, authority or steps. **Ledger rows.** L3, L19, L15 (steps domain), L20, L22, L28.
- **Contracts.** The E12 day model (kept exactly: priority 1 closed `x=2`; 2 rest `x=1`, template or inserted; 3 completed run; 4 completed strength; 5 in progress; 6 ready; scheduled denominator excludes rest; concluded means scheduled and complete, or closed; closed stays in numerator and denominator; weeks are 7 programme-day indexes). Ports: `Clock`, `ZoneProvider`, repositories, `LocationSource`, `StepSource`. P1 sections 5 to 9 contracts for settings, IDs, classification, authority, export.
- **Tests and CI.** `./gradlew :domain:test` in `unit`; goldens from `tools/oracle/`. **Owner device checks.** None. **Acceptance.** E12 fixtures reproduce the approved numbers: 3 of 5 gives 15% (3/20), 4 of 5 completed strength 20% (4/20), a closed 4 of 5 day 20%, a manual rest 3 of 4 gives 16% (3/19); `MonthGrid` passes the cases in P1.6; every K row validator passes its boundary fixtures; ID vectors fixed. **Evidence.** CI run URLs; golden files. **Risks and rollback.** A wrong rule is fixed in one place and re-goldened; no UI depends on it yet. **Definition of Done.** P1.1 to P1.12 done. **Blocks the next phase until.** P1.1 to P1.4 for P2b; P1.8 to P1.11 for P3's provenance and settings tasks.

| ID | Task | Needs | Steps and paths | Tests, commands | Acceptance and evidence |
|---|---|---|---|---|---|
| P1.1 | `ProgrammeCalendar` | P0.3 | `D/calendar/`: programme day index to date (`plan.start + i`, P1 A7), weeks of 7 indexes, inserted rest handling | goldens vs Legacy for 12 plan shapes | Equal to the oracle on F01 to F04 |
| P1.2 | `DayStatusResolver` (E12) | P1.1 | `D/progress/`: the six-level priority above | fixtures from the approved G01 status | The four approved percentages reproduce; `T-STP-U20` dependency test |
| P1.3 | `ProgressMetrics` and streak | P1.2 | `D/progress/`: percentage, days done, streak per Legacy `stats()` and `streakNow()` (P1 8.4), injected `Clock` | oracle parity T-MIG-02 (part) | Exact on F04 |
| P1.4 | Models and ports | P0.3 | `D/model/`, `D/ports/`: `Clock`, `ZoneProvider`, repository interfaces, `LocationSource`, `StepSource` | compile and fake tests | No Android import |
| P1.5 | `Reschedule` | P1.1 | `D/calendar/`: insert and move rest days, `schedMap` rules | goldens | Equal to Legacy on F03 |
| P1.6 | `MonthGrid` | P1.1 | `D/calendar/`: Sunday to Saturday grid, real months, 29 Feb 2028, all 7 start weekdays, mid-month start, month and year crossing, dates outside the programme, DST in three zones | unit | All cases pass |
| P1.7 | Golden generator skeleton | P0.2 | `tools/oracle/run.js` loads Legacy engines in a Node `vm`, writes `domain/src/test/resources/golden/` | `node tools/oracle/run.js` | Reproducible output; `oracle-diff` job |
| P1.8 | Settings registry | P1.4 | `D/settings/`: `SettingDef`, the 16 typed keys, NS-01 to NS-07, DL keys, validators (P1 5.3 to 5.7) | `T-SET-01`, `T-SET-05` | Every K row validator tested at its boundaries |
| P1.9 | Importer pure functions | P1.4 | `D/importer/`: `planKey`, UUIDv5 IDs, canonical form and hashing, item classifier (P1 6.3, 6.5) | `T-PRV-01` golden vectors | Vectors fixed and committed |
| P1.10 | Authority classifier | P1.1 | `D/authority/`: `CutoffClassifier`, no-split check, restore matrix (P1 7.3, 7.7) | `T-ATR-01`, `T-ATR-02`, `T-ATR-05` | DST and midnight tables pass |
| P1.11 | Export format domain | P1.8, P1.9 | `D/exportfmt/`: manifest, DTOs, completeness registry, `formatVersion` readers (P1 9.3) | `T-SET-02`, `T-BAK-A4`, `T-BAK-A5` | Round-trip on fixtures |
| P1.12 | Steps domain | P1.4 | `D/steps/`: `StepSourcePolicy`, `StepSourceState`, `StepDayWriter` rules (replace-only, finalisation, write protection), sensor accounting by boot count and elapsed time, day ranges for any zone (12.2.6, 12.2.7) | `T-STP-U01..U20` | All 20 green |

### P2a. Shell and visual foundation

- **Objective.** The app shell, theme roles and visual components needed by every screen. **Why.** Design decisions already approved (Forest palette D9, G01) must be encoded once. **Prerequisites.** P0; S1 spike. **Unblocks.** P2b, P6, P9. **Ledger rows.** L28, L33, L30, L34.
- **Contracts.** Theme roles, Forest production palette, one test palette, FX levels (auto, full, lite, solid); navigation fixed (D11).
- **Tests and CI.** Compose UI tests; S1 harness; screenshot checks [U tool]. **Owner device checks.** S1 glass and blur on the owner phone. **Acceptance.** Components render on the owner phone at 60 fps in the S1 harness at the budget V11 I6 states [I]; fallback FX levels work. **Evidence.** Screenshots in `docs/log/`. **Risks and rollback.** Blur cost; fall back to `solid`. **Definition of Done.** P2a.1 to P2a.7 done. **Blocks the next phase until.** P2a.1 to P2a.3 for P2b.

| ID | Task | Needs | Steps and paths | Tests, device | Acceptance and evidence |
|---|---|---|---|---|---|
| P2a.1 | Theme roles and palettes | P0.3 | `A/ui/theme/`: roles, Forest, test palette | unit and preview | Both palettes switch by one flag |
| P2a.2 | `DisplayHero` | P2a.1 | `A/ui/components/` | Compose test | Matches G01 reference |
| P2a.3 | Glass and FX levels | S1 | `A/ui/fx/`: full, lite, solid, auto; Haze usage per S1 | S1 harness on the phone | Frame budget met per level |
| P2a.4 | `FloatingNav` | P2a.1 | `A/ui/nav/` | Compose test, S5 | Predictive back works |
| P2a.5 | `SessionPill` and `VoiceCue` | P2a.1 | `A/ui/components/` | Compose test | States render |
| P2a.6 | S1 harness | P0.5 | `app/src/spike/` | owner device | Result logged |
| P2a.7 | Move N02 to N04 test screens | P0.4 (`DELETE.txt` or replacement) | Move to the debug source set; remove from release | CI | Release APK has no test screens |

### P2b. Plan tracer

- **Objective.** One end-to-end Plan screen on seeded fake data. **Why.** It proves the UI architecture and the E12 rules together before persistence. **Prerequisites.** P1.1 to P1.4; P2a.1 to P2a.3. **Unblocks.** P4. **Ledger rows.** L3.
- **Contracts.** Unidirectional data flow; view model over ports; Weekly Rhythm (7 columns, trailing placeholders 0, 6 and 4 for 28, 29 and 31 day plans, D22); Task 1 and Task 2 as approved (O7).
- **Tests and CI.** View-model unit tests; Compose semantics tests. **Owner device checks.** Owner reviews the screen against the G01 HTML. **Acceptance.** Screen equals the approved Task 1 and 2 reference on three fixtures. **Evidence.** Screenshots; the owner's approval line. **Risks and rollback.** UI debt; the screen is replaceable behind the view model. **Definition of Done.** P2b.1 to P2b.6 done. **Blocks the next phase until.** The owner approves the tracer.

| ID | Task | Needs | Steps and paths | Tests, device | Acceptance and evidence |
|---|---|---|---|---|---|
| P2b.1 | `WeeklyRhythm` | P1.1, P2a.1 | `A/ui/plan/` | Compose | Placeholders 0, 6, 4 |
| P2b.2 | `SessionCard` | P1.2 | `A/ui/plan/` | Compose | Six statuses render |
| P2b.3 | `ProgressCard` | P1.3 | `A/ui/plan/` | Compose | Percentages from P1.2 |
| P2b.4 | Seeded fake ports | P1.4 | `app/src/test/…/fakes/` | unit | Used by view model |
| P2b.5 | Plan view model | P2b.4 | `A/ui/plan/PlanViewModel.kt` | view-model tests | State covers all days |
| P2b.6 | Owner review | P2b.1 to P2b.5 | Owner compares with G01 | owner device | Approval recorded |

### P3. Persistence and data foundation

- **Objective.** Room, DataStore, the single write path, snapshots and the export format, built to P1 sections 5 to 9. **Why.** Provenance, add-only import and backup cannot be retrofitted. **Prerequisites.** P1.4, P1.8 to P1.11, S4. **Unblocks.** P4, P5, P6, P7d, P9, P10a. **Ledger rows.** L22, L20 (format), L28.
- **Contracts.** P1 6.1 to 6.4 tables and provenance block; `aeruno.db` and `aeruno_routes.db`; cross-database protocol; `BackupBarrier`; manifest format.
- **Tests and CI.** `T-PRV-01..09`, `T-SET-01..04`, `T-BAK-A1..A5`, `T-BAK-A10`, `T-BAK-A11`; `export-completeness` job. **Owner device checks.** S-VAC and S-BOOT results on the owner phone. **Acceptance.** All listed tests green; schema JSON committed; no destructive migration; S-VAC, S-TRIG, S-BOOT outcomes recorded. **Evidence.** CI URLs; spike logs. **Risks and rollback.** A schema mistake is cheap now and expensive after AT; migrations tested from v1. **Definition of Done.** P3.1 to P3.10 done. **Blocks the next phase until.** P3.1, P3.2, P3.4 for P4; P3.3 before P5, P6, P7d.

| ID | Task | Needs | Steps and paths | Tests, device | Acceptance and evidence |
|---|---|---|---|---|---|
| P3.1 | Room v1: programme domain and infrastructure tables | P1.9 | `A/data/db/`: `programme`, `day_progress`, `day_edit`, `day_swap`, `import_job`, `authority`, `audit_event`, `backup_record`, `repair_job`, `repair_row_log`; provenance block; `exportSchema` | `MigrationTestHelper` | Schema JSON committed |
| P3.2 | Repositories and single write path | P3.1 | `A/data/repo/`; DAOs `internal`; architecture test (PRV-06) | `T-PRV-05` | Zero direct writes outside repositories |
| P3.3 | Remaining domain tables and routes DB | P3.1 | `set_log`, `rep_history`, `weight_log`, `body_log`, `fitness_test`, `daily_checkin`, readiness tables, `soreness`, `run_level_state`, `run`, `run_summary`, `steps_day` (12.2.9); `aeruno_routes.db` (`run_point`); cross-database protocol (P1 6.4) | `T-PRV-08` | Kill-between-steps recovery passes |
| P3.4 | DataStore and settings repository | P1.8 | `A/data/device/`: DL keys; `setting` table repository; bootstrap mirror only if S-BOOT says so | `T-SET-03`, `T-SET-06` | No portable key read from DataStore |
| P3.5 | `BackupBarrier` and snapshots (A1) | P3.3 | `A/backup/`: barrier, `VACUUM INTO` with fallback, retention (P1 9.2, 9.7) | `T-BAK-A2`, `T-BAK-A3`, `T-BAK-A11` | Pair consistent under writes |
| P3.6 | Export writer and reader, completeness guard | P1.11, P3.3 | `A/backup/export/`; CI job `export-completeness` | `T-SET-02`, `T-BAK-A1`, `T-BAK-A4`, `T-BAK-A5` | Round trip equals; guard fails on a seeded omission |
| P3.7 | Legacy parser dry run and fixtures | P1.9 | `D/importer/LegacyParser.kt` (read-only, counts and validation); `tools/fixtures/` generator for F01 to F12 | `T-MIG-01` | Hostile fixtures refused or sanitised |
| P3.8 | Clock and midnight rollover | P1.4 | `A/platform/clock/`: injected `Clock`, local-midnight signal, zone-change signal | unit | Signals tested with fakes |
| P3.9 | Spikes S-VAC, S-TRIG, S-BOOT | P3.3 | `app/src/spike/`; owner phone | owner device | Outcomes in `docs/log/`; PRV-07 decided |
| P3.10 | Migration harness | P3.1 | `app/src/androidTest/…/MigrationTest.kt` | instrumented | v1 to current passes |

### P4. Plan slice

- **Objective.** A real Plan on real persistence, the first importer (rehearsal only), and the production identity. **Why.** It proves the stack end to end and lets the owner start the usage inventory (G-USE). **Prerequisites.** P2b, P3.1 to P3.4, S5. **Unblocks.** P5, P7t, P9, P4.8's consumers. **Ledger rows.** L3, L10, L12 (if used), L20 (importer part), L22.
- **Contracts.** Programme domain tables (P1 6.1); importer REHEARSAL mode only (P1 6.5); identity per section 10; D11 navigation.
- **Tests and CI.** Repository tests, importer tests `T-MIG-01`, `T-PRV-01..04`, `T-IDN-02..05`. **Owner device checks.** Plan, Day Actions and Calendar on the phone; first release APK install (P4.8). **Acceptance.** The Plan shows an imported redacted fixture exactly as Legacy shows it (programme percentage and day statuses equal, T-MIG-02 part); production-ID release APK installs and the identity screen shows the production digest. **Evidence.** CI URLs; screenshots; the owner's OD-01 and OD-02 records. **Risks and rollback.** Importer defects are contained by REHEARSAL mode (disposable data). **Definition of Done.** P4.1 to P4.9 done. **Blocks the next phase until.** P4.3 and P4.4 for P5 and P6; P4.8 before any real data and before P10a.

| ID | Task | Needs | Steps and paths | Tests, device | Acceptance and evidence |
|---|---|---|---|---|---|
| P4.1 | Exercise database port | P3.1 | `D/exdb/` port of the Legacy exercise database with goldens | `LEG/tests/exdb.test.js` goldens | Equal on all entries |
| P4.2 | Default plan seed | P4.1 | `A/data/seed/` | unit | Default plan present on first run |
| P4.3 | Plan screen on Room | P2b, P3.2 | `A/ui/plan/` wired to repositories | UI test | Same output as the tracer on the same data |
| P4.4 | Day Actions | P4.3 | `A/ui/plan/actions/`: mark, rest, close day (E12), swap entry point (L12 only if used) | UI and unit | Statuses obey P1.2 |
| P4.5 | Manage Plan | P4.4 | `A/ui/plan/manage/`. Form per D12 when decided; until then the minimal V11 P4.5 version | UI | Reschedule per P1.5 |
| P4.6 | Full Plan Calendar | P1.6, P4.3 | `A/ui/plan/calendar/` | UI and MonthGrid tests | All P1.6 cases render |
| P4.7 | First importer path (REHEARSAL) | P3.7, P1.9, P4.3 | `A/data/importer/`: SAF file pick, dry run, preview, programme-domain import in REHEARSAL mode, "TEST DATA" marker (ATR-02) | `T-MIG-01`, `T-PRV-01..04` | Imported fixture equals Legacy view; re-import writes 0 rows |
| P4.8 | **Production identity in use** | P4.7, OD-01, OD-02, P0.9 | Set the production ID and key (section 10); `release.yml` Zone 4; `A/platform/identity/IdentityGuard.kt`; `docs/IDENTITY.md`; first signed release APK installed on the phone | `T-IDN-02..05`, `T-CI-07` | Digest equals the registry; `AT_ALLOWED` true only in release. **Waits for OD-01 and OD-02** |
| P4.9 | Usage inventory, first pass (G-USE) | P4.3 | Owner marks each of the 34 ledger rows used, unused or unsure in `AERUNO_HANDOFF/FEATURE_LEDGER.md` | owner | Every row has a mark; used-but-missing rows listed |

### P5. Workout session

- **Objective.** Log a strength session end to end, with correct progression. **Why.** It is the most used feature and feeds progression and PRs. **Prerequisites.** P4.3, P4.4, P3.3. **Unblocks.** P7t, P8, P9 engines' consumers, P10a. **Ledger rows.** L7, L8, L10, L12, L33.
- **Contracts.** `SessionEngine` state machine; `set_log` rows with provenance; progression engine ported with goldens (`LEG/web/js/features/loads.js`).
- **Tests and CI.** `LEG/tests/loads.test.js` goldens in the oracle; session recovery tests. **Owner device checks.** A full session with the screen off, an incoming call, and process death. **Acceptance.** Progression output equals the oracle on F06; a session survives process death with every set logged. **Evidence.** CI URLs; device log. **Risks and rollback.** Timer reliability across Doze; mitigation in P5.4. **Definition of Done.** P5.1 to P5.8 done. **Blocks the next phase until.** P5.1 to P5.3 for P7t and P8.

| ID | Task | Needs | Steps and paths | Tests, device | Acceptance and evidence |
|---|---|---|---|---|---|
| P5.1 | `SessionEngine` | P1.2 | `D/session/` | unit | States and transitions tested |
| P5.2 | Set logging | P3.3, P5.1 | `A/data/repo/SetLogRepository.kt`; UI | UI and repository tests | Rows carry provenance |
| P5.3 | Progression, loads, PRs | P1.7 | `D/loads/` port of `AxLoads` | oracle goldens | Equal on F06 |
| P5.4 | Timers, rest cues, wake lock; foreground-service decision | P5.1 | `A/platform/timer/`; use inexact, allow-while-idle alarms (V11 F6); a service only if Doze testing shows lateness [U] | device: screen-off 10 min rest timer | Rest cue within a stated tolerance logged |
| P5.5 | `SessionPill` integration | P2a.5, P5.1 | `A/ui/session/` | UI | Pill visible across tabs |
| P5.6 | Session recovery | P5.2 | Restore an unfinished session after process death | instrumented | No set lost |
| P5.7 | Exercise library UI | P4.1 | `A/ui/library/` | UI | Search and detail work |
| P5.8 | Swap exercise (only if G-USE says used) | P4.4 | `day_swap` rows; `A/ui/plan/swap/` | UI | Swap survives restart; AL01 disposition applied |

### P6. Running

- **Objective.** Record, recover, summarise and export a run, within T1 to T4. **Why.** It carries the highest data-loss risk. **Prerequisites.** P3.3, P2a, S3. **Unblocks.** P7t, P8, P10a. **Ledger rows.** L13, L14, L25.
- **Contracts.** 12.1; event-sourced run; `run`, `run_summary` in `aeruno.db`, `run_point` in `aeruno_routes.db`; privacy per P1 9.3.
- **Tests and CI.** `T-GPS-01..06`, goldens from `LEG/tests/gps_sim.js`. **Owner device checks.** The S3 protocol (V11 I2). **Acceptance.** T1 to T4 met for the classes they apply to; a 30 minute screen-off run without gaps; recovery sheet for every class. **Evidence.** CI URLs; S3 logs; screenshots. **Risks and rollback.** OEM kills; gaps are shown, never hidden. **Definition of Done.** P6.1 to P6.10 done. **Blocks the next phase until.** P6.1 to P6.6 for P7t.

| ID | Task | Needs | Steps and paths | Tests, device | Acceptance and evidence |
|---|---|---|---|---|---|
| P6.1 | `RunTrackFilter` port | P1.7 | `D/run/` from `RunTrack.java` | goldens | Within 1e-6 on gps_sim tracks |
| P6.2 | `RunMath`: splits, best efforts, PRs | P6.1 | `D/run/`; best-effort distances as `axCleanRsum` (P1 8.4) | goldens | Equal to the oracle |
| P6.3 | `LocationSource` and GPX replay | P1.4 | `A/platform/location/`, `app/src/test/…/GpxReplaySource.kt` | unit | Deterministic replay |
| P6.4 | Event log, checkpoints, heartbeat | P3.3, P6.3 | `D/run/`, `A/data/repo/RunRepository.kt` | `T-GPS-02`, `T-GPS-05` | T1 and T4 met |
| P6.5 | `RunService` | P6.4 | `A/platform/run/`: foreground service type `location`; manifest permissions | instrumented | Starts only from visible UI |
| P6.6 | Interruption classes 1 to 10 and recovery sheet | P6.5 | `A/ui/run/recovery/` | `T-GPS-06`, S3 | F7a table filled with observed behaviour |
| P6.7 | Run UI | P2a, P6.5 | `A/ui/run/` | UI | All states render |
| P6.8 | Summary, route, GPX export | P6.2, P6.4 | `A/ui/run/summary/`; GPX out | UI, `T-GPS-05` | Export equals persisted points |
| P6.9 | Voice cues (L25) | P6.5 | `A/platform/voice/` | device | Cues at each km (K10) |
| P6.10 | S3 device protocol and T1 to T4 evidence | P6.6 | Owner runs the protocol | owner device | Results logged; T1 to T4 reported |

### P7. Steps and Today

- **Objective.** Daily steps from Health Connect, with a fallback only if evidence supports one, and the Today screen. **Why.** Owner requirement [OR] and the lowest-risk path to accurate totals without an always-on service. **Prerequisites.** P0.5, P0.10, P1.12, P3.3. **Unblocks.** P8, P10a (history and arming), widgets later. **Ledger rows.** L1, L15, L19 (step goal), L23 (goal alert).
- **Split for the graph (section 14).** **P7d** = P7.1 to P7.6 and P7.9 (data layer). **P7t** = P7.7, P7.8, P7.10 (Today and evidence).
- **Contracts.** Section 12.2: `StepSource` port, `StepSourcePolicy`, rules STP-04 to STP-21, `steps_day` (12.2.9), permissions (12.2.5), failure table (12.2.10), AT extension (12.2.11). **No deprecated Google Fit API** (STP-01 to STP-03).
- **Tests and CI.** `T-STP-U01..U20`, `deprecated-fit-guard`. **Owner device checks.** `T-STP-D01..D17` (13.3). **Acceptance.** The nine criteria in 12.2.14. **Evidence.** CI URLs; device logs per QA-10; the S2 summary and the owner's OD-03, OD-04, OD-05 records. **Risks and rollback.** Sideloaded builds may not obtain the Health Connect grant (U-STP-03): then Health Connect is unusable for this distribution and OD-03 becomes urgent; the adapters sit behind a port and a preference (12.2.14). **Definition of Done.** P7.1 to P7.10 done, or explicitly recorded "not built" with the evidence (P7.5, P7.6). **Blocks the next phase until.** P7.1 and P7.2 for P7.4; P7.4 for P8; P7.9 before P10a.11.

| ID | Task | Needs | Steps and paths | Tests, device | Acceptance and evidence |
|---|---|---|---|---|---|
| P7.1 | Run S2 and S2h; decision record | P0.5, P1.12 | Owner runs `T-STP-D01` to `D14` on the spike build; summary in `docs/log/S2-summary.md`; owner decides OD-03, OD-04 and OD-05 | device | All logged with classification; decisions recorded or Health-Connect-only interim recorded. **Waits for the owner** |
| P7.2 | Health Connect adapter | P1.12, P0.2 | `A/platform/steps/HealthConnectGateway.kt` (thin interface) and `HealthConnectStepSource.kt`: `getSdkStatus`, extension check, permission contract, `aggregate()` per day; manifest `<queries>`, `READ_STEPS`, rationale activity and alias; no `readRecords` sum, no write | `T-STP-U08`, `T-STP-U16`, `T-STP-U17`; emulator API 34 permission flow [U] | Adapter equals the fake's contract; guard green |
| P7.3 | Permission, rationale and status UI | P7.2 | `A/ui/steps/`: explanation sheet, rationale screen, Me status row, every message of 12.2.10, link to Health Connect settings | UI tests; `T-STP-D07` | Each state renders; text states what is read, why, that it stays on the device, how to revoke |
| P7.4 | `steps_day` repository and `StepsCoordinator` | P3.3, P7.2, P3.8 | `A/data/repo/StepsRepository.kt`, `A/platform/steps/StepsCoordinator.kt`: foreground, day-change and permission-change reads; STP-05 to STP-12, STP-16 | `T-STP-U09..U15`; device `T-STP-D11` | Replace-only, finalisation and write protection proven |
| P7.5 | Fallback adapter (**conditional on OD-03**) | P7.1, OD-03 | Build only the chosen path: `SensorStepSource` with `StepService` (option A) or snapshot reads (option C), or none. STP-21 boot detection. If OD-03 is "none", record "not built" | `T-STP-U01..U07`; device `D04` to `D06`, `D13` | Evidence meets the decision rule in 12.2.8, or the task is closed "not built" |
| P7.6 | Recording API spike S2r (**conditional**) | P7.1, OD-03 allows the spike | `app/src/spike/` only; `T-STP-D15`; no production code unless approved and `docs/log/OD-03-approved.md` exists (STP-02) | device | Evidence logged; nothing ships |
| P7.7 | Today screen | P4.3, P5.2, P6.7, P7.4 | `A/ui/today/` with the step card, source label (STP-20), no-data state | UI | All states render; "no data" is never shown as 0 |
| P7.8 | Goal-reached alert | P7.4, P3.4 | Notification when the goal (K40) is crossed on a foreground refresh; background read only if OD-05 is yes | unit; device | Alert once per day; permission denial handled |
| P7.9 | AT arming and `step_baseline` extension | P7.4, P1.10 | Additive fields in `D/authority/`; `A/platform/steps/ArmingCheck.kt` (ATC-11 extended) | unit; `T-STP-D17` | Check passes in a rehearsal; late arming stores `partial` |
| P7.10 | Device protocols logged; gate report | P7.1 to P7.9 | Complete `T-STP-D01..D17` log; list remaining [U] (U-STP-01 to 14) | owner device | Report attached to the gate; acceptance 1 to 9 of 12.2.14 |

### P8. Progress and history

- **Objective.** History-dependent screens whose values are correct before AT. **Why.** D24 and the prompt: PRs, progression, readiness, streaks and trends must be right before the transfer. **Prerequisites.** P5.3, P6.2, P7.4. **Unblocks.** P10a, ATC-07. **Ledger rows.** L16, L19, L14 (PR lists); L17 and L18 only if G-USE says used.
- **Contracts.** Derived values come from `:domain` engines (P1 8.4); nothing is stored as authoritative (PRV-08).
- **Tests and CI.** Oracle parity `T-MIG-02` on F01 to F09. **Owner device checks.** Compare the parity sheet with Legacy's screens (P8.5). **Acceptance.** Integers exact, floats within 1e-9 relative on all fixtures. **Evidence.** Oracle diff output. **Risks and rollback.** A wrong derivation is fixed in the engine and re-goldened; no data changes. **Definition of Done.** P8.1 to P8.5 done. **Blocks the next phase until.** P8.5.

| ID | Task | Needs | Steps and paths | Tests, device | Acceptance and evidence |
|---|---|---|---|---|---|
| P8.1 | History list and detail | P5.2, P6.8 | `A/ui/history/` | UI | Entries match the fixtures |
| P8.2 | Trends | P6.2, P7.4, P5.3 | `A/ui/progress/`: runs, body, fitness, steps, loads | oracle parity | Equal to the oracle |
| P8.3 | Streaks and goals | P1.3, P7.4 | `A/ui/progress/` using `ProgressMetrics`; step goal K40 | `T-MIG-02` | Streak equals Legacy on F04 |
| P8.4 | PR screens | P6.2, P5.3 | `A/ui/progress/prs/` | oracle parity | PR list equals the oracle |
| P8.5 | Parity sheet | P8.1 to P8.4 | `A/ui/data/ParitySheet.kt`: programme percentage, streak, PRs, readiness today, step totals (ATC-07) | owner device | The sheet equals Legacy's screens on the redacted export |

### P9. Profile, settings, onboarding and engines

- **Objective.** Everything the owner configures, plus the Legacy engines that shape plans, level and readiness, plus the Layer A manual and scheduled export screens. **Why.** These engines and settings determine history parity and are needed before AT. **Prerequisites.** P1 (engines need only P1.7), P3, P4, P2a; P7.3 for P9.9 only. **Unblocks.** P10a. **Ledger rows.** L2, L4, L5, L6, L20, L23, L28 (L29 later).
- **Contracts.** Settings registry (P1 5.5, 5.7); engines with goldens: `plangen`, `levelcalc`, `retest`, `coachcalc`, `readiness`, `nudges`; profile ranges `ht` 100–230 cm, `wt` 30–250 kg, `levels` 0–5, `days` 2–6, `mins` 20–90, `weeks` 4–12 [V `LEG/docs/onboarding/02_DATA_MODEL.md`]; backup contracts P1 9.3 and 9.4.
- **Tests and CI.** `T-SET-04`, `T-SET-07`, `T-BAK-A1`, `T-BAK-A6`, `T-BAK-A7`, `T-BAK-A8`, oracle goldens. **Owner device checks.** Change every setting, export, clear data, restore, compare (P1 5.11); scheduled export on the phone. **Acceptance.** Every K setting round-trips; engines equal the oracle on F01 to F09; at least one verified complete export from a production-ID build. **Evidence.** CI URLs; device log. **Risks and rollback.** Engine drift; goldens catch it. **Definition of Done.** P9.1 to P9.11 done. **Blocks the next phase until.** P9.3 to P9.6 and P9.10, P9.11 for P10a.

| ID | Task | Needs | Steps and paths | Tests, device | Acceptance and evidence |
|---|---|---|---|---|---|
| P9.1 | Profile validation and repository | P1.8, P3.3 | `D/profile/` port of the profile cleaner; `A/data/repo/ProfileRepository.kt` | `LEG/tests/profile.test.js` goldens | Ranges enforced |
| P9.2 | Onboarding wizard | P9.1, P2a | `A/ui/onboarding/`; sets NS-01 | UI | Completes once; restores without repeating |
| P9.3 | Plan generator, level and retest engines | P1.7 | `D/plangen/`, `D/levelcalc/`, `D/retest/` | `plangen`, `levelcalc`, `retest` goldens; `T-MIG-06` | Equal to the oracle |
| P9.4 | Plan builder and `vplan` | P9.3, P4.3 | `A/ui/plan/builder/`; `D/plan/Vplan.kt` | UI, goldens | Valid plans only |
| P9.5 | Smart Week | P9.3 | `D/coach/` port of `coachcalc` | `LEG/tests/coachcalc.test.js` | Equal to the oracle |
| P9.6 | Readiness and check-in | P9.3, P3.3 | `D/readiness/`; `A/ui/readiness/`; K01, K29, K36 to K38 | oracle | Equal on F07 |
| P9.7 | Reminders and nudges | P3.4 | `A/platform/reminder/`: K28, K15; re-arm per P1 5.8; alarm kind chosen by device test [U] | `nudges` goldens; device | Fires once at `reminder.time`; re-armed after restore |
| P9.8 | Me settings UI | P3.4, P2a.3 | `A/ui/me/settings/` for K02 to K24, K28, FX level, reduce motion | UI; `T-SET-04` | Round trip equal |
| P9.9 | Steps settings UI | P7.3, P3.4 | `A/ui/me/steps/`: `steps.source_preference` (NS-07), state, actions | UI | Preference changes the policy result (`T-STP-U18`) |
| P9.10 | Me, Data: manual export, import and restore preview | P3.6, P4.7 | `A/ui/me/data/`: export with the route choice (NS-04), import (REHEARSAL until AT), restore preview, backup card | `T-BAK-A1`, `T-BAK-A8` | Export "Verified" with hash |
| P9.11 | Scheduled export (A3) | P3.5, P3.6 | `A/backup/schedule/`: SAF folder, WorkManager, freshness, retention, G-PRIV choice screen (NS-05) | `T-BAK-A6`, `T-BAK-A7`; device | Three verified files on the phone over normal use (supplementary) |

### P10a. Data complete before Authority Transfer

- **Objective.** Import every required entity and setting with proven fidelity, build the transfer tooling, and prove restore. **Why.** D24: all data and derived history needed for correct PRs, progression, readiness, streaks, trends and history-dependent screens must move before AT. **Prerequisites.** P3, P5, P6, P7t, P8, P9, P4.8, S-REAL, S-RECOV. **Unblocks.** SG-AT and PAT. **Ledger rows.** L20, L22, L28 and every row whose data is imported (L2, L7, L13 to L16, L19).
- **Contracts.** P1 sections 6 to 9 in full; P1 M01 to M21, K, UK, AL registers; ATC-01 to ATC-13 (ATC-11 extended, 12.2.11); steps import of K39 (12.2.11).
- **Tests and CI.** `T-MIG-01..10`, `T-PRV-01..09`, `T-ATR-01..08`, `T-BAK-A1..A11`, `T-BAK-B1..B8`, `T-STP-U19`, `oracle-diff`. **Owner device checks.** RF1 parity; AT rehearsal on the production build; independent restore tests. **Acceptance.** All listed tests green or logged; 64 K, UK and AL rows have approved dispositions (G-DISP); RF1 report shows zero invalid items and zero silent drops; a full AT rehearsal passes every checklist item; re-import writes zero rows. **Evidence.** Oracle diffs; RF1 counts report; the G-DISP record; the audit export from the rehearsal. **Risks and rollback.** Real data differs from fixtures (R-REAL); before AT everything is disposable and can be reset. **Definition of Done.** P10a.1 to P10a.11 done and SG-AT conditions (section 16) green. **Blocks the next phase until.** SG-AT and G-AT.

| ID | Task | Needs | Steps and paths | Tests, device | Acceptance and evidence |
|---|---|---|---|---|---|
| P10a.1 | Complete importer | P3.7, P4.7 | `A/data/importer/`, `D/importer/`: M01 to M21, K and UK rows, unknown keys to `import_meta`, **K39 to `steps_day`** (`origin = legacy_import`); modes REHEARSAL, AT_BASELINE, STANDARD | `T-MIG-01`, `T-MIG-04`, `T-MIG-08`, `T-STP-U19` | Every key typed, raw-preserved or reported |
| P10a.2 | Oracle harness complete | P1.7, P8 | `tools/oracle/`: goldens for all derived values (P1 8.4) | `T-MIG-02`, `T-MIG-06` | Parity on F01 to F09 |
| P10a.3 | Fixtures F01 to F12, RF1 tooling, S-REAL | P3.7 | `tools/fixtures/`, `tools/redact/`; owner creates RF1 privately and runs the parity | `T-MIG-07`, `T-MIG-09`, `T-MIG-10` | `rf1.expected.json` committed (counts only); owner's parity result logged |
| P10a.4 | Loss disclosure and G-DISP | P10a.1, S-RECOV | `A/ui/me/data/LossPreview.kt` lists each K, UK, AL row and requires acknowledgement; S-RECOV outcome fixes the RECOVERY options | `T-MIG-05` | The owner's recorded approvals cover all 64 rows |
| P10a.5 | AT wizard, baseline importer, receipt | P10a.1, P4.8, P1.10 | `A/ui/me/authority/`, `A/data/authority/`: ATC-01 to ATC-13, staged import, verify, commit, receipt (P1 7.5) | `T-ATR-03`, `T-ATR-04`, `T-ATR-07`; owner rehearsal with F01 to F09 on the production build (feeds SG-BETA-05) | Injected failures roll back to `PRE_AT`; the rehearsal passes every checklist item that applies to fixtures |
| P10a.6 | Undo and controlled repair | P10a.1 | `A/data/importer/Undo.kt`, `Repair.kt` (REP-01 to REP-11) | `T-PRV-02..04`, `T-PRV-07` | Native edits survive |
| P10a.7 | Restore protocol and authority matrix | P1.10, P3.5, P3.6 | `A/backup/restore/`: staging, validation, journalled swap, matrix (P1 7.7) | `T-ATR-05`, `T-ATR-06`, `T-BAK-A9`, `T-BAK-A10` | Blocked and allowed cases exact |
| P10a.8 | Layer B payload and rules | P3.6, P10a.7 | `A/backup/auto/`: payload writer, `res/xml/data_extraction_rules.xml`, manifest `allowBackup="true"` **only together with the rules**, first-launch restore offer (P1 9.5) | `T-BAK-B7`; device B1 to B8, S-QUOTA | Payload within the size budget; outcomes recorded |
| P10a.9 | Independent restore evidence | P10a.7, P10a.8 | Run `T-BAK-A1..A11` and `T-BAK-B1..B8` on the production build; each layer with the other removed | owner device | Results logged; Layer B labelled unproven if B3 fails |
| P10a.10 | Usage inventory closed (G-USE); ledger classification | P4.9 | Owner finishes the 34-row inventory; used-but-missing capabilities are built, or the owner agrees to pause them | owner | No unresolved used-but-missing row |
| P10a.11 | AT rehearsal on the production build, with step arming | P10a.5 to P10a.10, P7.9 | Full steps 1 to 10 of P1 7.5 with RF1, including the extended ATC-11 check, then "Reset test data" | owner device; `T-STP-D17` | Every ATC item recorded; the audit export attached |

### PAT. Authority Transfer (owner-run event)

Not a development phase. It runs only after SG-AT is green and the owner has decided G-AT with the cutoff date. The procedure is P1 section 7.5. **Objective.** Move the system of record once. **Prerequisites.** SG-AT, G-AT. **Unblocks.** SG-NB, P10b. **Acceptance.** `authority.state = AUTHORITATIVE`, zero split items, parity sheet equals Legacy, receipt and two Legacy copies archived. **Rollback.** Before the commit: nothing to undo (P1 7.8). After: fix forward.

| ID | Task | Needs | Steps | Evidence |
|---|---|---|---|---|
| PAT.1 | Freeze Legacy; final export; two independent copies | G-AT | P1 7.5 steps 1 and 2; record SHA-256 | Two locations and the hash |
| PAT.2 | Run the wizard on the production build | PAT.1 | P1 7.5 steps 3 to 9 | Receipt, audit export |
| PAT.3 | Post-AT verification | PAT.2 | Parity sheet again; first snapshot, export and scheduled run; steps armed and counting from the cutoff; Legacy background tracking stopped (ATC-12) | Log entry |
| PAT.4 | Record | PAT.3 | Decision log, ledger update, G-AT note | `docs/ENGINEERING_DECISION_LOG.md` |

### P10b. Post-AT add-only supplements

- **Objective.** Import only late or non-essential items, add-only. **Why.** P1 section 8.5: some items are genuinely later, and none may overwrite Native data. **Prerequisites.** PAT. **Unblocks.** SG-NB. **Ledger rows.** Those named by each item. **Tests.** `T-PRV-02`, `T-ATR-08`, `T-BAK-A8`. **Acceptance.** Every item meets all five entry criteria PB-1 to PB-5 and its own fixtures; zero Native rows change. **Rollback.** Undo by batch (REP-08 to REP-11). **Definition of Done.** Items approved by the owner are done; items not approved stay in the catalogue.

| ID | Task | Needs | Steps | Acceptance |
|---|---|---|---|---|
| P10b.1 | Recovery imports (AL01 history, AL03 day totals) | S-RECOV yes, G-DISP approval | `A/data/importer/Recovery.kt`, add-only | PB-1 to PB-5 met |
| P10b.2 | `POST_CUTOFF_ADOPT` tooling | PAT | Per-item approval, preconditions (P1 7.6) | `T-ATR-08` |
| P10b.3 | Route re-attach | PAT | From a complete export by deterministic run ID (P1 9.6) | `T-BAK-A8` |
| P10b.4 | Typed adoption of raw values | the feature exists | K15, K09, K13, K20, UK02 into settings only where no Native row exists | No Native row changed |

### P11. Optional extras (owner choice, D7)

Each row is built, or dropped, only if the owner approves it ([OPEN], D7; D14 forbids silent drops) after SG-NB. A row that needs data uses data already imported (no new import).

| ID | Candidate | Ledger | V11 proposal | Depends on |
|---|---|---|---|---|
| P11.1 | Hands-free player | L9 | LATER | P5, P6.9 |
| P11.2 | Online library | L11 | LATER | P5.7; AL08 |
| P11.3 | Body map and heat | L17 | LATER | P9.6, UK02 |
| P11.4 | Weekly review card | L18 | LATER | P8 |
| P11.5 | Widgets (read `steps_day`, never a step source) | L24 | LATER | P7.4, K09 |
| P11.6 | App icon picker | L26 | DROP proposed | none |
| P11.7 | Run weather | L27 | LATER | P6 |
| P11.8 | Help layer | L29 | LATER | P9 |
| P11.9 | File sync | L21 | DROP proposed (replaced by Layer A) | none |
| P11.10 | Offline and PWA behaviour of the Legacy web app | L31 | DROP proposed (Native is offline-first by design) | none |

### P12. Hardening and Release 1 candidate

- **Objective.** Make the product dependable and prove it. **Why.** The release candidate is the last build before Legacy cutover acceptance. **Prerequisites.** SG-NB, P11 decisions. **Unblocks.** SG-R1C, SG-CUT, SG-RET. **Ledger rows.** All 34 (closure).
- **Contracts.** Disclosures for health data, location and notifications; Android 12 and 13 support statement (OD-10).
- **Tests and CI.** Accessibility, performance, lifecycle, upgrade (13.4); full device protocols re-run on the release build. **Owner device checks.** Two-week observation on the release candidate (D25 requires an observation period before cutover acceptance). **Acceptance.** Section 16 conditions for SG-R1C. **Evidence.** Logs; ledger with 34 dispositions. **Risks and rollback.** A late finding is fixed forward; the decision log records it. **Definition of Done.** P12.1 to P12.10 done. **Blocks the next phase until.** SG-R1C.

| ID | Task | Needs | Steps | Acceptance |
|---|---|---|---|---|
| P12.1 | Accessibility | P9 | TalkBack, large font, contrast, reduce motion (V11 I7) | Checklist passes |
| P12.2 | Performance and battery | P7, P6 | V11 I6 budgets; `T-STP-D13` on the release build | Within budgets |
| P12.3 | Lifecycle and upgrade tests | P10a | Install over the previous build with the same key; Room migration from v1 | Data intact |
| P12.4 | Privacy and permission disclosures | P7.3, P6.5 | In-app text for steps, location, notifications, backup; no background location | Reviewed by the owner |
| P12.5 | Android 12 and 13 support statement | OD-10 | Record "supported, device-unverified" or the tested result | Statement in `docs/` |
| P12.6 | Release pipeline dry run | P4.8 | Zone 4 on the candidate; digest check | `T-CI-07` |
| P12.7 | Ledger closure | P10a.10 | All 34 rows with a disposition and parity evidence (D25) | No open row |
| P12.8 | Cutover plan and observation protocol | P12.7 | Written protocol; owner uses Native only | Observation log |
| P12.9 | Retirement checklist | P12.7 | Two independent archives of the final Legacy exports; Native backup and restore verified; golden oracle kept | Checklist complete |
| P12.10 | Freeze | all | Freeze v1.2; later findings go to `docs/ENGINEERING_DECISION_LOG.md` unless architecture, safety, data integrity, authority or the critical path changes | Freeze note |

---

## 16. Stages and gates

**Objective.** Turn the four product stages of V12P section 1 into seven separate, measurable gates, so that nothing moves forward on a hope. **Why.** D24 and D25 make the data move and the Legacy retirement separate, irreversible-in-practice events. Each needs its own evidence. **Unblocks.** Every owner decision that waits for a gate, and the milestone plan. **Needed by.** SG-PRE as soon as P0 closes.

### 16.1 Four stages and seven gates

| Product stage (V12P section 1) | Gates in that stage | Data authority |
|---|---|---|
| 1. Native Beta with Authority Transfer | **SG-PRE** disposable pre-AT builds, **SG-BETA** Beta readiness, **SG-AT** Authority Transfer, **SG-NB** post-AT Native-only Beta | Legacy is authoritative and Native data is disposable until the transfer. After PAT, Native owns all new data |
| 2. Release 1 candidate | **SG-R1C** | Native authoritative |
| 3. Cutover acceptance | **SG-CUT** | Native authoritative; Legacy frozen |
| 4. Legacy retirement | **SG-RET** | Native authoritative; Legacy archived, then removed |

**Rules.** A gate passes only when every condition is met and evidenced (QA-02, QA-10). There are no partial passes and no waivers except by the owner's recorded decision (QA-06). A failed gate returns to the phase that owns the failing condition. Gate reports live in `docs/log/` and list every [U] still open. **No gate contains a workout or run quota** (QA-01). Owner decisions marked [OPEN] are never resolved by a gate; the gate names the decision it waits for.

### 16.2 Gate conditions

**SG-PRE: disposable pre-AT builds** (after P0).

| ID | Condition |
|---|---|
| SG-PRE-01 | P0.1 to P0.6, P0.8 and P0.10 done; P0.9 recorded (Environment works, or key custody falls back to option B) |
| SG-PRE-02 | `unit` green on `main`; `deprecated-fit-guard` and the job-permission check green |
| SG-PRE-03 | Build types exist; `AT_ALLOWED` is false outside `release` (`T-IDN-03`) |
| SG-PRE-04 | Every phone build holds disposable data and shows "PRE-AT · TEST DATA" once the importer exists (ATR-02); no real export is imported before the production-ID build (P4.8) exists |
| SG-PRE-05 | The open-decision list (front matter and section 19) has been reviewed; none was resolved by default |

**SG-BETA: Beta readiness** (inside P10a, after P10a.1 to P10a.7).

| ID | Condition |
|---|---|
| SG-BETA-01 | P1 to P9 done for the Beta scope: Plan, strength session, run with GPX and recovery, steps, Today, progress basics, Me basics, reminders, manual export and restore. LATER rows only if the owner chose them |
| SG-BETA-02 | Production identity in force (P4.8); `T-IDN-01..05` pass; OD-01 and OD-02 recorded |
| SG-BETA-03 | Green: `T-SET-01..08`, `T-PRV-01..09` (`T-PRV-06` only if S-TRIG passed), `T-ATR-01..08`, `T-MIG-01..08`, `T-GPS-01..06`, `T-STP-U01..U20`, `T-CI-01..08`, `T-CI-ENV-01..03` |
| SG-BETA-04 | Layer A snapshots and manual export with restore verified on the production build: `T-BAK-A1..A5`, `A9..A11` |
| SG-BETA-05 | One full AT rehearsal on the production build with fixtures F01 to F09: every checklist item that applies passes; "Reset test data" works |
| SG-BETA-06 | Device protocols logged: S3 (T1 to T4) and `T-STP-D01..D14`. OD-03 decided, or the Health-Connect-only interim recorded with the evidence (P7.1, P7.10) |
| SG-BETA-07 | Steps: the source in use on the production build is Health Connect or "unavailable" with the reason recorded; no overlapping totals (`T-STP-D10`) |
| SG-BETA-08 | Every remaining [U] is listed with its test or the owner's acceptance |

**SG-AT: Authority Transfer.**

| ID | Condition |
|---|---|
| SG-AT-01 | SG-BETA green and unchanged since |
| SG-AT-02 | P10a done: `T-MIG-01..10` including the owner-run RF1 parity (`T-MIG-09`); `T-PRV`, `T-ATR`, `T-BAK-A1..A11` logged; S-VAC and S-QUOTA outcomes recorded |
| SG-AT-03 | G-DISP: all 64 K, UK and AL rows approved, and the absent and lossy items acknowledged |
| SG-AT-04 | G-USE complete across the 34 ledger rows; every used-but-missing capability is built, or the owner agreed to pause it |
| SG-AT-05 | G-PRIV recorded per channel; scheduled export has produced at least 3 verified files on the owner's phone (supplementary evidence); at least one verified `complete = true` export exists (ATC-09) |
| SG-AT-06 | Independent restore evidence for both layers (P10a.9). Layer B is labelled proven only if `T-BAK-B3` passed |
| SG-AT-07 | Step arming: the extended ATC-11 check passes in the final rehearsal (`T-STP-D17`); OD-06 (the gap rule) decided |
| SG-AT-08 | Key custody verified: two offline encrypted copies (owner attestation); the production certificate digest matches `PRODUCTION_CERT_SHA256` |
| SG-AT-09 | OD-01, OD-02, OD-04, OD-05, OD-06, OD-09 decided; OD-03 decided if a fallback is needed; any not decided is explicitly accepted as not blocking, in writing |
| SG-AT-10 | Zero open defects in import fidelity, provenance, authority or restore; zero split items in the final export's dry run |
| SG-AT-11 | G-AT: the owner's approval and the cutoff date, recorded |

**SG-NB: post-AT Native-only Beta** (after PAT).

| ID | Condition |
|---|---|
| SG-NB-01 | PAT done; `authority.state = AUTHORITATIVE`; receipt and two Legacy copies archived |
| SG-NB-02 | The parity sheet after AT equals Legacy's screens for imported history |
| SG-NB-03 | A post-AT snapshot, a manual export and one scheduled export verified; a restore test and the authority matrix (`T-ATR-05`) re-run after AT |
| SG-NB-04 | STANDARD imports are add-only: `T-PRV-02` and `T-ATR-08` re-run; a second Legacy export tested if one exists |
| SG-NB-05 | Steps count from the cutoff from the recorded source; no overlapping totals; no pre-cutoff `steps_day` row changed (`T-STP-U13` plus a post-AT query of provenance) |
| SG-NB-06 | Native-only daily use has begun with Legacy frozen (ATC-12, owner attestation); problems are logged; no sync exists |
| SG-NB-07 | P10b items the owner approved are done; the rest are recorded as not needed |
| SG-NB-08 | Findings are in `docs/ENGINEERING_DECISION_LOG.md`; any change to architecture, safety, data integrity, the authority model or the critical path triggers a plan revision instead (freeze rule) |

**SG-R1C: Release 1 candidate.**

| ID | Condition |
|---|---|
| SG-R1C-01 | Release 1 scope complete: Plan, strength session, run with GPX and recovery, steps, Today, progress basics, Me basics, backup and Legacy import, reminders; P11 decisions made with dispositions |
| SG-R1C-02 | P12.1 to P12.7 done |
| SG-R1C-03 | Device protocols re-run on the release build: steps (`D02` to `D07`, `D11`), GPS (S3 subset), backup (A and B) |
| SG-R1C-04 | Ledger: 34 rows, each with a disposition and evidence; none open without an owner-recorded decision |
| SG-R1C-05 | D-ENC (export encryption) decided; Layer B status final; OD-10 statement recorded |
| SG-R1C-06 | Every [U] is settled or printed as an accepted limitation in the release notes |
| SG-R1C-07 | No known data-loss or double-count defect is open |

**SG-CUT: cutover acceptance.**

| ID | Condition |
|---|---|
| SG-CUT-01 | SG-R1C green |
| SG-CUT-02 | Observation period complete. Its length is OD-11 [OPEN]; the recommendation is at least 14 consecutive days of Native-only use (a period, not a quota of workouts) |
| SG-CUT-03 | Integrity: the audit export shows no unexplained repair; every import was add-only; the parity sheet repeated equal |
| SG-CUT-04 | Backup and restore acceptance on the release build: a Layer A restore on a second install or after clearing data passes; scheduled exports verified; the Layer B outcome documented |
| SG-CUT-05 | Feature parity: every ledger row closed (used rows present in Native, or paused by the owner) and every absent or lossy disposition executed |
| SG-CUT-06 | The owner's explicit approval |

**SG-RET: Legacy retirement.**

| ID | Condition |
|---|---|
| SG-RET-01 | SG-CUT green |
| SG-RET-02 | The final Legacy exports are archived in two independent locations, with hashes recorded |
| SG-RET-03 | Native backup and restore verified recently on the release build |
| SG-RET-04 | Every absent-field and preference-key disposition (64 rows plus the AL items) is recorded and executed |
| SG-RET-05 | Observation period complete |
| SG-RET-06 | The Legacy reference source stays in the repository as the golden-test oracle; `oracle-diff` is green (D25) |
| SG-RET-07 | G-RET: the owner's explicit approval and authority to uninstall |

### 16.3 What each gate requires from the phases

| Gate | Phases and tasks that must be done |
|---|---|
| SG-PRE | P0 |
| SG-BETA | P1, P2a, P2b, P3, P4 (including P4.8), P5, P6, P7 (P7.1 to P7.4, P7.7 to P7.10; P7.5 and P7.6 only as OD-03 directs), P8, P9, P10a.1 to P10a.7 |
| SG-AT | The above, plus P10a.8 to P10a.11 |
| SG-NB | PAT, P10b (approved items) |
| SG-R1C | P11 decisions, P12.1 to P12.7 |
| SG-CUT | P12.8 and the observation period |
| SG-RET | P12.9 |

### 16.4 Step-tracking conditions at a glance (R4)

| Gate | Step conditions |
|---|---|
| SG-PRE | `deprecated-fit-guard` green; spike builds only |
| SG-BETA | SG-BETA-06 and SG-BETA-07; `T-STP-U01..U20` green; `T-STP-D01..D14` logged |
| SG-AT | SG-AT-07 (arming, gap rule); `T-STP-U19` import exactness |
| SG-NB | SG-NB-05 |
| SG-R1C | SG-R1C-03 re-run on the release build; Android 12 and 13 statement |

### 16.5 Acceptance, evidence, risks

**Acceptance.** Each gate report lists every condition with its evidence link and result, and every remaining [U]. **Evidence.** `docs/log/` gate reports, CI URLs, the owner's recorded approvals. **Risks.** Owner time at SG-AT (G-DISP, G-USE, RF1, rehearsal) is the most likely delay; the order in section 14 starts those items early. **Rollback.** Before PAT a failed gate costs only time. After PAT the model is fix-forward (P1 7.8).

---

## Part 2 completion report (delete at integration)

**Verdict.** Sections 10 to 16 are all written and pass the structural checks below. Part 2 is a **complete draft, not signed off**. Two things stand between it and "verified complete": (1) the independent audit by Claude Account 2 was never supplied, so the cross-check against it has **not** been done; (2) every device-dependent claim is still [U]. Neither was waved through.

### A. Completion status of sections 10 to 16

| Section | Status | Words |
|---|---|---|
| 10 Identity and signing | complete draft | 1,076 |
| 11 Security, CI and the update ZIP | complete draft | 1,777 |
| 12 GPS and steps | complete draft | 6,056 |
| 13 Quality assurance | complete draft | 2,032 |
| 14 Dependency graph and critical path | complete draft | 1,421 |
| 15 Phases and tasks | complete draft | 6,906 |
| 16 Stages and gates | complete draft | 1,606 |
| Front matter (conventions, resume record, D1/D3/D5/D6 cross-check, OD-01 to OD-11, R1 to R4) | complete draft | 1,739 |
| **Total, excluding this report** | | **22,613** |

At the start of this resume the workspace held only research notes; no section file existed (0 of 7). All seven sections were written in this session, in the order 10, 11, 12, 13, 14, 15, 16, and each was saved before the next began.

### B. Checks run on the assembled text [S: Python scripts, 5 Dec 2026]

| Check | Result |
|---|---|
| Section headings 10 to 16 present and in order | pass |
| Every internal section reference resolves; every reference into Part 1 resolves to a real heading | pass |
| Requirement IDs defined and referenced: IDN 11, CI 16, GPS 8, STP 21, QA 10 | no gaps, none undefined |
| Test IDs: T-STP-U 20, T-STP-D 17, T-IDN 5, T-CI 8, T-CI-ENV 3, T-GPS 6 | every referenced ID is defined |
| Task IDs: 137 tasks across P0 to P12, PAT and P10b; no duplicates; no reference to an undefined task | pass |
| Phase-level dependency graph, 41 nodes | acyclic |
| Task-level dependencies (127 tasks that name prerequisites) | acyclic; one mismatch found (P9.9 needs P7.3) and fixed in section 14 |
| Task prerequisites consistent with the phase graph | pass after the fix |
| Gate conditions: 52 conditions across 7 gates; every reference resolves | pass |
| Owner decisions OD-01 to OD-11 defined; unverified items U-STP-01 to U-STP-14 defined | pass |
| All 34 ledger rows appear in section 15 | pass (L31 and L30 were first missing from tasks; L31 now has an explicit DROP-proposed row, P11.10) |
| Placeholders (TODO, TBD) | none |

**Not checked.** No device test, instrumented test or CI run exists; every T-STP, T-GPS, T-IDN and T-CI test is proposed. GitHub Environment behaviour for this repository was not tested (T-CI-ENV-01 to 03 are proposed). Health Connect, Recording API and sensor behaviour on any phone is [U]. The Account 2 audit was not available.

### C. Cross-check status (items 5 to 7 of the resume instruction)

- **Account 2 audit:** not present in uploads, outputs, workspace, handoff pack or repository snapshot [S]. If it uses its own D-numbers, Part 2's D1, D3, D5, D6 rows may not match it. The owner should supply it; the cross-check table in the front matter then needs its "audit position" column filled.
- **D1, D3, D5, D6** were cross-checked against their v1.1 and v1.2 meanings: no conflict found with the step design; D1 and D6-fallback remain [OPEN]; D3 raises OD-09; D5 is untouched by a dependency test.
- **Engineering proposal versus owner decision** is tagged on every requirement ([O], [OR], [I], [OPEN]). The 4 Dec step requirements are tagged [OR] and are the only ones treated as owner direction; every concrete rule that implements them is [I].
- **No owner decision was resolved silently.** OD-01 to OD-11 are open. In particular the step fallback (OD-03) is not chosen, and the v1.1 option C premise is flagged as contradicted by current Android documentation rather than adopted.
- **Previously approved scope and architecture** (D23, D24, D25, D26, O1 to O7, the update-ZIP principles) are unchanged. Part 1's AT record and ATC-11 are extended additively; nothing is reversed.

### D. Edits queued at integration

**Part 1.** (1) 5.7: add NS-07 `steps.source_preference` and DL-13, DL-14; update the ranges NS-01 to NS-07 and DL-01 to DL-14 in 5.4. (2) 6.1: add the `steps_day` columns `source`, `quality`, `tz_id`, `read_at`, `finalized_at` (12.2.9). (3) 7.2: extend `step_baseline` additively (12.2.11). (4) 7.4: ATC-11 wording extended (12.2.11). (5) 8.2 M18: imported rows carry `source = legacy_import`. (6) 9.5: add the step-totals privacy sentence (OD-09). (7) H1: Layer B belongs to P10a.8 (not P12) and scheduled export to P9.11; H1 is deleted at integration anyway.

**Sections 1 to 4.** (1) Section 3: the GitHub Environments claim now has dated URLs (11.6); add the commit SHA and the 3 Dec test re-run (Part 1 H5). (2) Section 1: one sentence that G-RECOV is a sub-decision of G-DISP, and one that D6 is split into primary (directed by [OR]) and fallback ([OPEN]). (3) Section 3 conflicts table: add rows for `v2` whitelisted, streak location, the Legacy app ID, the quota pages, **the V11 option C premise**, and the two meanings of "Recording API". (4) Section 4 module table: add `steps/` in `:domain`, `platform/steps/` in `:app`, and `tools/update/`, `tools/ci/`, `tools/oracle/`, `tools/redact/`, `tools/fixtures/`. (5) Section 15 now holds the E12 rules by reference in P1.2; check that V12P's "canonical rules (section 15)" is satisfied or point it to P1.2.

### E. What Part 3 (sections 17 to 23) must carry

- **Section 17, ledger.** All 34 rows, each with its phase, from this table; L21, L26, L30, L31 are DROP-proposed and need the owner's approval (D14: no silent drops).

| Row | Phase or task |
|---|---|
| L1 | P7 |
| L2 | P10a, P9 |
| L3 | P1, P2b, P4 |
| L4 | P9 |
| L5 | P9 |
| L6 | P9 |
| L7 | P10a, P5 |
| L8 | P5 |
| L9 | P11.1 |
| L10 | P4, P5 |
| L11 | P11.2 |
| L12 | P4, P5 |
| L13 | P10a, P6 |
| L14 | P6, P8 |
| L15 | P1, P7 |
| L16 | P10a, P8 |
| L17 | P11.3, P8 |
| L18 | P11.4, P8 |
| L19 | P1, P10a, P7, P8 |
| L20 | P1, P10a, P3, P4, P9 |
| L21 | P11.9 |
| L22 | P1, P10a, P3, P4 |
| L23 | P7, P9 |
| L24 | P11.5 |
| L25 | P6 |
| L26 | P11.6 |
| L27 | P11.7 |
| L28 | P1, P10a, P2a, P3, P9 |
| L29 | P11.8, P9 |
| L30 | P2a |
| L31 | P11.10 |
| L32 | P0 |
| L33 | P2a, P5 |
| L34 | P0, P2a |

- **Section 18, risks to add.** R-HC-GRANT (a sideloaded build may not get `READ_STEPS`), R-HC-ONDEVICE (Android below 14 or extension below 20), R-HC-PRIORITY (user app-priority changes totals), R-HC-AGG (totals include other apps, so history is not like for like), R-SENSOR-PREMISE (counter counts only while a listener is registered), R-FIT-DEP (deprecated Fit API or the `play-services-fitness` artifact trap), R-GMS (Play services dependency if the Recording API on mobile is adopted), R-A13 (no Android 12 or 13 device), R-ENV (Environments unavailable for this repository), R-PIPE (pipeline lockout or a guard-script bug), R-KEY (key loss), R-ID (production ID chosen late or wrong), R-OWNER-TIME (S2, S3, G-DISP, RF1, inventory), R-GAP (steps between final export and cutoff), R-ARM (late arming gives a partial first day).
- **Section 19, owner gates.** G-ID, G-KEY, G-PRIV, G-USE, G-DISP, G-AT, G-RET plus OD-01 to OD-11, D-ENC and D-D2D (Part 1), each with a recommendation and a deadline tied to a task or gate (P4.8, P7.1, P7.3, P10a.10, SG-AT, SG-CUT).
- **Section 20, decision register.** Proposed entries: Health Connect preferred source [OR]; one source per day, replace-only; fallback evidence-gated; two-job signing; four trust zones and the protected-path list; seven gate definitions; P10a split in the graph; raw preservation; logical-payload Layer B; deterministic import IDs with tombstones; cutoff as a local date with the no-split rule.
- **Section 21, unverified ledger.** U-STP-01 to U-STP-14, T-CI-ENV-01 to 03, spikes S1, S2, S2h, S2r, S3, S4, S5 and the Part 1 spikes, and every [U] in Part 1 H4.
- **Section 22, P0 Day-One checklist.** P0.1 to P0.10 in dependency order (P0.1, P0.2, P0.3, P0.4, P0.5 and P0.6 in parallel, P0.8, P0.9, P0.10, P0.7 when the owner is free), with the owner actions marked.
- **Section 23, change summary and requirement crosswalk.** Use 11.3 and 14.4 of this part and the front-matter R1 to R4 table; map every IDN, CI, GPS, STP and QA requirement to its tasks and gates.
