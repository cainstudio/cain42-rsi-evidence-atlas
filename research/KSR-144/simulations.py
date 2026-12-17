"""KSR-144 design-stage synthetic simulations. SYNTHETIC DATA ONLY — no experimental findings.
Reproducible (fixed seeds). Stdlib + numpy + scipy. Written by a Claude session.
Fast version: reliability gate uses the exact binomial CDF with a precomputed k_max threshold.
"""
from __future__ import annotations
import json, math
import numpy as np
from scipy import stats

SEED = 20261217
rng = np.random.default_rng(SEED)
CONF = 0.95
TARGET_FP = 0.01
OUT = {}

def cp_upper(k, n, conf=CONF):
    if k >= n:
        return 1.0
    return stats.beta.ppf(conf, k + 1, n - k)

def cp_ci(k, n, conf=CONF):
    lo = 0.0 if k == 0 else stats.beta.ppf((1 - conf) / 2, k, n - k + 1)
    hi = 1.0 if k == n else stats.beta.ppf((1 + conf) / 2, k + 1, n - k)
    return lo, hi

# ------------------------------------------------------------------ S1 reliability
def kmax_for(n, target=TARGET_FP, conf=CONF):
    """Largest k with CP one-sided upper bound <= target."""
    lo, hi = 0, n
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if cp_upper(mid, n, conf) <= target:
            lo = mid
        else:
            hi = mid - 1
    return lo

def s1():
    true_fps = [0.0, 0.001, 0.002, 0.005, 0.0075, 0.01, 0.015, 0.02]
    sizes = [299, 628, 1000, 1441, 2000]
    gate_pass = {}
    for n in sizes:
        kmax = kmax_for(n)
        for tfp in true_fps:
            # pass iff k <= kmax, k ~ Binom(n, tfp)
            gate_pass[(tfp, n)] = float(stats.binom.cdf(kmax, n, tfp))
            OUT.setdefault("kmax", {})[n] = kmax
    # coverage: CP one-sided upper is conservative by construction (>=95% for all p); verify 2 pts
    coverage_pts = {}
    for n in [299, 1000]:
        for tfp in [0.002, 0.01]:
            kmax = kmax_for(n)
            # actual coverage = P(k such that true_fp <= upper(k)); = P(k <= kmax) when upper(kmax+1)>tfp
            coverage_pts[(tfp, n)] = float(stats.binom.cdf(kmax, n, tfp))
    # dependence: beta-binomial clustering (ICC rho), cluster size m; exact via P(k<=kmax)
    m = 10
    dep = {}
    for tfp in [0.002, 0.005, 0.01]:
        for rho in [0.0, 0.02, 0.1, 0.3]:
            n_clusters = 100
            n = n_clusters * m
            kmax = kmax_for(n)
            # beta-binomial total-k distribution: simulate (fast, vectorized)
            a = tfp * (1 - rho) / rho if rho > 0 else tfp * 1e6
            b = (1 - tfp) * (1 - rho) / rho if rho > 0 else (1 - tfp) * 1e6
            passes = 0
            n_sim = 2000
            p_clust = stats.beta.rvs(a, b, size=(n_sim, n_clusters))
            k = stats.binom.rvs(m, p_clust).sum(axis=1).astype(int)
            dep[(tfp, rho)] = round(float((k <= kmax).mean()), 4)
    # recall floor
    recall_ci = {f"{k}/{n}": [round(x, 4) for x in cp_ci(k, n)]
                 for k, n in [(31, 34), (32, 34), (34, 34), (95, 100), (90, 100), (180, 200)]}
    recall_power = {}
    for n in [34, 60, 100, 200, 300]:
        crit = stats.binom.ppf(1 - 0.05, n, 0.95)
        recall_power[n] = round(float(stats.binom.cdf(crit, n, 0.90)), 4)
    OUT["s1"] = dict(gate_pass=gate_pass, coverage_pts=coverage_pts, dependence=dep,
                     recall_ci=recall_ci, recall_power=recall_power)
    print("[S1 reliability] gate-pass probability (tfp rows x n cols); kmax per n:")
    print("   kmax:", OUT["kmax"])
    for tfp in true_fps:
        print(f"   tfp={tfp:.3f}: " + " ".join(f"{gate_pass[(tfp,n)]:.3f}" for n in sizes))
    print("   dependence pass prob (tfp, rho):", dep)
    print("   recall CI:", recall_ci)
    print("   recall power (n -> power to detect 0.90 vs 0.95):", recall_power)

# ------------------------------------------------------------------ S2 transfer
def paired_power(effect, sd, n, alpha, one_sided=True):
    ncp = effect / (sd / math.sqrt(n)); df = n - 1
    if one_sided:
        return float(stats.nct.sf(stats.t.ppf(1 - alpha, df), df, ncp))
    crit = stats.t.ppf(1 - alpha / 2, df)
    return float(stats.nct.sf(crit, df, ncp) + stats.nct.cdf(-crit, df, ncp))

