"""KSR-151: resolve the KSR-150 Bayesian conflict (fast 2D vectorized version).
Well-specified estimator: beta-binomial, marginalize (integrate) over rho with Uniform(0,1) prior,
fine log-spaced mu grid, two mu priors (Uniform, Jeffreys). SYNTHETIC ONLY. Frozen seed.
"""
import json
import numpy as np
from scipy import stats, special

SEED = 20261217
CONF = 0.95
TARGET = 0.01
rng = np.random.default_rng(SEED)
MU = np.exp(np.linspace(np.log(1e-5), np.log(0.5), 30))
RHO = np.exp(np.linspace(np.log(0.005), np.log(0.995), 30))
_MU2, _RHO2 = np.meshgrid(MU, RHO, indexing='ij')
_MU2 = _MU2.ravel(); _RHO2 = _RHO2.ravel()
_A = _MU2*(1-_RHO2)/_RHO2
_B = (1-_MU2)*(1-_RHO2)/_RHO2
_LOGJEF = -0.5*np.log(MU*(1-MU))

def beta_from(mu, rho):
    return mu*(1-rho)/rho, (1-mu)*(1-rho)/rho

def bayes_ub(k, m, mu_prior):
    m = m.astype(np.float64); k = k.astype(np.float64)
    logC = (special.gammaln(m+1) - special.gammaln(k+1) - special.gammaln(m-k+1)).sum()
    ll = logC + (special.betaln(k[:,None]+_A[None,:], m[:,None]-k[:,None]+_B[None,:])
                 - special.betaln(_A[None,:], _B[None,:])).sum(axis=0)
    ll = ll.reshape(len(MU), len(RHO))
    logmarg = special.logsumexp(ll, axis=1)
    logprior = 0.0 if mu_prior == "uniform" else _LOGJEF
    post = logmarg + logprior
    post -= post.max(); p = np.exp(post); p /= p.sum()
    return MU[min(int(np.searchsorted(np.cumsum(p), CONF)), len(MU)-1)]

def mc_ci(cov, n):
    se = np.sqrt(cov*(1-cov)/n)
    return max(0.0, cov-1.96*se), min(1.0, cov+1.96*se)

def run(scenarios, trials=200):
    out = {}
    for key, (mu, rho, C) in scenarios.items():
        m = rng.integers(2, 21, size=(trials, C))
        a, b = beta_from(mu, rho)
        p = stats.beta.rvs(a, b, size=(trials, C), random_state=rng)
        k = stats.binom.rvs(m, p, random_state=rng)
        out[key] = {}
        for pr in ["uniform", "jeffreys"]:
            cov = pw = 0
            for t in range(trials):
                ub = bayes_ub(k[t], m[t], pr)
                cov += (ub >= mu); pw += (ub <= TARGET)
            cov /= trials; pw /= trials
            out[key][pr] = dict(coverage=round(cov, 4), cov_lo=round(mc_ci(cov, trials)[0], 4),
                                cov_hi=round(mc_ci(cov, trials)[1], 4), power=round(pw, 4))
    return out

if __name__ == "__main__":
    sc = {"mu01_rho01_C100": (0.01, 0.1, 100), "mu01_rho03_C100": (0.01, 0.3, 100),
          "mu01_rho05_C100": (0.01, 0.5, 100), "mu02_rho05_C100": (0.02, 0.5, 100),
          "mu005_rho05_C100": (0.005, 0.5, 100)}
    res = run(sc)
    json.dump(res, open("ksr151_bayes_resolution.json", "w"), indent=1)
    for k, v in res.items():
        print(k)
        for pr in ["uniform", "jeffreys"]:
            r = v[pr]
            flag = "VALID" if r["cov_lo"] >= 0.95 else "      "
            print(f"   {pr:9s} cov={r['coverage']} [{r['cov_lo']},{r['cov_hi']}] power={r['power']} {flag}")
