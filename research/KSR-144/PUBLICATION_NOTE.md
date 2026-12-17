# KSR-144: publication note (added 17 Dec 2026)

**What this folder is:** a **design-only** package for a second-order RSI and compounding study: design, control matrix, power analysis, synthetic simulations and a preregistration **draft**. **No experiment was run.** The preregistration was never frozen or published as binding. All simulation results are **SYNTHETIC**, so they show only how much statistical power the design would have. They are not evidence about CAIN.

**Classification:** PROPOSED (design and synthetic power study only).

**Reproduce the synthetic simulations:** `python3 -I simulations.py` writes `simulations_summary.json`. Its `scipy.stats` draws are **not seeded** (see SCIENTIFIC_CORRECTIONS in the atlas), so the hashes will differ between runs. Compare the summary numbers, not the hashes.

**Superseded:** the reliability gate proposed here was replaced by R6 (KSR-145), then R7 (KSR-146). R7's +0.2 ICC margin was shown **not to generalize** in KSR-147 (coverage 0.920 at ICC 0.5).

## Status labels
AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · SECOND-ORDER RSI: NOT ESTABLISHED · LEVEL E: NOT ESTABLISHED

Outside checks: independent scientific replication of RSI has **not been obtained**. External verification of other parts of CAIN-42: **Darla Brown** made a signed reproduction of the frozen KSR-81R engine (14 of 14 main checks; Zenodo 10.5281/zenodo.25246277). That covers the engine only, not this study. **Amanda** made a signed, paid offline review (165 checks across 100 repositories), which is a review, not a re-run. Older status lines inside the original files below that give a zero count for external replication are kept byte for byte, because they are covered by the original checksum manifests. This note gives the current wording.

## How these files were published
- They were written on 17 Dec 2026 by Claude Code sessions on the CAIN-42 research server, and published on 17 Dec 2026 with the project owner's approval.
- They are copied **unchanged**. The original manifests are kept as they were. `PUBLICATION_SHA256SUMS.txt` hashes every file exactly as published.
- Every file was read before publication. They contain no credentials, no sealed held-out data and no protected re-check secret; the sealed sets are named only by their public commitment hashes.
- Nothing here is externally reviewed. Every result is an **internal study**.
