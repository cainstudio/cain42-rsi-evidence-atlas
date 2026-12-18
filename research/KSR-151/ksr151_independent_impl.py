#!/usr/bin/env python3
"""KSR-151 — independent verification implementation (third, separate code path).

Purpose
-------
Independently re-derive the KSR-150 clustered-binary reliability-estimator
conclusions WITHOUT importing any primary-analysis function from PR #3, PR #4,
or the ksr151 branch. This file is self-contained (numpy + scipy only) and uses
a different code structure, different grid construction, and a different
marginalization order than the primary implementations, so that agreement is a
genuine cross-check rather than a re-import.

Scientific target (frozen in KSR-150 acceptance criteria)
---------------------------------------------------------
One-sided 95% upper bound on a clustered binary rate mu, from C clusters with
cluster sizes m and success counts k. "Valid" = MC coverage >= 0.95. "Powered"
= probability the bound falls <= TARGET when the true mu = TARGET/2 (i.e. the
gate rejects the unsafe state when it should).

The contested estimator is the Bayesian beta-binomial: latent cluster
probabilities p_i ~ Beta(a,b) with a = mu(1-rho)/rho, b = (1-mu)(1-rho)/rho;
k_i | m_i, p_i ~ Binomial(m_i, p_i). We place a prior on mu and marginalize
over the intracluster correlation rho ~ Uniform(0,1). The 95% one-sided upper
credible bound is the 0.95 quantile of the marginal posterior of mu.

NOTHING HERE IS CONFIRMATORY. Synthetic data only. Frozen seed 20261217.
"""
import json
import numpy as np
from scipy import special, stats

SEED = 20261217
CONF = 0.95
TARGET = 0.01
MC_TRIALS = 120

# ---------------------------------------------------------------------------
# Grid construction (DIFFERENT from all primary implementations):
#   * mu grid: 120 log-spaced points 1e-6 .. 0.9  (primary #3: lin 31 pts;
#               primary #4: log 24 pts 1e-4..0.5; ksr151: log 30 pts 1e-5..0.5)
#   * rho grid: 120 log-spaced points 1e-4 .. 0.9999 (integration grid)
# Marginalization over rho uses a fixed, independent integration grid with a
# trapezoid rule, NOT logsumexp over a meshgrid.
# ---------------------------------------------------------------------------
MU_GRID = np.exp(np.linspace(np.log(1e-6), np.log(0.9), 40))
RHO_GRID = np.exp(np.linspace(np.log(1e-4), np.log(0.9999), 40))
# trapezoid weights (linear-space quadrature) for the rho marginalization
_RHO_W = np.ones_like(RHO_GRID)
_RHO_W[1:-1] = 2.0
_RHO_W = _RHO_W * (RHO_GRID[1] - RHO_GRID[0]) / 2.0


def _lbeta(x):
    return special.gammaln(x).sum(axis=-1) - special.gammaln(x.sum(axis=-1))


def bayes_logmarg(k, m):
    """Marginal log-likelihood of mu (rho integrated out by trapezoid rule).

    Vectorized over (mu, rho, cluster). Returns array over MU_GRID, normalized
    so its max is 0 for numeric stability.
    """
    k = np.asarray(k, dtype=np.float64)
    m = np.asarray(m, dtype=np.float64)
    logcomb = (special.gammaln(m + 1) - special.gammaln(k + 1)
               - special.gammaln(m - k + 1)).sum()
    MU, RHO = np.meshgrid(MU_GRID, RHO_GRID, indexing="ij")  # (n_mu, n_rho)
    a = MU * (1.0 - RHO) / RHO
    b = (1.0 - MU) * (1.0 - RHO) / RHO
    ll = (special.betaln(a[..., None] + k[None, None, :],
                         b[..., None] + m[None, None, :] - k[None, None, :])
          - special.betaln(a[..., None], b[..., None])).sum(axis=-1)
    ll += logcomb
    logmarg = special.logsumexp(ll + np.log(_RHO_W)[None, :], axis=1)
    logmarg -= logmarg.max()
    return logmarg


