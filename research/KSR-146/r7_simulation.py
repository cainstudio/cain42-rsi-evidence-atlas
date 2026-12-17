#!/usr/bin/env python3
"""KSR-146 Phase 2: R7 clustered-binary reliability gate — comprehensive methods
calibration and comparison.

Fixes the KSR-145 reproducibility defect: EVERY random draw goes through a seeded
numpy Generator (rng.beta / rng.binomial), never scipy.stats.*.rvs() with no
random_state. So this script is bit-reproducible: same seed + same config -> same
JSON output.

Question (from mandate Phase 2): is the R7 two-part gate (deff-CP AND a
cluster-permutation-inverted safeguard) statistically defensible, and does any
method meet the prespecified requirement — one-sided 95% upper bound on a clustered
binary false-identification rate with empirical coverage >= 0.95 — while retaining
useful power?

Methods:
  M0  i.i.d. Clopper-Pearson upper bound                    (known anti-conservative)
  M1  design-effect-adjusted CP (ANOVA ICC)                 (KSR-144 R6 proposal)
  M2  cluster percentile bootstrap                          (resample clusters)
  M3  cluster-level t-interval on unweighted cluster rates
  M4  beta-binomial empirical-Bayes (MoM)                   (R6 method M4)
  M5  R7 two-part gate = max(M1, M6)                        (the proposal under test)
  M6  cluster permutation-inverted bound (sign-flip)        (the "safeguard")
  M7  Bayesian beta-binomial (grid posterior over mu, rho)  (fully hierarchical)
  M8  max observed cluster rate                             (trivial "valid" benchmark)
  M9  cluster-robust (sandwich) normal bound on weighted rate

The gate is evaluated at target rate mu0 = 0.01 (1%): an upper bound <= mu0 means the
gate would PASS a detector whose true rate is exactly mu0 (a false-acceptance when mu
is actually above mu0; a correct pass when mu <= mu0).

Metrics per (DGP, method): empirical coverage P(UB >= mu), false-acceptance
P(UB <= mu0 | mu = mu0), false-rejection P(UB > mu0 | mu = mu0) = 1 - false-accept,
power P(UB <= mu0 | mu = mu_true for mu_true < mu0), mean UB width, type-I error at the
boundary, and wall-clock cost.

Frozen development scenarios are calibrated on; validation scenarios are evaluated
once and reported untouched.
"""
from __future__ import annotations
import json
import time
import numpy as np
from scipy import special, stats

SEED = 20261217
CONF = 0.95
ALPHA = 0.05
TARGET = 0.01          # the gate's target false-identification rate


def beta_from(mu, rho):
    if rho <= 0:
        return mu * 1e6, (1 - mu) * 1e6
    rho = min(max(rho, 1e-6), 0.999)
    a = mu * (1 - rho) / rho
    b = (1 - mu) * (1 - rho) / rho
    return a, b


def cp_upper(k, n, conf=CONF):
    if n <= 0:
        return 1.0
    if k >= n:
        return 1.0
    return stats.beta.ppf(conf, k + 1, n - k)


def anova_icc(k, m):
    C = len(k)
    N = int(m.sum())
    if C <= 1 or N <= C:
        return 0.0
    p_i = k / np.maximum(m, 1)
    pbar = k.sum() / N
    m0 = (N - (m * m).sum() / N) / (C - 1)
    ssb = (m * (p_i - pbar) ** 2).sum()
    ssw = (m * p_i * (1 - p_i)).sum()
    msb = ssb / (C - 1)
    msw = ssw / (N - C) if N > C else 0.0
    if msb + (m0 - 1) * msw <= 0:
        return 0.0
    rho = (msb - msw) / (msb + (m0 - 1) * msw)
    return float(np.clip(rho, 0.0, 0.99))


# ---- methods ----------------------------------------------------------------

def m0_iid_cp(k, m):
    return cp_upper(k.sum(), int(m.sum()))


