# KSR-146: publication note (added 17 Dec 2026)

**What this folder is:** a clean-room SELFMOD-1 verifier, a causal reconstruction and scorer correction (Outcome B), a resource-parity audit, the **R7** reliability-gate proposal with its simulation engine, and readiness reports.

**Main results**
- **Clean-room verifier** (`KSR146_CLEAN_ROOM_VERIFIER/verify.py`, no CAIN imports). It was re-run on 17 Dec 2026 against the raw SELFMOD-1 rows and the public seeds (Genesis ∞ 7e6d7ee `selfmod/seeds.txt`). It printed **PASS**: SELF_MOD − FROZEN = +0.0250 (lower95 −0.0694).
- **Outcome-B correction:** the machinery curve is 2 → 5 → 6 → 6 (rise, rise, plateau), so **PARTIAL**. This is a scorer-path bug fix; the data are unchanged.
- **R7 (proposed here):** a design-effect CP bound with a **+0.2 ICC margin**, plus a permutation/cluster-t safeguard. On KSR-146's own calibration grid (ICC ≤ 0.3) it reached nominal coverage.

**Superseded by KSR-147:** in three separately written simulation engines (all written by Claude sessions on the same server, so these are separate code paths, not independent teams), the +0.2 margin **does not generalize**:
- Coverage is **0.920** at μ = 0.01, ICC 0.5, 100 clusters, and 0.876 at ICC 0.6.
- The safeguard adds nothing (0.9205 with it).
- An ICC floor of 0.5 is valid only up to ICC 0.5 (minimum 0.961) and fails at ICC 0.6 (0.928–0.945). Its intervals are about 3× wider and its gate power is about 0.

So section 4 of `verify.py`, which prints "+0.2 … OK" at ICC 0.3, is true only for that cell and **must not be read as a valid reliability method**. See `research/KSR-147/`.

**Classification:** SELFMOD-1 verifier: REPRODUCED (internal). R7 +0.2 margin: DISPROVEN (superseded by KSR-147).

**Known checksum mismatch (disclosed, correction C-6):** `KSR146_BASELINE_RECONSTRUCTION.md` fails against `KSR146_SHA256SUMS.txt`. Two concurrent sessions wrote this file, and the manifest was taken before the second write. The content was re-checked. The original manifest is kept unchanged.

## Status labels
AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · SECOND-ORDER RSI: NOT ESTABLISHED · LEVEL E: NOT ESTABLISHED

Outside checks: independent scientific replication of RSI has **not been obtained**. External verification of other parts of CAIN-42: **Darla Brown** made a signed reproduction of the frozen KSR-81R engine (14 of 14 main checks; Zenodo 10.5281/zenodo.25246277). That covers the engine only, not this study. **Amanda** made a signed, paid offline review (165 checks across 100 repositories), which is a review, not a re-run. Older status lines inside the original files below that give a zero count for external replication are kept byte for byte, because they are covered by the original checksum manifests. This note gives the current wording.

## How these files were published
- They were written on 17 Dec 2026 by Claude Code sessions on the CAIN-42 research server, and published on 17 Dec 2026 with the project owner's approval.
- They are copied **unchanged**. The original manifests are kept as they were. `PUBLICATION_SHA256SUMS.txt` hashes every file exactly as published.
- Every file was read before publication. They contain no credentials, no sealed held-out data and no protected re-check secret; the sealed sets are named only by their public commitment hashes.
- Nothing here is externally reviewed. Every result is an **internal study**.
