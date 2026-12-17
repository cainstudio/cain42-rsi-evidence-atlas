#!/usr/bin/env python3
"""KSR-150: clustered-binary reliability estimator benchmark.

One-sided 95% upper bound on a clustered binary rate; coverage >=0.95 across
realistic + adversarial DGPs while retaining gate power. Preserves R6/R7 as
failed baselines; evaluates five genuinely distinct candidates.

Fully seeded (Generator, seed 20261217). Same seed + config -> identical JSON.
"""
from __future__ import annotations
import json
import numpy as np
from scipy import special, stats

SEED = 20261217
CONF = 0.95
ALPHA = 0.05
TARGET = 0.01

MU_GRID = np.logspace(-4, np.log10(0.5), 24)
RHO_GRID = np.logspace(-2.3, np.log10(0.9), 10)


def beta_from(mu, rho):
    if rho <= 0:
        return mu * 1e6, (1 - mu) * 1e6
    rho = min(max(rho, 1e-6), 0.999)
    return mu * (1 - rho) / rho, (1 - mu) * (1 - rho) / rho


def cp_upper(k, n):
    if n <= 0:
        return 1.0
    if k >= n:
        return 1.0
    return stats.beta.ppf(CONF, k + 1, n - k)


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
    if msb + (m0 - 1) * msw <= 0:
        return 0.0
    return float(np.clip((msb - msw) / (msb + (m0 - 1) * msw), 0.0, 0.99))


def deff_cp(k, m, rho):
    N = int(m.sum())
    deff = 1 + (m.mean() - 1) * rho
    return cp_upper(k.sum() / deff, max(1.0, N / deff))


# --- baselines ---
def m0_iid(k, m):
    return cp_upper(k.sum(), int(m.sum()))


def m1_point(k, m):
    return deff_cp(k, m, anova_icc(k, m))


def m2_margin(k, m):
    return deff_cp(k, m, min(0.9, anova_icc(k, m) + 0.2))


def m3_floor(k, m):
    return deff_cp(k, m, max(anova_icc(k, m), 0.5))


# --- candidates ---
def A_boot_icc(k, m, rng, B=49):
    C = len(k)
    iccs = np.empty(B)
    for b in range(B):
        idx = rng.integers(0, C, size=C)
        iccs[b] = anova_icc(k[idx], m[idx])
    return deff_cp(k, m, min(0.99, np.percentile(iccs, 95)))


def B_cr2_t(k, m):
    N = int(m.sum())
    C = len(k)
    if C <= 1 or N <= C:
        return 1.0
    pbar = k.sum() / N
    u = k - pbar * m
    u_adj = u / np.sqrt(np.clip(1 - m / N, 1e-12, None))
    V = (u_adj ** 2).sum() / (N * N)
    se = np.sqrt(V)
    return float(min(1.0, pbar + stats.t.ppf(0.95, C - 1) * se))


def C_logit_t(k, m):
    C = len(k)
    if C <= 1:
        return 1.0
    q = np.log((k + 0.5) / (m - k + 0.5))
    qbar = q.mean()
    sd = q.std(ddof=1)
    if sd == 0:
        sd = 1e-6
    q_ub = qbar + stats.t.ppf(0.95, C - 1) * sd / np.sqrt(C)
    return float(1.0 / (1.0 + np.exp(-q_ub)))


def loglik_grid(k, m):
    karr = k.astype(np.float64)
    marr = m.astype(np.float64)
    C = len(k)
    const = (special.gammaln(marr + 1) - special.gammaln(karr + 1)
             - special.gammaln(marr - karr + 1)).sum()
    MU, RHO = np.meshgrid(MU_GRID, RHO_GRID, indexing="ij")
    a = MU * (1 - RHO) / RHO
    b = (1 - MU) * (1 - RHO) / RHO
    ll = special.betaln(a[..., None] + karr[None, None, :],
                        b[..., None] + marr[None, None, :] - karr[None, None, :]).sum(axis=-1)
    return ll - C * special.betaln(a, b) + const