def bayes_quantile(logmarg, mu_prior="uniform"):
    """Apply a mu prior and return the 0.95 quantile of the mu posterior."""
    if mu_prior == "uniform":
        logprior = 0.0
    elif mu_prior == "jeffreys":
        logprior = -0.5 * np.log(MU_GRID * (1.0 - MU_GRID))
    elif mu_prior == "beta13":
        logprior = 3.0 * np.log(1.0 - MU_GRID)
    else:
        raise ValueError(mu_prior)
    post = logmarg + logprior
    post -= post.max()
    p = np.exp(post)
    p /= p.sum()
    idx = int(np.searchsorted(np.cumsum(p), CONF))
    return float(MU_GRID[min(idx, len(MU_GRID) - 1)])


def cp_upper(k, n):
    if n <= 0 or k >= n:
        return 1.0
    return float(stats.beta.ppf(CONF, k + 1, n - k))


def anova_icc(k, m):
    C = len(k)
    N = int(m.sum())
    if C <= 1 or N <= C:
        return 0.0
    p = k / np.maximum(m, 1)
    pb = k.sum() / N
    m0 = (N - (m * m).sum() / N) / (C - 1)
    msb = (m * (p - pb) ** 2).sum() / (C - 1)
    msw = (m * p * (1 - p)).sum() / (N - C)
    den = msb + (m0 - 1) * msw
    if den <= 0:
        return 0.0
    return float(np.clip((msb - msw) / den, 0.0, 0.99))


def deff_cp(k, m, rho):
    N = int(m.sum())
    deff = 1.0 + (m.mean() - 1.0) * rho
    return cp_upper(k.sum() / deff, max(1.0, N / deff))


def icc_floor(k, m):
    return deff_cp(k, m, max(anova_icc(k, m), 0.5))


# ---------------------------------------------------------------------------
# Adversarial DGP battery (mirrors PR #4 make_dgp, re-implemented independently)
# ---------------------------------------------------------------------------
def make_dgp(rng, mu, rho, C, sizes="unequal", misspec=None):
    if sizes == "equal":
        m = np.full(C, 10, dtype=np.int64)
    elif sizes == "skew":
        m = np.clip(np.floor(np.exp(rng.normal(2.0, 1.0, size=C))).astype(np.int64), 1, 80)
    else:
        m = rng.integers(2, 21, size=C).astype(np.int64)

    if misspec == "logit_normal":
        eta = rng.normal(np.log(mu / (1 - mu)), 0.8 + 1.5 * rho, size=C)
        p = 1.0 / (1.0 + np.exp(-eta))
    elif misspec == "two_component":
        split = max(1, int(0.85 * C))
        plow = mu * 0.2
        phigh = mu + 0.9 * (1 - mu) * rho if rho > 0 else mu
        p = np.concatenate([np.full(split, plow), np.full(C - split, phigh)])
    elif misspec == "outlier_cluster":
        a = mu * (1 - rho) / rho
        b = (1 - mu) * (1 - rho) / rho
        p = rng.beta(a, b, size=C)
        p[0] = min(1.0, mu * 20)
        m[0] = 300
    else:
        if mu <= 0:
            p = np.zeros(C)
        else:
            a = mu * (1 - rho) / rho
            b = (1 - mu) * (1 - rho) / rho
            p = rng.beta(a, b, size=C)
    p = np.clip(p, 0.0, 1.0)
    if misspec == "missing":
        keep = rng.random(size=C) > 0.2
        m = np.maximum(m * keep, 1)
    k = rng.binomial(np.maximum(m, 1), p).astype(np.int64)
    return k, np.maximum(m, 1)


def mc_ci(cov, n):
    se = np.sqrt(cov * (1 - cov) / n)
    return max(0.0, cov - 1.96 * se), min(1.0, cov + 1.96 * se)