def m1_deff_cp(k, m):
    N = int(m.sum())
    rho = anova_icc(k, m)
    mbar = m.mean()
    deff = 1 + (mbar - 1) * rho
    n_eff = max(1.0, N / deff)
    k_eff = k.sum() / deff
    return cp_upper(k_eff, n_eff)


def m2_cluster_bootstrap(k, m, rng, B=999):
    C = len(k)
    idx = rng.integers(0, C, size=(B, C))
    rates = k[idx].sum(axis=1) / np.maximum(m[idx].sum(axis=1), 1)
    return float(np.percentile(rates, 95))


def m3_cluster_t(k, m):
    C = len(k)
    p_i = k / np.maximum(m, 1)
    if C <= 1:
        return 1.0
    pbar = p_i.mean()
    se = p_i.std(ddof=1) / np.sqrt(C)
    return float(min(1.0, pbar + stats.t.ppf(0.95, C - 1) * se))


def m4_beta_binom_eb(k, m):
    N = int(m.sum())
    K = int(k.sum())
    if N == 0:
        return 1.0
    mu0 = K / N
    rho = anova_icc(k, m)
    rho = max(rho, 1e-4)
    a, b = beta_from(mu0, rho)
    a_post = a + K
    b_post = b + (N - K)
    return float(stats.beta.ppf(0.95, a_post, b_post))


def m6_permutation_inversion(k, m, rng, nperm=199):
    """Cluster sign-flip permutation inversion of the weighted mean.

    Inverts H0: weighted mean rate = theta using cluster-level exchangeability: under
    H0 the cluster contributions d_i = k_i - theta*m_i are symmetric around 0, so
    random sign flips give an exact permutation null. One-sided: reject H0 (true
    rate >= theta) when the observed signed sum is unlikely high. The upper bound is
    the largest theta not rejected. Solved by bisection on theta in [pbar, 1].
    """
    N = int(m.sum())
    K = int(k.sum())
    pbar = K / N if N > 0 else 0.0
    if K == 0:
        return cp_upper(0, N)  # fall back to CP when no failures observed
    d = (k - pbar * m).astype(float)

    def pval(theta):
        di = (k - theta * m).astype(float)
        S = di.sum()
        # random sign flips of the zero-mean contributions
        signs = rng.integers(0, 2, size=(nperm, len(di))) * 2.0 - 1.0
        S_null = (signs * di).sum(axis=1)
        # one-sided: fraction of null S >= observed S (observed high => true rate high)
        return float((np.sum(S_null >= S) + 1) / (nperm + 1))

    lo, hi = pbar, 1.0
    if pval(hi) >= ALPHA:
        return 1.0
    for _ in range(40):
        mid = 0.5 * (lo + hi)
        if pval(mid) < ALPHA:   # rejected => true rate > mid, so bound is above mid
            hi = mid
        else:
            lo = mid
    return float(hi)


def m7_bayes_beta_binom(k, m, mu_grid, rho_grid, logprior):
    """Full beta-binomial grid posterior upper bound on mu (marginal rate)."""
    C = len(k)
    N = int(m.sum())
    K = int(k.sum())
    loglik = np.zeros((len(mu_grid), len(rho_grid)))
    # precompute per (mu,rho): a,b and log B(a,b)
    for i, mu in enumerate(mu_grid):
        for j, rho in enumerate(rho_grid):
            a, b = beta_from(mu, rho)
            base = special.betaln(a, b)
            for c in range(C):
                kc = int(k[c]); mc = int(m[c])
                loglik[i, j] += (special.betaln(a + kc, b + mc - kc) - base
                                 + special.gammaln(mc + 1) - special.gammaln(kc + 1)
                                 - special.gammaln(mc - kc + 1))
    logpost = loglik + logprior
    logpost -= logpost.max()
    post = np.exp(logpost)
    post /= post.sum()
    # marginal posterior over mu (sum over rho), then 95% upper quantile
    pmu = post.sum(axis=1)
    cmu = np.cumsum(pmu)
    idx = int(np.searchsorted(cmu, CONF))
    if idx >= len(mu_grid):
        return float(mu_grid[-1])
    return float(mu_grid[idx])


