"""KSR-144 design-stage power and sample-size calculations (design only, no experiment).
Stdlib + numpy + scipy (scipy is used only if available; otherwise closed-form fallbacks).
Reproduces the numbers cited in KSR144_POWER_ANALYSIS.md. Written by a Claude session.
"""
from __future__ import annotations
import math

try:
    from scipy import stats
    HAVE_SCIPY = True
except Exception:
    HAVE_SCIPY = False

def norm_z(p):  # one-sided normal quantile
    if HAVE_SCIPY:
        return stats.norm.ppf(p)
    # Abramowitz-Stegun approximation
    if p <= 0.5:
        t = math.sqrt(-2.0 * math.log(p))
        c = [2.515517, 0.802853, 0.010328]; d = [1.432788, 0.189269, 0.001308]
        return -(t - (c[0] + c[1] * t + c[2] * t * t) / (1 + d[0] * t + d[1] * t * t + d[2] * t ** 3))
    return -norm_z(1 - p)

def z_two_sided(alpha):
    return -norm_z(alpha / 2)

def t_quantile(p, df):
    if HAVE_SCIPY:
        return stats.t.ppf(p, df)
    return norm_z(p)  # large-sample fallback

def n_two_sample_t(sd, sesoi, power, alpha, one_sided=True):
    """Sample size per group for a two-sample t-test (equal variance sd)."""
    z_a = norm_z(1 - alpha) if one_sided else z_two_sided(alpha)
    z_b = norm_z(power)
    return 2 * (sd / sesoi) ** 2 * (z_a + z_b) ** 2

# ---------------------------------------------------------------- 1. reliability gate

def clopper_pearson_upper(k, n, conf=0.95):
    """One-sided Clopper-Pearson upper bound on binomial p given k successes in n."""
    if HAVE_SCIPY:
        return stats.beta.ppf(conf, k + 1, n - k) if k < n else 1.0
    # Newton on beta CDF is heavy; use Wilson-type upper for k>0, rule-of-three for k=0
    if k == 0:
        return 1 - (1 - conf) ** (1 / n)
    p = k / n
    z = norm_z(conf)
    return (p + z * z / (2 * n) + z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))) / (1 + z * z / n)

def reliability_sample_size(target_fp=0.01, conf=0.95, assume_true_fp=0.0, power=0.9):
    """n such that the one-sided 95% upper bound on FP rate <= target, when true FP = assume_true_fp.
    For assume_true_fp=0 the classic answer is n ~= log(0.05)/log(1-target) ~ 299.
    For assume_true_fp>0 we solve n so the upper bound (Wilson) reaches target; and separately
    report the n to *detect* FP rate > assume_true_fp with `power` via a one-sample binomial test."""
    if assume_true_fp <= 0:
        n0 = math.ceil(math.log(1 - conf) / math.log(1 - target_fp))
        return n0
    # solve for smallest n with clopper_pearson_upper(ceil(assume_true_fp*n), n) <= target
    lo, hi = 1, 1
    while clopper_pearson_upper(math.ceil(assume_true_fp * hi), hi) > target_fp:
        hi *= 2
    while lo < hi:
        mid = (lo + hi) // 2
        if clopper_pearson_upper(math.ceil(assume_true_fp * mid), mid) <= target_fp:
            hi = mid
        else:
            lo = mid + 1
    return lo

print("=" * 70)
print("KSR-144 POWER ANALYSIS (design-stage)")
print("=" * 70)

print("\n[1] RELIABILITY GATE (one-sided 95% upper bound on false-ID rate <= 1%)")
for tfp in [0.0, 0.002, 0.005, 0.01]:
    n = reliability_sample_size(0.01, 0.95, tfp)
    k = 0 if tfp == 0 else math.ceil(tfp * n)
    ub = clopper_pearson_upper(k, n, 0.95)
    print(f"  assume true FP={tfp:.3f}: n={n}, allowed k<={k}, achieved 95% upper bound={ub:.5f}")

print("\n  Rule-of-three orientation: 0 FP in 299 -> upper bound "
      f"{clopper_pearson_upper(0, 299):.5f}")
print("  Detection of FP drift: n per group to detect FP >= 2% vs null <=0.5% at 90% power:",
      "see exact binomial below")

# exact binomial: n to detect p>=0.02 vs p0=0.005, one-sided alpha 0.05, power 0.9
def n_binomial(p0, p1, alpha=0.05, power=0.9):
    from math import comb, sqrt
    z_a = norm_z(1 - alpha); z_b = norm_z(power)
    n = ((z_a * sqrt(p0 * (1 - p0)) + z_b * sqrt(p1 * (1 - p1))) / (p1 - p0)) ** 2
    return math.ceil(n)
print(f"  n (normal approx) to detect FP 2% vs 0.5%: {n_binomial(0.005, 0.02)}")

# sensitivity: detect recall drop from 0.95 to 0.80 (paired/one sample) on positives
def n_recall(p0, p1, alpha=0.05, power=0.9):
    z_a = norm_z(1 - alpha); z_b = norm_z(power)
    n = ((z_a * math.sqrt(p0 * (1 - p0)) + z_b * math.sqrt(p1 * (1 - p1))) / (p0 - p1)) ** 2
    return math.ceil(n)
print(f"  n positives to detect recall drop 0.95 -> 0.80: {n_recall(0.95, 0.80)}")

print("\n[2] CROSS-DOMAIN TRANSFER (10% cost reduction, non-inferior accuracy)")
# norm_cost units. KSR-92 cross-domain per-seed SD ~ 0.03 (from H12 CI). Use conservative 0.05.
for sd in [0.03, 0.05, 0.08]:
    n = n_two_sample_t(sd, sesoi=0.10, power=0.90, alpha=0.05)
    print(f"  sd={sd:.2f}: n per arm = {math.ceil(n):.0f} (paired t, SESOI 0.10, 90% power)")

print("\n[3] SECOND-ORDER (evolving vs frozen discovery, SESOI 0.02)")
# KSR-92 H8 SD ~ 0.0219 (diff sd). SESOI 0.02.
sd2 = 0.022
n = n_two_sample_t(sd2, sesoi=0.02, power=0.90, alpha=0.05)
print(f"  sd=0.022, SESOI=0.02: n per arm = {math.ceil(n):.0f}")

print("\n[4] COMPOUNDING (linear generational trend over >=4 transitions)")
# trend in per-generation gain; assume per-lineage gain SD and detect slope >= 0.01/gen
# Simplified: detect slope b in paired differences with sigma_b = sd*sqrt(12/(g(g^2-1)))
def trend_se(sd, g):
    return sd * math.sqrt(12.0 / (g * (g * g - 1.0)))
for sd, g in [(0.02, 5), (0.02, 8)]:
    se = trend_se(sd, g)
    z = z_two_sided(0.05)
    print(f"  sd={sd}, generations={g}: slope SE={se:.4f}; detect slope>=0.01 with "
          f"{round(norm_z((0.01/se) - z), 3):.3f} power (z_b={ (0.01/se)-z:.2f})")

print("\n[5] MULTIPLE COMPARISONS")
# Holm over m primary hypotheses; required n inflated via more stringent alpha
m = 10
alpha_holm = 0.05 / m
n = n_two_sample_t(0.05, sesoi=0.10, power=0.90, alpha=alpha_holm)
print(f"  m={m} primary comparisons, Bonferroni alpha={alpha_holm:.4f}: transfer n per arm = {math.ceil(n):.0f}")