def s2():
    effects = [0.0, 0.05, 0.10, 0.15, 0.20]; sds = [0.03, 0.05, 0.08]; ns = [20, 40]
    grid = {(sd, n): [round(paired_power(e, sd, n, 0.05), 4) for e in effects] for sd in sds for n in ns}
    grid_holm = {sd: [round(paired_power(e, sd, 20, 0.005), 4) for e in effects] for sd in sds}
    ni = {}
    for sd_a in [0.01, 0.02, 0.03]:
        for n in [20, 40]:
            ncp = (0.02 - (-0.01)) / (sd_a / math.sqrt(n))
            ni[(sd_a, n)] = round(float(stats.nct.sf(stats.t.ppf(0.95, n - 1), n - 1, ncp)), 4)
    OUT["s2"] = dict(grid=grid, grid_holm=grid_holm, noninferiority=ni)
    print("\n[S2 transfer] power (effect -> power):")
    for sd in sds:
        print(f"   sd={sd} n=20:", " ".join(f"{e}:{grid[(sd,20)][i]}" for i, e in enumerate(effects)))
        print(f"   sd={sd} n=40:", " ".join(f"{e}:{grid[(sd,40)][i]}" for i, e in enumerate(effects)))
    print("   holm alpha=.005 (n=20):", grid_holm)
    print("   NI power (sd_acc,n):", ni)

# ------------------------------------------------------------------ S3 second-order
def s3():
    effects = [0.0, 0.01, 0.02, 0.05]; sd = 0.022; n = 30
    base = [round(paired_power(e, sd, n, 0.05), 4) for e in effects]
    holm = [round(paired_power(e, sd, n, 0.05 / 10), 4) for e in effects]
    contrast = paired_power(0.0, sd, n, 0.05)
    OUT["s3"] = dict(power=dict(zip(effects, base)), power_holm=dict(zip(effects, holm)),
                     compute_only_contrast=contrast)
    print("\n[S3 second-order] n=30 sd=0.022: power", dict(zip(effects, base)),
          "holm", dict(zip(effects, holm)), "compute-only contrast", round(contrast, 4))

# ------------------------------------------------------------------ S4 compounding
def s4():
    g = 8; L = 16; sd = 0.02; n_trials = 2000
    def sim(shape):
        sig = 0
        for _ in range(n_trials):
            bsum = bs2 = 0.0
            for _li in range(L):
                gap = shape + rng.normal(0, sd, g)
                gains = np.diff(gap)
                b = np.polyfit(np.arange(1, len(gains) + 1), gains, 1)[0]
                bsum += b; bs2 += b * b
            mb = bsum / L
            se = math.sqrt((bs2 / L - mb * mb) / (L - 1))
            if mb / se > stats.t.ppf(0.975, L - 1):
                sig += 1
        return sig / n_trials
    profiles = {
        "zero": np.zeros(g),
        "constant": 0.02 * np.arange(g),
        "diminishing": 0.05 * (1 - np.exp(-0.4 * np.arange(g))),
        "accelerating": 0.004 * np.arange(g) ** 2,
        "plateau": 0.05 * (1 - np.exp(-np.arange(g) / 1.0)),
        "regression": -0.02 * np.arange(g),
    }
    fp = {name: round(sim(shape), 4) for name, shape in profiles.items()}
    se_gap = sd * math.sqrt(12.0 / (g * (g * g - 1.0)))
    # leave-one-lineage-out on accelerating
    OUT["s4"] = dict(generations=g, lineages=L, sd=sd, slope_se_gap=round(se_gap, 5),
                     compounding_declared_rate=fp)
    print("\n[S4 compounding] P(compounding declared), L=16 g=8:")
    for k, v in fp.items():
        print(f"   {k:12s}: {v:.3f}")
    print("   gap slope SE (linear, reference):", round(se_gap, 5))

# ------------------------------------------------------------------ S5 re-verify
def s5():
    def n_normal(sd, sesoi, power, alpha):
        return 2 * (sd / sesoi) ** 2 * (stats.norm.ppf(1 - alpha) + stats.norm.ppf(power)) ** 2
    def n_exact(sd, sesoi, power, alpha):
        lo, hi = 2, 4
        while paired_power(sesoi, sd, hi, alpha) < power:
            hi *= 2
        while lo < hi:
            mid = (lo + hi) // 2
            if paired_power(sesoi, sd, mid, alpha) >= power:
                hi = mid
            else:
                lo = mid + 1
        return lo
    rows = {}
    for sd, sesoi in [(0.03, 0.10), (0.05, 0.10), (0.08, 0.10), (0.022, 0.02)]:
        rows[(sd, sesoi)] = dict(normal_approx=math.ceil(n_normal(sd, sesoi, 0.90, 0.05)),
                                 exact_nct=n_exact(sd, sesoi, 0.90, 0.05))
    OUT["s5"] = rows
    print("\n[S5 re-verify] normal-approx vs exact-nct n per arm:")
    for k, v in rows.items():
        print(f"   sd={k[0]} SESOI={k[1]}: normal={v['normal_approx']}, exact={v['exact_nct']}")

def _strkeys(o):
    if isinstance(o, dict):
        return {str(k): _strkeys(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)):
        return [_strkeys(v) for v in o]
    return o

if __name__ == "__main__":
    s1(); s2(); s3(); s4(); s5()
    json.dump(_strkeys(OUT), open("simulations_summary.json", "w"), indent=1, default=str)
    print("\nWROTE simulations_summary.json")