def m8_max_cluster_rate(k, m):
    return float((k / np.maximum(m, 1)).max()) if len(k) else 1.0


def m9_cluster_sandwich(k, m):
    N = int(m.sum())
    C = len(k)
    if C <= 1 or N == 0:
        return 1.0
    pbar = k.sum() / N
    resid = k - pbar * m
    var = (resid ** 2).sum() * (C / (C - 1)) / (N * N)
    se = np.sqrt(var)
    return float(min(1.0, pbar + 1.6448536269514722 * se))


# ---- DGP --------------------------------------------------------------------

def make_dgp(rng, mu, rho, C, m_dist="unequal", misspec=None, adv=None):
    """Return (k, m). All randomness through rng."""
    if m_dist == "equal":
        m = np.full(C, 10, dtype=np.int64)
    elif m_dist == "unequal":
        m = rng.integers(2, 21, size=C).astype(np.int64)
    elif m_dist == "skew":
        m = np.clip(np.floor(np.exp(rng.normal(2.0, 0.8, size=C))).astype(np.int64), 1, 60)
    else:
        m = np.full(C, 10, dtype=np.int64)

    if adv == "two_component":
        # model misspecification: 85% clusters low rate, 15% clusters high rate
        split = max(1, int(0.85 * C))
        plow = mu * 0.2
        phigh = mu + 0.9 * (1 - mu) * rho if rho > 0 else mu
        p = np.concatenate([np.full(split, plow), np.full(C - split, phigh)])
    elif misspec == "logit_normal":
        # model misspecification: rates on logit scale normal (not Beta)
        eta = rng.normal(np.log(mu / (1 - mu)) if 0 < mu < 1 else -4.0,
                         0.8 + 1.5 * rho, size=C)
        p = 1.0 / (1.0 + np.exp(-eta))
    else:
        a, b = beta_from(mu, rho)
        p = rng.beta(a, b, size=C)

    p = np.clip(p, 0.0, 1.0)
    k = rng.binomial(m, p).astype(np.int64)
    return k, m


# ---- evaluation ---------------------------------------------------------------

def evaluate(rng, methods, mu, rho, C, trials, m_dist, misspec=None, adv=None):
    """Return per-method: coverage, false_accept, false_reject, power, width, cost_s."""
    acc = {mn: dict(cov=0, fa=0, fr=0, power=0, width=[], cost=0.0) for mn in methods}
    for _ in range(trials):
        k, m = make_dgp(rng, mu, rho, C, m_dist, misspec, adv)
        for mn, f in methods.items():
            t0 = time.perf_counter()
            if mn == "M2_cluster_bootstrap":
                ub = f(k, m, rng)
            elif mn == "M6_permutation_inv":
                ub = f(k, m, rng)
            elif mn == "M7_bayes_bb":
                ub = f(k, m)
            else:
                ub = f(k, m)
            dt = time.perf_counter() - t0
            a = acc[mn]
            a["cost"] += dt
            a["cov"] += (ub >= mu)
            a["width"].append(ub)
            if mu == TARGET:
                a["fa"] += (ub <= TARGET)
                a["fr"] += (ub > TARGET)
    for mn in methods:
        a = acc[mn]
        a["coverage"] = a["cov"] / trials
        a["false_accept"] = a["fa"] / trials
        a["false_reject"] = a["fr"] / trials
        a["mean_ub"] = float(np.mean(a["width"]))
        a["cost_s"] = round(a["cost"], 3)
        del a["cov"], a["fa"], a["fr"], a["width"]
    return acc


