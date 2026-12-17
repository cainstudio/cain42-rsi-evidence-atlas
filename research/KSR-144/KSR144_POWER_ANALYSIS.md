# KSR-144 — power analysis (DESIGN STAGE — simulations, not findings)

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

All numbers below are *design-stage sample-size calculations*, produced by `power_analysis.py` (stdlib +
scipy, reproducible) under stated assumptions. They are planning tools, not experimental results.

## 1. Reliability gate (one-sided 95% upper bound on false-ID rate ≤ 1%)

The gate is a one-sided 95% Clopper–Pearson (exact binomial) upper bound on the false-identification
rate over the preregistered negative population, which must be ≤ 1%.

| Assumed true FP rate | Minimum independent negatives | Allowed false positives | Achieved 95% upper bound |
|---|---:|---:|---:|
| 0 (perfect detector) | 299 | 0 | 0.997% |
| 0.2% | 628 | ≤ 2 | 1.00% |
| 0.5% | 1 441 | ≤ 8 | 1.00% |

- The classic "299 negatives, zero false positives → ≤1%" is the **optimistic floor** (rule of three:
  3/299 ≈ 1.003%). It is only valid if the detector is genuinely perfect on the negative population.
- Because a real detector is not perfect, KSR-144 **preregisters the exact-binomial bound**, not the
  rule of three, and sizes the negative population for the *expected* false-positive rate class.
- **Structural finding that forces honesty:** if a detector's true FP rate were *exactly* 1%, no finite
  sample can bound it *below* 1% (the upper bound converges to the true rate from above). Therefore the
  gate ≤1% can only be met by a detector whose true rate is *strictly* below 1%. KSR-144 therefore
  additionally preregisters a **drift test**: detect a true FP rate ≥ 2% against a null ≤ 0.5% at 90%
  power → n ≈ **388** negatives per group (normal approximation; exact binomial to be used at analysis).

**Dependence and stratification.** Negative examples are not i.i.d. — they come from tasks within
lineages and from the same generator families, so within-lineage correlation inflates variance. KSR-144
accounts for this by (a) clustering the confidence bound at the lineage level (generalized binomial via
the beta-binomial / cluster bootstrap rather than i.i.d. Clopper–Pearson), and (b) stratifying the
negative population across families (Z5Q, B2, LAT, MAT, CUB5, plus randomized/shuffled/degenerate
synthetic negatives). The sample-size table above is the **i.i.d. lower bound**; the design inflates it
by a design effect ≥ 1.5 (cluster size × intra-lineage correlation) — a decision to be finalized by
simulation before preregistration, not after seeing results.

**Sensitivity (the detector may not pass by rejecting everything).** KSR-144 preregisters a **minimum
useful sensitivity** of **recall ≥ 90% on planted positives** for each target, tested independently:
detecting recall < 90% with 90% power against a 95% recall null requires ≥ **34 planted positives**
(normal approx). Justification: 90% is the floor below which the detector would be discarding roughly one
in ten genuine reusable structures — a detector that trades away this much discovery cannot support the
reuse/transfer claims that are KSR-144's whole purpose. The threshold is set **before** any data and is
not silently adjustable.

## 2. Cross-domain transfer (≥10% cost reduction at non-inferior accuracy)

Endpoint: normalized held-out cost (observations / table size). SESOI = **0.10** (a 10% reduction; the
directive's provisional minimum). Power target = **90%**, one-sided α = 0.05, paired by seed/task.

| Assumed per-seed SD of normalized cost | Seeds per arm (paired t) |
|---:|---:|
| 0.03 (KSR-92 in-family) | 2 |
| 0.05 (conservative) | 5 |
| 0.08 (cross-domain conservative) | 11 |

- The KSR-92 cross-domain comparison (H12) had per-seed SD ≈ 0.03 in normalized-cost units, which would
  make even 5 seeds sufficient; but that same comparison was *underpowered* because the effect was ~0,
  not because SD was huge. KSR-144 does not rely on that optimistic number.
- **Decision:** primary transfer tests use **20 seeds/lineages per arm** (matching KSR-92's scale and
  giving headroom), with a feasibility check: if the pre-registered pilot SD exceeds 0.08, the design
  escalates to 40 seeds before the confirmatory run — an escalation rule written into the preregistration,
  not a post-hoc threshold change.
- **Non-inferiority margin for accuracy:** transferred knowledge must keep held-out solve accuracy within
  **2 percentage points** (absolute) of the no-transfer baseline. Justification: the purpose of transfer
  is cheaper solving, not less solving; a 2pp accuracy sacrifice is the largest we consider "cost-free"
  in these puzzle worlds, and it is several times the between-seed accuracy noise observed in KSR-92.
  This margin is provisional and must be fixed by a human decision before preregistration.

## 3. Second-order (evolving vs frozen discovery)

Endpoint: normalized held-out cost of SELF_MOD vs FROZEN at equal compute. SESOI = **0.02** (KSR-92's
own SESOI). Using KSR-92's observed second-order difference SD ≈ 0.022:

- **n ≈ 21 seeds per arm** for 90% power at α = 0.05 (paired).
- **Decision:** 20 seeds matches KSR-92; to be safe against variance, KSR-144 uses **30 seeds per arm**
  for the second-order primary, giving ~96% power at the same SESOI.

## 4. Compounding (≥4 generational transitions)

Definition (full text in `KSR144_COMPOUNDING_DEFINITION.md`): a statistically supported *positive slope*
of the per-generation gain (SELF_MOD − FROZEN) over ≥4 transitions, across multiple independent lineages,
with no single-lineage dependence.

Slope standard error for per-lineage gain SD `s` over `g` generations is `s·√(12/(g(g²−1)))`:

| gain SD | generations | slope SE | power to detect slope ≥ 0.01/gen at α=0.05 |
|---:|---:|---:|---:|
| 0.02 | 5 | 0.0063 | < 50% (underpowered) |
| 0.02 | 8 | 0.0031 | ≈ 90% |

- **Decision:** KSR-144 uses **8 generations** (G0–G7) and **≥16 independent lineages** for the
  compounding primary. At 4 transitions this would be badly underpowered for the minimum meaningful
  slope (0.01/gen); 8 transitions is the minimum that yields 90% power. This is a *scientific*
  requirement, not a preference.

## 5. Multiple comparisons

KSR-144's primary comparisons across the three questions total **m ≈ 10** (reliability A/B, transfer
positive + negative, second-order, compounding trend + plateau, and their control contrasts). Using
Holm (not Bonferroni) on the primary family at family-wise α = 0.05, the most stringent effective per-test
α ≈ 0.005. At that α, the transfer sample size rises from ~5 to **8 seeds/arm** — comfortably below the
20–30 seeds already chosen. The Holm correction is therefore affordable and is preregistered.

## 6. Validation by simulation (before preregistration)

KSR-144 will run a *design simulation* (pure synthetic data, no sealed held-out access) to confirm the
test can distinguish genuine effects from chance, noise, and compute advantages: simulate the discovery
procedure under a known planted effect of the SESOI magnitude, re-run the exact analysis, and confirm
the achieved power ≥ 90% and the false-positive rate (type-I) ≈ α under the null. Simulation outputs are
design artifacts and are **explicitly not experimental findings**.
