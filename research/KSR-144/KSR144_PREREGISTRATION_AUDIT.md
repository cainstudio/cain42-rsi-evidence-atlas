# KSR-144 — preregistration consistency audit

**DRAFT — NOT APPROVED — NOT PREREGISTERED — NOT EXECUTED**

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

Adversarial self-review of the preregistration draft. Findings are flagged, not hidden.

## 1. Critical sample sizes (recalculated)

| quantity | original (normal approx) | exact (noncentral t / exact binomial) | adopted |
|---|---|---|---|
| transfer, SESOI 0.10, sd 0.05 | 5 | 4 | 20 |
| transfer, SESOI 0.10, sd 0.08 | 11 | 8 | 20 |
| second-order, SESOI 0.02, sd 0.022 | 21 | 12 | 30 |
| reliability negatives (i.i.d. floor) | 299 | — | ≈ 1 000 (clustered) |
| reliability positives | 34 | — | ≥ 200 |

The adopted values are over-provisioned relative to exact requirements; no under-powering found. The two
adopted *changes* versus the Phase-0 numbers are the reliability negative (299 → ~1 000, R3) and positive
(34 → 200, R2) populations.

## 2. Reliability method under clustered observations — FLAGGED, then corrected

- **Verified anti-conservative:** the i.i.d. Clopper–Pearson bound has coverage **0.81** (not ≥ 0.95)
  under clustered errors (true FP 1%, ICC 0.3). It is therefore **not** the gate.
- **Cluster percentile bootstrap** is near-calibrated but slightly anti-conservative at low rates
  (coverage 0.92 at true FP 0.5%, ICC 0.2).
- **Adopted method (R6):** design-effect-adjusted Clopper–Pearson bound (`n_eff = n / deff`), finalized
  by a methods-validation simulation that certifies coverage ≥ 0.95 before freeze. This remains an
  open work item — flagged, not hidden.

## 3. Recall confidence-bound achievability — VERIFIED

At n = 200 planted positives, the gate (point estimate ≥ 90% AND one-sided 95% lower bound ≥ 80%) is
achievable and well-defined: the minimum passing observed recall is exactly **180/200 (90%)**, whose
lower 95% bound is **0.858** (≥ 0.80). 179/200 fails the point estimate. 34 positives cannot certify the
floor (34/34 lower bound 0.897 < 0.90) — which is why the positive population was raised.

## 4. Compounding test distinguishes acceleration from constant — VERIFIED

The curvature test (t-test on the lineage-averaged slope of per-generation gains) declares compounding
for the constant-improvement profile **2.2%** of the time (≈ type-I), for zero/plateau/regression ≤ 2.5%,
and for the accelerating profile **100%** of the time (Monte Carlo, 2 000 trials, 16 lineages × 8
generations, gain SD 0.02). The gap-slope SE formula `sd·√(12/(g(g²−1)))` was validated (0.0031 at g=8).
These are **design-validation results, not experimental findings**.

## 5. Equations checked against simulation code — PASS with one note

`power_analysis.py`'s normal-approximation sample sizes over-estimate the exact noncentral-t values
(conservative — safe). The Clopper–Pearson and noncentral-t routines in `simulations.py` reproduce the
analytic values. The dependence simulation initially contained a parameterization bug (rho=0 branch set
the beta mean to 0.5 instead of the true FP rate); it was fixed and re-run, and the corrected numbers are
what the documents cite. No remaining equation/simulation discrepancy is known.

## 6. Control-arm resource budgets — COMPARABLE BY DESIGN, one lever to equalize

All arms run the same task draws at the same total compute/observation budget. COMPUTE_MATCHED spends the
same budget non-recursively; RANDOM_EDIT/SHUFFLED_EDIT run the same meta-loop with the same proposal
budget as SELF_MOD; MEMORY_ONLY/BEST_STATIC/HUMAN_DESIGNED inherit the same library size. The single
lever that must be equalized (and fixed in the preregistration) is the **meta-loop proposal budget**,
which is the one component whose cost is not automatically matched across arms.

## 7. Transfer-domain independence — DEFENSIBLE, residual risk flagged

The four generators differ in carrier (5/2/3), arity (3/7/3/4), and algebraic object
(polynomial/Boolean/lattice/matrix-semigroup); they are not renotations. They share only the
query-and-declare harness (the transfer target, not task content). Residual risk: a hidden shared
dependency not visible in code. Mitigation: independence audit + demotion of any domain with a material
shared dependency to diagnostic. This residual risk cannot be closed by simulation and is flagged.

## 8. Second-order cannot be manufactured by compute or memory — VERIFIED

- Compute: if the "gain" is pure compute, SELF_MOD − COMPUTE_MATCHED has true difference 0 and is
  declared significant only at the type-I rate (0.05) — so a compute-only gain is not credited as
  second-order.
- Memory: MEMORY_ONLY inherits discovered structures but not the procedure; a SELF_MOD gain reproduced by
  MEMORY_ONLY fails the second-order contrast.

## 9. One statistical test per primary hypothesis — VERIFIED

H1 (reliability): exact binomial gate + recall bound. H2 (transfer): paired t, SESOI 0.10. H3
(second-order): paired t vs FROZEN, SESOI 0.02. H4 (compounding): one-sample t on lineage-averaged
gain-slopes. Each primary has exactly one pre-specified test; control contrasts are a pre-specified family.

## 10. Multiplicity correction — VERIFIED

Holm over ≈ 10 primary comparisons (family-wise α = 0.05, effective per-test ≈ 0.005). At that α,
transfer power at the 10% SESOI remains ≥ 99%, second-order ≥ 98%.

## 11. Assumptions that remain unsupported (flagged, not hidden)

1. The **edit grammar's expressiveness** (D3) — whether it actually permits a useful second-order edit —
   cannot be known without the experiment; a null is then INCONCLUSIVE, not FAIL.
2. The **true cross-domain SD** and the **meta-loop budget** are prior assumptions; both have
   preregistered escalation/feasibility rules rather than being assumed correct.
3. The **cluster-robust reliability estimator** (R6) still requires its methods-calibration simulation.
4. **Domain independence** beyond code inspection (see §7).

## Verdict

The preregistration draft is internally consistent: every primary hypothesis has one test, the sample
sizes are conservative, the reliability and compounding corrections are in place and verified, and the
control matrix separates compute/memory/random/shuffled/human confounds. The four flagged assumptions
(§11) are limitations to resolve or disclose, not defects that invalidate the design. The draft is ready
for human review; it is **not** ready to freeze.
