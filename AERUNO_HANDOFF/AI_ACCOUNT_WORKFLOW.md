# AI account workflow — PROPOSED, pending owner review

**Status:** [I] engineering proposal. Not approved by the owner. `AGENTS.md` remains the authority; where this page and `AGENTS.md` differ, `AGENTS.md` wins.  
**Written:** 21 December 2026

## Why
ChatGPT is not in use for now. The owner works with several free-plan Claude accounts. Free chats are short, so work is cut into small jobs and the repository, not any chat, is the shared memory.

## Rules
1. One small job per chat. End each chat by writing a short log or handoff into the repository.
2. Start every chat from the repository: `START_HERE.md`, `AGENTS.md` and the current job card. Never rely on memory of an earlier chat.
3. Read freely; write one at a time. Say which account is writing before it saves anything.
4. Every account saves to its own branch. Nobody saves directly to `main`. The owner approves every merge.
5. Before SG-PRE passes, only documentation and M0 jobs. No product code (P1 is blocked).
6. Free tools only. Connectors are used for GitHub reads and branch writes only; no paid actions.
7. No credentials, signing material, personal data, backups or Legacy source in the repository or in chats.
8. Evidence rules are unchanged: `[O]` `[I]` `[OPEN]` `[U]` `[S]`. Never claim a build or phone test passed without evidence.
9. The account that reviews a job is not the account that wrote it.

## Roles before product code is unlocked
| Account | Role | Typical jobs |
|---|---|---|
| 1 | Hands and checker | Repository checks, audit workflow, cleanup of temporary files, final evidence check |
| 2 | Notes keeper | Keep status notes and logs true |
| 3 | Explainer | Explain each open PR in plain words with a ready/not-ready list |
| 4 | Owner's guide | Step-by-step guides for the owner's own tasks (P0.7 phone test, P0.9 approval setting) |
| 5 | Planner | SG-PRE checklist; cut the first screen into small cards |

## Roles after SG-PRE passes
Two builders (different cards, different branches), one reviewer, one phone-test guide, one planner. Rotate every few cards so no account's free limit runs out first.

## Job card shape
- Title and goal in one sentence.
- Files the job may touch, and files it must not touch.
- How to know it is done.
- Who reviews it.
- Size: finishable in one free chat. If it is not, split it.

## Build loop (after SG-PRE)
Card, then code on its own branch, then the automatic GitHub build, then the owner installs the build and tests on the phone, then the owner says good or fix.

## Open for the owner
- Approve, change or reject this proposal.
- The role table in `AGENTS.md` still lists ChatGPT for visual direction. PR #1 already edits `AGENTS.md`, so this page does not touch it.
