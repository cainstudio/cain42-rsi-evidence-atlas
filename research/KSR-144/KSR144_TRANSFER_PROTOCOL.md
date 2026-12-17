# KSR-144 — cross-domain transfer protocol (DESIGN STAGE)

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

Design-stage. KSR-92's cross-domain comparison was underpowered; this protocol designs a powered,
genuine-generalization test and documents what "genuinely distinct" means here.

## 1. Domain families and independence

| Domain | carrier | arity | construction (provenance) | role |
|---|---|---|---|---|
| **Z5Q** | GF(5) | K=3 | degree-≤2 operator `c0+c1a+c2b+c3ab+c4a²+c5b²` on two latent affine args (KSR-82 `hidden_op`) | train + in-family held-out |
| **B2** | GF(2) | K=7 | arbitrary degree-≤2 Boolean functions over 7 bits | cross-domain, positive |
| **LAT** | GF(5) | K=3 | KSR-82 chain/lattice generator (not low-degree) | cross-domain, out-of-class (negative transfer) |
| **MAT** | GF(3) | K=4 | entry of a product of input-indexed 2×2 matrices over GF(3) | cross-domain, independent source |

**Independence and hidden-dependency audit.** The four generators share **no hidden implementation and
no common function class**: they differ in carrier (5/2/3), arity (3/7/3/4), and algebraic object
(polynomial ring / Boolean ring / chain-lattice / matrix semigroup). They are not renotations of one
another. The only shared code is the query-and-declare harness (evaluation apparatus, not task content),
which is the transfer *target*, not a confound. Any residual shared dependency discovered in review will
be disclosed in the preregistration and, if material, that domain is demoted to a diagnostic.

## 2. Development vs held-out boundaries

- **Development**: used to tune the discovery procedure and set thresholds; never scored for transfer.
- **Held-out**: fresh seed ranges per domain, generated only once, committed by hash before the
  procedure is frozen, and accessed only by the external evaluator.
- **Permitted to cross domains**: only the *carrier/arity-invariant* parts of the learned procedure —
  the degree profile `(dtot,dvar)`, the validation-length policy, the probe policy, and their
  self-modification rules. **Not permitted**: carrier-specific support sets, per-coordinate bounds, or
  any learned structure keyed to a specific p/K.
- **Negative transfer test**: transfer must not *hurt* the out-of-class domains (LAT, MAT-when-applicable);
  a negative-transfer result is reported, not suppressed.

## 3. Minimum effect and non-inferiority

- **Primary effect (provisional): ≥ 10% reduction** in held-out observation/compute cost
  (normalized cost units), relative to the no-transfer baseline.
- **Non-inferiority margin (provisional, REQUIRES HUMAN APPROVAL):** solve accuracy within **2 percentage
  points (absolute)** of the no-transfer baseline. Accuracy is never sacrificed to manufacture apparent
  efficiency; if the cost savings come with an accuracy loss exceeding the margin, the transfer is scored
  FAIL regardless of cost.

## 4. Comparisons (each on the same held-out draws)

1. **FROZEN** discovery procedure (KSR-92 baseline).
2. **NO_TRANSFER** baseline (per-task from scratch).
3. **FRESH** rediscovery from scratch per domain (no inheritance).
4. **COMPUTE_MATCHED** search without transfer, same budget.
5. **RANDOM** transfer (randomly instantiated shared prior).
6. **SHUFFLED** transfer (learned prior with structure shuffled).
7. **STRONG_CONVENTIONAL** search (a strong per-task baseline: full-table memorization and/or a
   high-degree fit, disclosed).
8. **CLASS_TRANSFER** — transfer using the inherited structural class (the thing actually under test).

## 5. Multiple directions

Transfer is tested **in every direction** among the four domains (a 4×4 directed matrix), not only the
favorable ones. The primary endpoint is the mean over the *off-diagonal* directed transfers with a
positive-class target; every direction is reported. This prevents cherry-picking the successful
direction.

## 6. Power and sample size

From `KSR144_POWER_ANALYSIS.md`: at SESOI 0.10, one-sided α 0.05, 90% power, paired by seed/task, the
required seeds are 2–11 depending on assumed SD (0.03–0.08). **Decision: 20 seeds/lineages per arm**,
with a preregistered escalation to 40 if the pilot SD exceeds 0.08. Primary transfer hypotheses are
Holm-corrected over the transfer family.

## 7. What counts as transfer

A result counts as transfer only when previously acquired knowledge improves performance on genuinely
unseen domains under controlled compute and observation budgets, at non-inferior accuracy, and beats the
random/shuffled controls. A cost reduction that is indistinguishable from compute-matched extra search is
not transfer.
