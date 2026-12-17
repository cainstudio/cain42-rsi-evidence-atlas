"""KSR-145 Blocker D: clustered-binary reliability upper-bound methods calibration.
SYNTHETIC DATA ONLY. stdlib + numpy + scipy. Reproducible (fixed seed).

Goal: find a one-sided 95% upper bound on a clustered binary rate whose empirical
coverage is >= 0.95 across realistic DGPs, while remaining informative.

Methods compared:
  M0 iid Clopper-Pearson (baseline, known anti-conservative under clustering)
  M1 design-effect-adjusted Clopper-Pearson (n_eff = N/deff)
  M2 cluster percentile bootstrap
  M3 cluster-level t-interval on the mean of per-cluster rates (conservative)
  M4 beta-binomial empirical-Bayes (MoM hyperparams -> beta posterior quantile)

DGP: C clusters, sizes m_i; p_i ~ Beta(a,b) with mean mu and ICC rho; k_i ~ Binom(m_i,p_i).
"""
from __future__ import annotations
import json
import numpy as np
from scipy import stats

SEED = 20261217
rng = np.random.default_rng(SEED)
CONF = 0.95

def beta_from(mu, rho):
    if rho <= 0:
        return mu * 1e6, (1 - mu) * 1e6
    a = mu * (1 - rho) / rho
    b = (1 - mu) * (1 - rho) / rho
    return a, b

def cp_upper(k, n, conf=CONF):
    if k >= n:
        return 1.0
    return stats.beta.ppf(conf, k + 1, n - k)

def anova_icc(k, m):
    C = len(k)
    N = m.sum()
    p_i = k / m
    pbar = k.sum() / N
    m0 = (N - (m * m).sum() / N) / (C - 1)
    ssb = (m * (p_i - pbar) ** 2).sum()
    ssw = (m * p_i * (1 - p_i)).sum()
    msb = ssb / (C - 1)
    msw = ssw / (N - C)
    rho = (msb - msw) / (msb + (m0 - 1) * msw)
    return max(0.0, min(rho, 0.99))

def m1_deff_cp(k, m):
    N = int(m.sum())
    rho = anova_icc(k, m)
    mbar = m.mean()
    deff = 1 + (mbar - 1) * rho
    n_eff = max(1.0, N / deff)
    k_eff = k.sum() / deff
    return cp_upper(k_eff, n_eff)

def m2_cluster_bootstrap(k, m, B=999):
    C = len(k)
    idx = rng.integers(0, C, size=(B, C))
    rates = (k[idx].sum(axis=1) / m[idx].sum(axis=1))
    return np.percentile(rates, 95)

def m3_cluster_t(k, m):
    C = len(k)
    p_i = k / m
    pbar = p_i.mean()
    se = p_i.std(ddof=1) / np.sqrt(C) if C > 1 else 1.0
    return min(1.0, pbar + stats.t.ppf(0.95, C - 1) * se)

def m4_beta_binom(k, m):
    mu0 = k.sum() / m.sum()
    rho = anova_icc(k, m)
    if rho <= 0:
        rho = 1e-3
    a, b = beta_from(mu0, rho)
    a_post = a + k.sum()
    b_post = b + (m - k).sum()
    return stats.beta.ppf(0.95, a_post, b_post)

METHODS = {"M0_iid_CP": lambda k, m: cp_upper(k.sum(), int(m.sum())),
           "M1_deff_CP": m1_deff_cp,
           "M2_cluster_boot": m2_cluster_bootstrap,
           "M3_cluster_t": m3_cluster_t,
           "M4_beta_binom_EB": m4_beta_binom}

def make_dgp(mu, rho, C, m_dist="unequal"):
    if m_dist == "equal":
        m = np.full(C, 10)
    elif m_dist == "unequal":
        m = rng.integers(2, 21, size=C)
    elif m_dist == "skew":
        m = np.clip(rng.lognormal(2.0, 0.8, size=C).astype(int), 1, 60)
    a, b = beta_from(mu, rho)
    p = stats.beta.rvs(a, b, size=C)
    k = stats.binom.rvs(m, p)
    return k, m.astype(np.int64)

def run():
    out = {}
    grid = [(mu, rho, C, md)
            for mu in [0.001, 0.005, 0.01, 0.02]
            for rho in [0.01, 0.1, 0.3]
            for C in [50, 100, 200]
            for md in ["unequal"]]
    trials = 500
    TARGET = 0.01
    for (mu, rho, C, md) in grid:
        cov = {mn: 0 for mn in METHODS}
        width = {mn: [] for mn in METHODS}
        gate_pass = {mn: 0 for mn in METHODS}   # upper bound <= 1%
        for _ in range(trials):
            k, m = make_dgp(mu, rho, C, md)
            for mn, f in METHODS.items():
                ub = f(k, m)
                cov[mn] += (ub >= mu)
                width[mn].append(ub)
                gate_pass[mn] += (ub <= TARGET)
        out[f"mu={mu}_rho={rho}_C={C}"] = {
            mn: dict(coverage=round(cov[mn] / trials, 3),
                     mean_ub=round(float(np.mean(width[mn])), 5),
                     gate_pass=round(gate_pass[mn] / trials, 3))
            for mn in METHODS}
    return out

if __name__ == "__main__":
    res = run()
    json.dump(res, open("r6_results.json", "w"), indent=1)
    # summary: min coverage per method across all DGPs, and gate behavior
    mins = {mn: min(v[mn]["coverage"] for v in res.values()) for mn in METHODS}
    print("=== R6 methods: min coverage over grid (want >=0.95) ===")
    for mn in METHODS:
        print(f"  {mn:20s} min_coverage={mins[mn]:.3f}")
    print("\n=== gate-pass at mu=0.01 (should be ~type-I low) and mu=0.02 (should be ~0) ===")
    for mu in [0.01, 0.02]:
        row = [v for kk, v in res.items() if kk.startswith(f"mu={mu}")][0]
        print(f"  mu={mu}: " + " ".join(f"{mn.split('_')[0]}={row[mn]['gate_pass']}" for mn in METHODS))
    print("\n=== full detail (mu=0.005, rho=0.1, C=100) ===")
    print(json.dumps(res["mu=0.005_rho=0.1_C=100"], indent=1))
