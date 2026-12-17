# KSR-144 — resource budget (DESIGN STAGE — provisional)

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

Provisional, for human approval. Zero model calls / $0 API (same as KSR-92). Engine source withheld under
the CAIN-42 IP rule; SHA-256 hashes committed.

## 1. Correcting an earlier over-estimate

The Phase-0/design estimate ("10²–10³× KSR-92") was **too high**. Re-counting lineage-gens (below), the
heavy stage of KSR-144 is the same order of magnitude as KSR-92, inflated only by the self-modification
meta-loop's proposal budget. This document supersedes that figure.

## 2. Work accounting

KSR-92 ≈ 20 seeds × 13 arms × 10 gens ≈ 2 600 lineage-gens (each lineage-gen ≈ 6 train + 6 shadow-on +
6 shadow-off + ~6 calibration + 7 held-out identify calls).

KSR-144:

| stage | lineage-gens | relative to KSR-92 |
|---|---|---:|
| Reliability (detector eval) | n/a (≈ 10³–10⁴ orbit/class checks) | negligible |
| Transfer | 4 domains × 20 seeds × 8 arms × 1 frozen state | ~0.25× |
| Second-order + compounding (same 30 lineages, two analyses) | 30 × 10 arms × 8 gens | ~0.9× |
| **Self-mod meta-loop overhead** | ×(1 + proposal budget) | ×1 … ×10 depending on budget |

- The 30 seeds for second-order **are** the ≥16 lineages for compounding (one set of runs, two
  pre-registered analyses) — no double-run.
- The self-modification meta-loop's proposal/evaluation budget is a *bounded, preregistered* component
  (how many candidate edits are shadow-evaluated per generation). At budget 0 it is exactly KSR-92; at a
  generous budget it is ~10× KSR-92.

## 3. Estimates (single 2-core host, the current environment)

| stage | CPU | wall-clock | storage |
|---|---|---|---|
| Reliability | minutes | minutes | MBs |
| Transfer | ~0.25× KSR-92 | hours | MBs |
| Second-order + compounding | ~1–10× KSR-92 | hours to ~1 day | tens of MB (JSONL) |

KSR-92 ran in "hours" on one host; CIE-1 (a smaller sibling) was 2.2 CPU hours. The dominant uncertainty
is the meta-loop budget, which is the single largest cost lever and must be fixed in the preregistration.

## 4. Failure-recovery and integrity costs

- Crashed run → re-run same seed (no drop/replace); crash evidence preserved.
- Seed-0 equivalence check before the full run (catch runner bugs early — the SELFMOD-1
  `RUNNER_CORRECTION.md` pattern).
- SHA-256 manifest over source, seeds, raw logs, and the superseded-KSR-90 marker (D8).
- Independent scorer recomputes metrics from raw logs (separate code); no additional engine compute.

## 5. Recommendation

Adopt the staged plan (reliability → transfer → second-order+compounding), fix the meta-loop proposal
budget in the preregistration, and authorize the heavy stage separately. The budget is feasible on the
current host **only** if the meta-loop budget is kept modest (≤ a few candidate edits per generation);
otherwise the heavy stage needs its own compute authorization.