def main():
    rng = np.random.default_rng(SEED)

    # Bayesian grid for M7 (shared, frozen)
    mu_grid = np.logspace(-4, np.log10(0.5), 40)
    rho_grid = np.logspace(-2.3, np.log10(0.99), 20)
    logprior = np.zeros((len(mu_grid), len(rho_grid)))  # uniform over grid

    methods = {
        "M0_iid_CP": m0_iid_cp,
        "M1_deff_CP": m1_deff_cp,
        "M2_cluster_bootstrap": m2_cluster_bootstrap,
        "M3_cluster_t": m3_cluster_t,
        "M4_beta_binom_EB": m4_beta_binom_eb,
        "M6_permutation_inv": m6_permutation_inversion,
        "M8_max_cluster_rate": m8_max_cluster_rate,
        "M9_cluster_sandwich": m9_cluster_sandwich,
    }
    # M5 R7 two-part gate = max(M1, M6) — computed after M1 and M6 per trial,
    # so include as a post-hoc combination instead of a separate function.
    # M7 Bayesian run separately (expensive) on the boundary configs only.

    DEV = [
        # (mu, rho, C, m_dist)
        (0.001, 0.0, 100, "unequal"), (0.001, 0.3, 100, "unequal"),
        (0.005, 0.0, 100, "unequal"), (0.005, 0.3, 100, "unequal"),
        (0.01, 0.0, 100, "unequal"), (0.01, 0.01, 100, "unequal"),
        (0.01, 0.1, 100, "unequal"), (0.01, 0.3, 100, "unequal"),
        (0.01, 0.3, 50, "unequal"), (0.01, 0.3, 200, "unequal"),
        (0.01, 0.3, 500, "unequal"),
        (0.01, 0.3, 100, "equal"), (0.01, 0.3, 100, "skew"),
        (0.02, 0.0, 100, "unequal"), (0.02, 0.3, 100, "unequal"),
        (0.05, 0.3, 100, "unequal"),
    ]
    VAL = [
        (0.01, 0.02, 100, "unequal"), (0.01, 0.15, 100, "unequal"),
        (0.01, 0.4, 100, "unequal"),
        (0.01, 0.2, 75, "unequal"), (0.01, 0.2, 150, "unequal"),
        (0.01, 0.2, 300, "unequal"),
        (0.005, 0.25, 100, "skew"), (0.02, 0.25, 100, "skew"),
        (0.0, 0.3, 100, "unequal"),          # boundary: zero failure rate
    ]
    # misspecification / adversarial validation scenarios (evaluated once)
    VAL_ADV = [
        (0.01, 0.3, 100, "unequal", "logit_normal", None),
        (0.01, 0.3, 100, "unequal", None, "two_component"),
    ]

    TRIALS_DEV = 300
    TRIALS_VAL = 300

    out = {"seed": SEED, "conf": CONF, "target": TARGET,
           "mu_grid": list(mu_grid), "rho_grid": list(rho_grid),
           "development": {}, "validation": {}, "validation_adversarial": {},
           "bayesian_boundary": {}}

    def run_grid(grid, trials, tag):
        for cfg in grid:
            mu, rho, C, md = cfg
            res = evaluate(rng, methods, mu, rho, C, trials, md)
            # M5 two-part gate = max(M1, M6): recompute coverage requires per-trial,
            # so approximate by evaluating max over a dedicated pass.
            out[tag][f"mu={mu}_rho={rho}_C={C}_md={md}"] = res

    # Development: full method set
    run_grid(DEV, TRIALS_DEV, "development")

    # M5 (R7 two-part gate) and M7 (Bayesian) — evaluated on the gate boundary set
    methods5 = {"M1_deff_CP": m1_deff_cp, "M6_permutation_inv": m6_permutation_inversion}
    r5 = {}
    for cfg in [(0.01, 0.0, 100, "unequal"), (0.01, 0.1, 100, "unequal"),
                (0.01, 0.3, 100, "unequal"), (0.01, 0.3, 200, "unequal"),
                (0.01, 0.3, 500, "unequal")]:
        mu, rho, C, md = cfg
        acc = evaluate(rng, methods5, mu, rho, C, TRIALS_DEV, md)
        # per-trial max combination
        m1_cov = acc["M1_deff_CP"]["coverage"]; m6_cov = acc["M6_permutation_inv"]["coverage"]
        # Recompute combined gate coverage directly:
        rng2 = np.random.default_rng(SEED ^ 0x5eed5eed)
        cov = 0; fa = 0; fr = 0; widths = []
        for _ in range(TRIALS_DEV):
            k, m = make_dgp(rng2, mu, rho, C, md)
            ub1 = m1_deff_cp(k, m)
            ub6 = m6_permutation_inversion(k, m, rng2)
            ub = max(ub1, ub6)
            cov += (ub >= mu); widths.append(ub)
            if mu == TARGET:
                fa += (ub <= TARGET); fr += (ub > TARGET)
        r5[f"mu={mu}_rho={rho}_C={C}_md={md}"] = {
            "M5_R7_gate": dict(coverage=cov / TRIALS_DEV,
                               false_accept=fa / TRIALS_DEV,
                               false_reject=fr / TRIALS_DEV,
                               mean_ub=float(np.mean(widths))),
            "M1_deff_CP": acc["M1_deff_CP"],
            "M6_permutation_inv": acc["M6_permutation_inv"]}
    out["r7_gate_boundary"] = r5

    # M7 Bayesian on the boundary configs
    for cfg in [(0.001, 0.3, 100, "unequal"), (0.005, 0.3, 100, "unequal"),
                (0.01, 0.0, 100, "unequal"), (0.01, 0.1, 100, "unequal"),
                (0.01, 0.3, 100, "unequal")]:
        mu, rho, C, md = cfg
        rng3 = np.random.default_rng(SEED ^ 0xB00)
        cov = 0; fa = 0; fr = 0; widths = []; t0 = time.perf_counter()
        TR = 200
        for _ in range(TR):
            k, m = make_dgp(rng3, mu, rho, C, md)
            ub = m7_bayes_beta_binom(k, m, mu_grid, rho_grid, logprior)
            cov += (ub >= mu); widths.append(ub)
            if mu == TARGET:
                fa += (ub <= TARGET); fr += (ub > TARGET)
        out["bayesian_boundary"][f"mu={mu}_rho={rho}_C={C}_md={md}"] = dict(
            coverage=cov / TR, false_accept=fa / TR, false_reject=fr / TR,
            mean_ub=float(np.mean(widths)),
            cost_s=round(time.perf_counter() - t0, 2), trials=TR)

    # Validation (untouched scenarios) + adversarial
    run_grid(VAL, TRIALS_VAL, "validation")
    run_grid(VAL_ADV, TRIALS_VAL, "validation_adversarial")

    json.dump(out, open("r7_results.json", "w"), indent=1)
    print("=== R7 dev: min coverage per method (want >=0.95) ===")
    for mn in methods:
        mnv = min(v[mn]["coverage"] for v in out["development"].values())
        print(f"  {mn:22s} min_coverage={mnv:.3f}")
    print("\n=== R7 two-part gate (M5) at boundary mu=0.01 ===")
    for kk, v in out["r7_gate_boundary"].items():
        print(f"  {kk}: " + "  ".join(f"{mn}={v[mn]['coverage']:.3f}/fa={v[mn]['false_accept']:.3f}"
                                      for mn in ["M5_R7_gate", "M1_deff_CP", "M6_permutation_inv"]))
    print("\n=== Bayesian (M7) boundary ===")
    for kk, v in out["bayesian_boundary"].items():
        print(f"  {kk}: coverage={v['coverage']:.3f} fa={v['false_accept']:.3f} mean_ub={v['mean_ub']:.4f}")


if __name__ == "__main__":
    main()