def D_bayes_from_grid(ll):
    MU = MU_GRID
    logprior_mu = -0.5 * np.log(MU * (1 - MU))
    logpost = ll + logprior_mu[:, None]
    logpost -= logpost.max()
    post = np.exp(logpost)
    post /= post.sum()
    pmu = post.sum(axis=1)
    idx = int(np.searchsorted(np.cumsum(pmu), CONF))
    return float(MU[min(idx, len(MU) - 1)])


def E_profile_from_grid(ll):
    MU = MU_GRID
    logL_hat = ll.max()
    ihat = int(np.unravel_index(np.argmax(ll), ll.shape)[0])
    profile = ll.max(axis=1)
    CHI = stats.chi2.ppf(1 - 2 * ALPHA, 1)
    # one-sided upper limit: largest theta NOT rejected.
    # reject H0: mu=theta (in favour of mu>theta) iff mu_hat > theta AND LR > CHI.
    rejected = (MU < MU[ihat]) & (2 * (logL_hat - profile) > CHI)
    not_rejected = ~rejected
    # upper limit = boundary between rejected (small theta) and not-rejected (large theta)
    return float(MU[not_rejected].min())


# --- DGP ---
def make_dgp(rng, mu, rho, C, sizes="unequal", misspec=None):
    if sizes == "equal":
        m = np.full(C, 10, dtype=np.int64)
    elif sizes == "unequal":
        m = rng.integers(2, 21, size=C).astype(np.int64)
    else:
        m = np.clip(np.floor(np.exp(rng.normal(2.0, 1.0, size=C))).astype(np.int64), 1, 80)

    if misspec == "logit_normal":
        eta = rng.normal(np.log(mu / (1 - mu)) if 0 < mu < 1 else -4.0, 0.8 + 1.5 * rho, size=C)
        p = 1.0 / (1.0 + np.exp(-eta))
    elif misspec == "two_component":
        split = max(1, int(0.85 * C))
        plow = mu * 0.2
        phigh = mu + 0.9 * (1 - mu) * rho if rho > 0 else mu
        p = np.concatenate([np.full(split, plow), np.full(C - split, phigh)])
    elif misspec == "outlier_cluster":
        a, b = beta_from(mu, rho)
        p = rng.beta(a, b, size=C)
        p[0] = min(1.0, mu * 20)
        m[0] = 300
    else:
        if mu <= 0:
            p = np.zeros(C)
        else:
            a, b = beta_from(mu, rho)
            p = rng.beta(a, b, size=C)
    p = np.clip(p, 0.0, 1.0)

    if misspec == "missing":
        keep = rng.random(size=C) > 0.2
        m = np.maximum(m * keep, 1)
    k = rng.binomial(np.maximum(m, 1), p).astype(np.int64)
    return k, np.maximum(m, 1)


def run_cfg2(rng, mu, rho, C, sizes, trials, misspec=None):
    """Per-trial coverage accounting (single pass)."""
    acc = {mn: dict(cov=0, fa=0, power=0, ub=0.0) for mn in
           ["M0_iid", "M1_point", "M2_margin", "M3_floor", "A_boot_icc",
            "B_cr2_t", "C_logit_t", "D_bayes", "E_profile"]}
    for _ in range(trials):
        k, m = make_dgp(rng, mu, rho, C, sizes, misspec)
        ubs = {}
        ubs["M0_iid"] = m0_iid(k, m)
        ubs["M1_point"] = m1_point(k, m)
        ubs["M2_margin"] = m2_margin(k, m)
        ubs["M3_floor"] = m3_floor(k, m)
        ubs["A_boot_icc"] = A_boot_icc(k, m, rng)
        ubs["B_cr2_t"] = B_cr2_t(k, m)
        ubs["C_logit_t"] = C_logit_t(k, m)
        ll = loglik_grid(k, m)
        ubs["D_bayes"] = D_bayes_from_grid(ll)
        ubs["E_profile"] = E_profile_from_grid(ll)
        for mn, ub in ubs.items():
            acc[mn]["ub"] += ub
            acc[mn]["cov"] += (ub >= mu)
            if mu == TARGET:
                acc[mn]["fa"] += (ub <= TARGET)
            if mu == TARGET / 2:
                acc[mn]["power"] += (ub <= TARGET)
    out = {}
    for mn, d in acc.items():
        out[mn] = dict(
            coverage=round(d["cov"] / trials, 4),
            false_acceptance=(round(d["fa"] / trials, 4) if mu == TARGET else None),
            power=(round(d["power"] / trials, 4) if mu == TARGET / 2 else None),
            mean_ub=round(d["ub"] / trials, 5))
    return out


