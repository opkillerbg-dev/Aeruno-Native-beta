# P0.11 / LGX-04 — Legacy recovery scope inventory

**Date:** 13 December 2026  
**Legacy source snapshot:** `f96535a1d9c10e1f6a95aa979db76d7d0804e8bf` under `AERUNO_HANDOFF/legacy-reference/`  
**Status:** source-level inventory only; no Legacy code executed and no installed Legacy data read or changed.

## Scope included in the census

The recovery inventory covers both Legacy persistence areas described by the v1.2 plan:

1. **Android SharedPreferences:** the four known stores `arya_steps`, `arya_voice`, `arya_widget`, and `arya_sync`. The static census reads the Java source declarations and the `getSharedPreferences(...)` use sites. It does not claim to measure current on-device values.
2. **WebView profile:** the `localStorage` LevelDB holding the `aryaApp2` application JSON and related keys, including plan state, `swaps`, Smart Week `coach`, and the reviewed `ax*` keys; plus IndexedDB `aryafit-lib` used by the exercise library. The static inventory records source key names, dynamic helper locations, and the explicit reviewed resolutions in `LEGACY_CENSUS.json`.

The exact K01–K40, UK01–UK09 and AL01–AL21 register rows are included in `LEGACY_CENSUS.json`. These describe migration coverage and known-loss scope; they are not owner-approved G-DISP/G-RECOV dispositions. All 70 rows remain subject to the migration-preview review required later by the plan.

## What this census does not prove

- It does not extract or inspect the owner's installed WebView profile or SharedPreferences.
- It does not establish whether `run-as` works for the currently installed Legacy build. That remains a device-only S-RECOV check.
- It does not prove an actual Legacy export contains only these keys. RF1 and the parser-only real-export check (P3.12) remain necessary; unknown keys in a real export must be listed in the preview, not dropped.
- It does not recover live run state, Smart Week history, swaps, widget state, or other data by itself.

## Recovery safety boundary

`AERUNO_HANDOFF/legacy-reference/` is read-only and protected by both update preflight and apply. Census commands only enumerate and parse source files. They must never run Legacy JavaScript, invoke an installed Legacy app, write to Legacy storage, modify its package/signing, or change its workflows. If on-device recovery access is not possible, the plan's fallback is owner-guided readback from Legacy screens and a recorded disposition; do not bypass device protections to obtain the profile.

## Static census command

`node --expose-internals tools/census/legacy_census.mjs --check`

CI pins Node `22.23.5`. The tool fails closed for new/unreviewed preference keys, localStorage keys/helpers, IndexedDB names, SharedPreferences names, plan-level properties, parser failures, or register-count drift.
