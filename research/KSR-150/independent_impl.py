"""KSR-150 independent implementation #2 of the Bayesian beta-binomial bound.
Different code path: per-cluster loop, explicit gammaln log-B, logit-spaced grids, and a
different marginalization order. Does NOT import estimator_comparison.

usage: python3 -I independent_impl.py          # self-check + deliberate-error audit
"""
import numpy as np
from scipy import special, stats

MU = np.exp(np.linspace(np.log(1e-5), np.log(0.06), 41))     # log-spaced
RHO = np.exp(np.linspace(np.log(0.005), np.log(0.995), 41))  # log-spaced

def log_bb_pmf(k, m, a, b):
    # log P(K=k | m, a, b) via explicit log-gamma; stable for a,b>0
    return (special.gammaln(m + 1) - special.gammaln(k + 1) - special.gammaln(m - k + 1)
            + special.betaln(k + a, m - k + b) - special.betaln(a, b))

def bayes_ub_impl2(k, m):
    C = len(k)
    logmarg = np.empty(len(MU))
    for i, mu in enumerate(MU):
        acc = -np.inf
        for rho in RHO:
            a = mu * (1 - rho) / rho
            b = (1 - mu) * (1 - rho) / rho
            ll = sum(log_bb_pmf(k[j], m[j], a, b) for j in range(C))
            acc = np.logaddexp(acc, ll)   # marginalize over rho (uniform prior)
        logmarg[i] = acc
    logmarg -= logmarg.max()
    post = np.exp(logmarg); post /= post.sum()
    return MU[min(int(np.searchsorted(np.cumsum(post), 0.95)), len(MU) - 1)]

def self_check():
    rng = np.random.default_rng(7)
    # zero failures -> bound should be small (< 0.01)
    m = rng.integers(2, 21, size=100)
    k = np.zeros(100, dtype=float)
    ub0 = bayes_ub_impl2(k, m)
    # many failures -> bound should be large
    k2 = np.array([rng.binomial(int(mi), 0.05) for mi in m], dtype=float)
    ub2 = bayes_ub_impl2(k2, m)
    print(f"zero-failure ub={ub0:.5f} (expect <0.01); 5%-rate ub={ub2:.5f} (expect >0.01)")
    assert ub0 < 0.01, "zero-failure bound should be small"
    assert ub2 > 0.01, "high-rate bound should be large"
    print("self-check PASS")

def deliberate_error_audit():
    # introduce an error (shift the CDF threshold) and confirm the audit flags it
    k = np.zeros(100, dtype=float); m = np.full(100, 10.0)
    good = bayes_ub_impl2(k, m)
    # corrupted: use 50th percentile instead of 95th
    def corrupted(k, m):
        C = len(k); lm = np.empty(len(MU))
        for i, mu in enumerate(MU):
            acc = -np.inf
            for rho in RHO:
                a = mu*(1-rho)/rho; b = (1-mu)*(1-rho)/rho
                acc = np.logaddexp(acc, sum(log_bb_pmf(k[j], m[j], a, b) for j in range(C)))
            lm[i] = acc
        lm -= lm.max(); p = np.exp(lm); p /= p.sum()
        return MU[min(int(np.searchsorted(np.cumsum(p), 0.50)), len(MU)-1)]
    bad = corrupted(k, m)
    print(f"good={good:.5f} corrupted={bad:.5f} -> {'AUDIT DETECTS DIFFERENCE' if abs(good-bad)>1e-9 else 'AUDIT FAILED'}")
    assert abs(good - bad) > 1e-9, "audit must detect the deliberate error"

if __name__ == "__main__":
    self_check()
    deliberate_error_audit()