def main():
    rng = np.random.default_rng(SEED)
    TRIALS = 300
    out = {"seed": SEED, "conf": CONF, "target": TARGET,
           "mu_grid": list(MU_GRID), "rho_grid": list(RHO_GRID),
           "dev": {}, "validation": {}, "adversarial": {}}

    for rho in [0.0, 0.1, 0.3, 0.5]:
        for C in [50, 100]:
            out["dev"][f"mu=0.01_rho={rho}_C={C}"] = run_cfg2(rng, 0.01, rho, C, "unequal", TRIALS)

    val = [(0.005, 0.15, 100, "unequal"), (0.005, 0.4, 150, "unequal"),
           (0.01, 0.15, 75, "unequal"), (0.01, 0.4, 150, "unequal"),
           (0.01, 0.3, 100, "skew"), (0.02, 0.4, 150, "unequal")]
    for (mu, rho, C, sz) in val:
        out["validation"][f"mu={mu}_rho={rho}_C={C}_{sz}"] = run_cfg2(rng, mu, rho, C, sz, TRIALS)

    for ms in ["logit_normal", "two_component", "outlier_cluster", "missing"]:
        out["adversarial"][f"mu=0.01_rho=0.3_C=100_{ms}"] = run_cfg2(rng, 0.01, 0.3, 100, "unequal", TRIALS, misspec=ms)

    json.dump(out, open("ksr150_results.json", "w"), indent=1)

    print("=== dev: coverage at mu=0.01 ===")
    for kk, v in out["dev"].items():
        print("  " + kk.ljust(22) + "  ".join(f"{mn}={v[mn]['coverage']:.3f}" for mn in
              ["M1_point", "M2_margin", "M3_floor", "A_boot_icc", "B_cr2_t", "C_logit_t", "D_bayes", "E_profile"]))
    print("\n=== validation ===")
    for kk, v in out["validation"].items():
        print("  " + kk.ljust(24) + "  ".join(f"{mn}={v[mn]['coverage']:.3f}" for mn in
              ["M2_margin", "M3_floor", "A_boot_icc", "B_cr2_t", "C_logit_t", "D_bayes", "E_profile"]))
    print("\n=== power at mu=0.005 ===")
    for kk, v in out["validation"].items():
        if "mu=0.005" in kk:
            print("  " + kk.ljust(24) + "  ".join(f"{mn}={v[mn]['power']:.3f}" for mn in
                  ["M3_floor", "A_boot_icc", "B_cr2_t", "C_logit_t", "D_bayes", "E_profile"]))
    print("\n=== adversarial (mu=0.01 rho=0.3 C=100) ===")
    for kk, v in out["adversarial"].items():
        print("  " + kk.ljust(26) + "  ".join(f"{mn}={v[mn]['coverage']:.3f}" for mn in
              ["M2_margin", "M3_floor", "A_boot_icc", "B_cr2_t", "C_logit_t", "D_bayes", "E_profile"]))


if __name__ == "__main__":
    main()
