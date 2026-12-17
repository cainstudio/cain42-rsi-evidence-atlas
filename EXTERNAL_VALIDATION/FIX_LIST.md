# Fix list for public statements (audit of 17 December 2026)

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

These are the rows of [STATEMENTS_AUDIT.json](STATEMENTS_AUDIT.json) that still need action.

**Rules for applying them:**
- Run the repository's own verifier before and after any change.
- Where a README is sealed or covered by a manifest, add a dated note file instead of editing it. Use the same wording as the 16 December `EXTERNAL_VERIFICATION.md` notes.
- Applied changes are recorded in the atlas CHANGELOG with their commit ids.

| # | Where | Current text | Proposed change | Who |
|---|---|---|---|---|
| 1 | `CAIN-42-PROJECT-GENESIS-INFINITY` README.md line 4 (living) | "Independent external replications of this work: 0 (Darla Brown's … KSR-81R only; Amanda's offline review …)" | "Nobody outside the team has repeated the work in this repository yet. Outside checks of other CAIN-42 work: Amanda (signed paid offline review, 165 checks across 100 repositories) and Darla Brown (signed reproduction of the frozen KSR-81R engine, 14 of 14 main checks)." | session 46911a (only pusher there) |
| 2 | `cain-42-agentic-75` README.md line 22 | "…there has been no third-party audit…" | Add `EXTERNAL_VERIFICATION.md`: "Added 17 December 2026. Amanda's signed, paid offline review (8 December 2026) ran this repository's offline verifier and it passed. That checks the published records, not the product; no third-party audit of the product has been made." | cbace5 |
| 3 | `cain42-rsi-resid3-2026-12-13` README.md line 149 | "No external replication (count remains 0)." | Add `EXTERNAL_VERIFICATION.md` (16 December wording; "Neither covered this repository.") | cbace5 |
| 4 | `cain43-ksr113-124` README.md line 5 | "Independent verifications, reproductions and replications so far: 0" | Add `EXTERNAL_VERIFICATION.md` (16 December wording; "Neither covered this repository.") | cbace5 |
| 5 | `CAIN-42-Superorganism` Discussion #5 title | "…; 0 external replications" | Retitle the ending to "…; no outside replication of RSI-RESID-3 yet", or add a comment linking the audit | cbace5 |
| 6 | `CAIN-42-PROJECT-GENESIS-INFINITY` commit `43c2794` message | "… · external replications: 0" | Cannot be changed. Recorded in this audit only. | none |

**Not for editing from this server:** the three websites (cainstudio.online, clawx.click, mcpgate.online). Their replacement text is already prepared and approved but not deployed. The user deploys it.

## Status (17 December 2026)

| # | Result |
|---|---|
| 1 | Applied: Genesis ∞ `7e6d7ee` (session 46911a) |
| 2 | Applied: `cain-42-agentic-75` `b0d7599`; its verifier and tests passed before and after (session cbace5) |
| 3 | Not needed: the README already has an "External verification of CAIN-42" section (line 186, since `9493c4f`) saying neither outside party covered this repository. This audit missed it, and line 149 is study-scoped and true. |
| 4 | Applied: `cain43-ksr113-124` `580b708`; verify.py 382/382 and the tamper check 19/19, before and after (session cbace5) |
| 5 | Applied: Discussion #5 retitled; [comment](https://github.com/cainstudio/CAIN-42-Superorganism/discussions/5#discussioncomment-20493951) records the old title |
| 6 | Unchangeable commit message; recorded here only |
