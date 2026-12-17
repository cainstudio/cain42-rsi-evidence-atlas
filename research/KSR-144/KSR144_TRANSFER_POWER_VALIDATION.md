# KSR-144 — cross-domain transfer power validation (DESIGN STAGE — SYNTHETIC)

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

Synthetic. Numbers from `simulations.py` (S2). Primary endpoint: normalized held-out cost; SESOI 0.10
(10% reduction), one-sided α=0.05, paired by seed/task.

## 1. Power at 20 vs 40 seeds (effect size → power)

| SD | n | 0 | 5% | 10% | 15% | 20% |
|---|---:|---:|---:|---:|---:|---:|
| 0.03 | 20 | .05 | 1.0 | 1.0 | 1.0 | 1.0 |
| 0.05 | 20 | .05 | .996 | 1.0 | 1.0 | 1.0 |
| 0.08 | 20 | .05 | .853 | .9999 | 1.0 | 1.0 |
| 0.08 | 40 | .05 | .987 | 1.0 | 1.0 | 1.0 |

**Reading.** At the 10% SESOI the 20-seed design has ≥ 99.99% power across all assumed SDs. Even at
SD 0.08 (the conservative cross-domain value), 20 seeds gives ~100% power at 10% and 85% at 5%. **20
seeds meets and exceeds the 90% power target for the primary (10%) effect; the escalation to 40 seeds is
a safety net, not a necessity.**

## 2. Multiple comparisons (Holm, effective α=0.005, n=20)

| SD | 5% | 10% |
|---:|---:|---:|
| 0.05 | .933 | 1.0 |
| 0.08 | .491 | .994 |

At 10% the Holm-corrected power remains ≥ 99%. At 5% and SD 0.08 it drops to 49% — which is correct:
5% is *below* the SESOI and we do not need to detect it. The primary (10%) is unaffected by multiplicity.

## 3. Accuracy non-inferiority (2pp margin)

Power to conclude non-inferiority when transfer is genuinely within margin (true accuracy difference
−1pp, margin 2pp), one-sided 95%:

| accuracy SD | n=20 | n=40 |
|---:|---:|---:|
| 0.01 | 1.0 | 1.0 |
| 0.02 | 1.0 | 1.0 |
| 0.03 | .996 | 1.0 |

The 2pp margin is highly powered. **The non-inferiority arm does not drag down the design.**

## 4. What the pooled test must not hide

The primary is the mean over *all off-diagonal* directed transfers with a positive-class target. A
domain-specific failure must not be concealed by a pooled success. The design therefore additionally
reports the **per-domain** effect and its CI, and a transfer claim is downgraded to PARTIAL if any
positive-target domain shows a non-significant or negative effect while the pooled mean is significant
(no pooled success hiding a domain failure).

## 5. Missing/failed trials and correlated seeds

- Missing trials: preregistered rule — a crashed run is re-run with the same seed; no seed is dropped or
  replaced; a seed that cannot complete is reported as a missing cell and the analysis is run with
  cluster-robust standard errors (missing-at-random assumed and disclosed).
- Correlated seeds: seed correlation within a lineage is handled by treating lineages, not seeds, as the
  analysis unit for the primary (consistent with `KSR144_DESIGN.md`).

## 6. Verdict

**The transfer design has adequate power.** 20 seeds at SESOI 0.10 (90%+ power even at the conservative
SD and after Holm), non-inferiority margin well-powered. No upward sample-size revision is required.