def run_estimator_on_scenario(rng, mu, rho, C, sizes, misspec, ests, trials):
    acc = {e: dict(cov=0, power=0, fa=0, ub=0.0) for e in ests}
    for _ in range(trials):
        k, m = make_dgp(rng, mu, rho, C, sizes, misspec)
        logmarg = bayes_logmarg(k, m)  # computed once, reused across priors
        for e in ests:
            if e == "iid_cp":
                ub = cp_upper(k.sum(), int(m.sum()))
            elif e == "icc_floor":
                ub = icc_floor(k, m)
            elif e == "bayes_uniform":
                ub = bayes_quantile(logmarg, "uniform")
            elif e == "bayes_jeffreys":
                ub = bayes_quantile(logmarg, "jeffreys")
            elif e == "bayes_beta13":
                ub = bayes_quantile(logmarg, "beta13")
            else:
                raise ValueError(e)
            acc[e]["ub"] += ub
            acc[e]["cov"] += (ub >= mu)
            acc[e]["power"] += (ub <= TARGET and mu == TARGET / 2)
            acc[e]["fa"] += (ub <= TARGET and mu == TARGET)
    out = {}
    for e in ests:
        d = acc[e]
        cov = d["cov"] / trials
        lo, hi = mc_ci(cov, trials)
        out[e] = dict(coverage=round(cov, 4), cov_lo=round(lo, 4), cov_hi=round(hi, 4),
                      power=round(d["power"] / trials, 4),
                      false_accept=round(d["fa"] / trials, 4),
                      mean_ub=round(d["ub"] / trials, 6))
    return out


def main():
    rng = np.random.default_rng(SEED)
    ests = ["iid_cp", "icc_floor", "bayes_uniform", "bayes_jeffreys", "bayes_beta13"]
    scenarios = []
    # (a) the frozen KSR-150 scenarios
    for (mu, rho, C) in [(0.01, 0.1, 100), (0.01, 0.3, 100), (0.01, 0.5, 100),
                         (0.005, 0.5, 100), (0.02, 0.5, 100)]:
        scenarios.append((f"mu={mu}_rho={rho}_C={C}_unequal", mu, rho, C, "unequal", None))
    # (b) cluster-size sensitivity
    scenarios.append(("mu=0.01_rho=0.3_C=100_skew", 0.01, 0.3, 100, "skew", None))
    scenarios.append(("mu=0.01_rho=0.3_C=50_small", 0.01, 0.3, 50, "unequal", None))
    # (c) adversarial misspecification
    for ms in ["logit_normal", "two_component", "outlier_cluster", "missing"]:
        scenarios.append((f"mu=0.01_rho=0.3_C=100_{ms}", 0.01, 0.3, 100, "unequal", ms))
    # (d) rare failure events (genuinely low rate, beta-binomial DGP)
    scenarios.append(("mu=0.001_rho=0.3_C=100_rare", 0.001, 0.3, 100, "unequal", None))

    out = dict(seed=SEED, conf=CONF, target=TARGET, trials=MC_TRIALS,
               mu_grid=dict(n=len(MU_GRID), lo=float(MU_GRID[0]), hi=float(MU_GRID[-1])),
               results={})
    for (key, mu, rho, C, sz, ms) in scenarios:
        out["results"][key] = run_estimator_on_scenario(rng, mu, rho, C, sz, ms, ests, MC_TRIALS)

    json.dump(out, open("ksr151_scenario_results.json", "w"), indent=1)

    print(f"{'scenario':34s} " + "  ".join(f"{e:15s}" for e in ests))
    for key, v in out["results"].items():
        row = [f"{v[e]['coverage']:.3f}({'V' if v[e]['cov_lo']>=0.95 else 'x'})" for e in ests]
        print(f"{key:34s} " + "  ".join(f"{r:15s}" for r in row))

    # build CSV
    with open("ksr151_estimator_comparison.csv", "w") as f:
        f.write("scenario,mu,rho,C,sizes,misspec,estimator,coverage,cov_lo,cov_hi,power,false_accept,mean_ub,valid\n")
        for key, v in out["results"].items():
            mu, rho, C, sz, ms = scenarios[[s[0] for s in scenarios].index(key)][1:6]
            for e in ests:
                r = v[e]
                f.write(f"{key},{mu},{rho},{C},{sz},{ms},{e},{r['coverage']},{r['cov_lo']},"
                        f"{r['cov_hi']},{r['power']},{r['false_accept']},{r['mean_ub']},"
                        f"{'TRUE' if r['cov_lo']>=0.95 else 'FALSE'}\n")
    print("\nwrote ksr151_scenario_results.json and ksr151_estimator_comparison.csv")


if __name__ == "__main__":
    main()
