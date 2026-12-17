#!/usr/bin/env python3
"""KSR-150 follow-up: (1) does a uniform (Beta(1,1)) mu prior fix Bayesian
under-coverage? (2) escalation: what cluster count C is required to get both
valid coverage and useful gate power? Fully seeded.
"""
import json
import numpy as np
from scipy import special, stats
import importlib.util

spec = importlib.util.spec_from_file_location("b", "ksr150_benchmark.py")
b = importlib.util.module_from_spec(spec)
spec.loader.exec_module(b)

SEED = 20261217
TARGET = 0.01


def bayes_prior(k, m, mu_prior="jeffreys"):
    ll = b.loglik_grid(k, m)
    MU = b.MU_GRID
    if mu_prior == "jeffreys":
        lp = -0.5 * np.log(MU * (1 - MU))
    elif mu_prior == "uniform":
        lp = np.zeros_like(MU)
    elif mu_prior == "shrink_away":   # Beta(1,3): pull mass away from 0
        lp = 3.0 * np.log(1 - MU)
    logpost = ll + lp[:, None]
    logpost -= logpost.max()
    post = np.exp(logpost)
    post /= post.sum()
    pmu = post.sum(axis=1)
    idx = int(np.searchsorted(np.cumsum(pmu), 0.95))
    return float(MU[min(idx, len(MU) - 1)])


def main():
    rng = np.random.default_rng(SEED)
    TRIALS = 500
    out = {"bayes_prior": {}, "escalation": {}}

    # (1) Bayesian prior comparison at the boundary
    for (mu, rho, C) in [(0.01, 0.3, 100), (0.01, 0.5, 100), (0.005, 0.3, 100)]:
        for prior in ["jeffreys", "uniform", "shrink_away"]:
            cov = fa = power = 0
            for _ in range(TRIALS):
                k, m = b.make_dgp(rng, mu, rho, C, "unequal")
                ub = bayes_prior(k, m, prior)
                cov += (ub >= mu)
                if mu == TARGET:
                    fa += (ub <= TARGET)
                if mu == TARGET / 2:
                    power += (ub <= TARGET)
            out["bayes_prior"][f"mu={mu}_rho={rho}_C={C}_{prior}"] = dict(
                coverage=round(cov / TRIALS, 3),
                false_accept=(round(fa / TRIALS, 3) if mu == TARGET else None),
                power=(round(power / TRIALS, 3) if mu == TARGET / 2 else None))

    # (2) escalation: power of the valid-but-wide floor method vs C
    for rho in [0.3, 0.5]:
        for C in [100, 200, 500, 1000, 2000]:
            cov = power = 0
            for _ in range(TRIALS):
                k, m = b.make_dgp(rng, 0.005, rho, C, "unequal")
                ub = b.m3_floor(k, m)  # the only always-valid simple method
                cov += (ub >= 0.005)
                power += (ub <= TARGET)
            out["escalation"][f"mu=0.005_rho={rho}_C={C}"] = dict(
                coverage=round(cov / TRIALS, 3), power=round(power / TRIALS, 3))

    json.dump(out, open("ksr150_escalation.json", "w"), indent=1)
    print("=== Bayesian prior comparison (coverage at mu=0.01; want >=0.95) ===")
    for kk, v in out["bayes_prior"].items():
        print(f"  {kk:36s} coverage={v['coverage']} fa={v['false_accept']} power={v['power']}")
    print("\n=== Escalation: floor-0.5 power at mu=0.005 (want >=0.1, ideally >=0.8) ===")
    for kk, v in out["escalation"].items():
        print(f"  {kk:30s} coverage={v['coverage']} power={v['power']}")


if __name__ == "__main__":
    main()
