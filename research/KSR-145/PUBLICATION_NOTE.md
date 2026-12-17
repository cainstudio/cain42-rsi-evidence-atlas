# KSR-145: publication note (added 17 Dec 2026)

**What this folder is:** SELFMOD-1 scoring validation, a control-arm audit, the R6 reliability-method calibration, and readiness reports.

**Main results**
- **SELFMOD-1: NOT ESTABLISHED.** Structural self-modification (SELF_MOD) against FROZEN on held-out tasks: point gain **+0.025** (bootstrap 95% lower bound −0.069, p(≤0) ≈ 0.44). The same null holds against EXTRA_SEARCH, RANDOM_EDIT, MEMORY_ONLY and SHUFFLED. The human-designed control (HAND, 0.200) scored higher. 20 seeds × 8 arms × 18 tasks = 2,880 rows.
- **R6 disproven:** the point-ICC design-effect Clopper–Pearson bound under-covers (for example 0.867 at ICC 0.3).
- **Not done:** the protected fresh-input re-check of SELFMOD-1 (a secret-seed re-evaluation held by another session) was **not run**. The scores trust the runner's `solved` field.

**Classification:** SELFMOD-1: EXECUTED, result NOT ESTABLISHED. R6: DISPROVEN.

**Known checksum mismatch (disclosed):** `r6_results.json` fails against `KSR145_SHA256SUMS.txt`. `r6_methods.py` uses unseeded scipy draws and rewrites `r6_results.json` each time it runs. A later session re-ran it in place, so the file changed. The conclusions do not depend on the exact draws.

**Raw SELFMOD-1 rows:** the clean-room verifier in KSR-146 needs `heldout.jsonl` (2,880 rows, SHA-256 919047dc…f973) and `arms_meta.json` (SHA-256 23299d10…c84b). They are published in `research/SELFMOD-1-RAW/` with rerun instructions. Plan, runner and scorers: [CAIN-42-PROJECT-GENESIS-INFINITY `selfmod/` at 7e6d7ee](https://github.com/cainstudio/CAIN-42-PROJECT-GENESIS-INFINITY/tree/7e6d7ee/selfmod).

## Status labels
AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · SECOND-ORDER RSI: NOT ESTABLISHED · LEVEL E: NOT ESTABLISHED

Outside checks: independent scientific replication of RSI has **not been obtained**. External verification of other parts of CAIN-42: **Darla Brown** made a signed reproduction of the frozen KSR-81R engine (14 of 14 main checks; Zenodo 10.5281/zenodo.25246277). That covers the engine only, not this study. **Amanda** made a signed, paid offline review (165 checks across 100 repositories), which is a review, not a re-run. Older status lines inside the original files below that give a zero count for external replication are kept byte for byte, because they are covered by the original checksum manifests. This note gives the current wording.

## How these files were published
- They were written on 17 Dec 2026 by Claude Code sessions on the CAIN-42 research server, and published on 17 Dec 2026 with the project owner's approval.
- They are copied **unchanged**. The original manifests are kept as they were. `PUBLICATION_SHA256SUMS.txt` hashes every file exactly as published.
- Every file was read before publication. They contain no credentials, no sealed held-out data and no protected re-check secret; the sealed sets are named only by their public commitment hashes.
- Nothing here is externally reviewed. Every result is an **internal study**.
