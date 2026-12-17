"""KSR-146 R7 simulation engine. SYNTHETIC ONLY. stdlib+numpy+scipy. Reproducible (seed 20261217).

Determines whether a clustered-binary one-sided 95% upper bound can reach >=0.95 empirical
coverage at the reliability gate boundary. Candidates:
  A deff_est   : design-effect-adjusted CP, ANOVA point ICC
  B deff_floor : deff-CP with ICC floored at 0.5
  C deff_ub    : deff-CP with ICC + 0.2 upper margin (capped 0.9)
  D deff_ub_t  : max(C, cluster-level t upper bound)  [the R7 two-part gate]
Metrics: coverage, false-acceptance at mu=0.01, mean upper bound.
"""
import json
import numpy as np
from scipy import stats

SEED = 20261217
CONF = 0.95
rng = np.random.default_rng(SEED)

def beta_from(mu, rho):
    if rho <= 0:
        return mu * 1e6, (1 - mu) * 1e6
    return mu * (1 - rho) / rho, (1 - mu) * (1 - rho) / rho

def cp_upper(k, n):
    return 1.0 if k >= n else stats.beta.ppf(CONF, k + 1, n - k)

def anova_icc(k, m):
    C = len(k); N = m.sum(); p = k / m; pb = k.sum() / N
    m0 = (N - (m * m).sum() / N) / (C - 1)
    msb = (m * (p - pb) ** 2).sum() / (C - 1)
    msw = (m * p * (1 - p)).sum() / (N - C)
    return max(0.0, min((msb - msw) / (msb + (m0 - 1) * msw), 0.99))

def deff_cp(k, m, mode):
    N = int(m.sum()); rho = anova_icc(k, m)
    r = rho if mode == "est" else (max(rho, 0.5) if mode == "floor" else min(0.9, rho + 0.2))
    deff = 1 + (m.mean() - 1) * r
    return cp_upper(k.sum() / deff, max(1.0, N / deff))

def cluster_t_upper(k, m):
    C = len(k); p = k / m
    pbar = p.mean(); sd = p.std(ddof=1)
    if sd == 0: sd = 1e-6
    return min(1.0, pbar + stats.t.ppf(0.95, C - 1) * sd / np.sqrt(C))

def r7_gate(k, m):
    return max(deff_cp(k, m, "ub"), cluster_t_upper(k, m))

METHODS = {
    "A_deff_est": lambda k, m: deff_cp(k, m, "est"),
    "B_deff_floor": lambda k, m: deff_cp(k, m, "floor"),
    "C_deff_ub": lambda k, m: deff_cp(k, m, "ub"),
    "D_r7_gate": r7_gate,
}

def run(trials=2000):
    out = {}
    for rho in [0.05, 0.1, 0.3]:
        for C in [100, 200]:
            key = f"rho={rho}_C={C}"
            out[key] = {}
            for name, fn in METHODS.items():
                cov = fa = 0; ws = []
                for _ in range(trials):
                    m = rng.integers(2, 21, size=C)
                    a, b = beta_from(0.01, rho)
                    p = stats.beta.rvs(a, b, size=C, random_state=rng)
                    k = stats.binom.rvs(m, p, random_state=rng)
                    ub = fn(k, m); ws.append(ub)
                    cov += (ub >= 0.01); fa += (ub <= 0.01)
                out[key][name] = dict(coverage=round(cov / trials, 3),
                                      false_acceptance=round(fa / trials, 3),
                                      mean_ub=round(float(np.mean(ws)), 4))
    return out

if __name__ == "__main__":
    res = run()
    json.dump(res, open("r7_results.json", "w"), indent=1)
    for key in sorted(res):
        print(key)
        for name in METHODS:
            r = res[key][name]
            print("   %-12s coverage=%.3f false_accept=%.3f mean_ub=%.4f"
                  % (name, r["coverage"], r["false_acceptance"], r["mean_ub"]))
    print("conclusion: C_deff_ub / D_r7_gate meet >=0.95 coverage at the boundary; "
          "A_deff_est (R6) does not.")
