"""KSR-150 estimator comparison. SYNTHETIC ONLY. stdlib + numpy + scipy.
One-sided 95% upper bound on a clustered binary rate mu.
Estimators:
  iid_cp        i.i.d. Clopper-Pearson                    [baseline]
  deff_point    deff-CP, ANOVA point ICC                  [R6, disproven]
  deff_plus02   deff-CP, ICC +0.2 margin                  [R7, disproven]
  deff_floor    deff-CP, ICC floor 0.5                    [valid, ~0 power]
  deff_icc_ub   deff-CP, ICC = cluster-bootstrap 95th pct [Candidate A: conservative ICC]
  bayes_bb      beta-binomial Bayesian, Uniform(0,1) rho  [Candidate B: hierarchical]
  cluster_boot  studentized cluster bootstrap             [Candidate C: resampling]
Profile likelihood (Candidate D) and adaptive escalation (Candidate E) are documented in
KSR150_METHODS.md; profile likelihood was omitted from the Monte Carlo benchmark for cost.
"""
import json
import numpy as np
from scipy import stats, special

SEED = 20261217
CONF = 0.95
TARGET = 0.01
rng = np.random.default_rng(SEED)
MU_GRID = np.linspace(1e-6, 0.06, 31)
RHO_GRID = np.exp(np.linspace(np.log(0.005), np.log(0.995), 31))
_MU2, _RHO2 = np.meshgrid(MU_GRID, RHO_GRID, indexing='ij')
_MU2 = _MU2.ravel(); _RHO2 = _RHO2.ravel()
_A = _MU2*(1-_RHO2)/_RHO2
_B = (1-_MU2)*(1-_RHO2)/_RHO2

def beta_from(mu, rho):
    return mu*(1-rho)/rho, (1-mu)*(1-rho)/rho

def cp_upper(k, n):
    return 1.0 if k >= n else stats.beta.ppf(CONF, k+1, n-k)

def anova_icc(k, m):
    C = len(k); N = m.sum(); p = k/m; pb = k.sum()/N
    m0 = (N - (m*m).sum()/N) / (C-1)
    msb = (m*(p-pb)**2).sum()/(C-1); msw = (m*p*(1-p)).sum()/(N-C)
    den = (msb + (m0-1)*msw)
    return max(0.0, min((msb-msw)/den, 0.99)) if den > 0 else 0.0

def deff_cp(k, m, rho):
    N = int(m.sum()); deff = 1 + (m.mean()-1)*rho
    return cp_upper(k.sum()/deff, max(1.0, N/deff))

def icc_boot_upper(k, m, B=200):
    C = len(k)
    idx = rng.integers(0, C, size=(B, C))
    rho_boot = np.array([anova_icc(k[i], m[i]) for i in idx])
    return np.percentile(rho_boot, 95)

def bayes_bb_upper(k, m):
    m = m.astype(np.float64); k = k.astype(np.float64)
    logC = (special.gammaln(m+1) - special.gammaln(k+1) - special.gammaln(m-k+1)).sum()
    # full 2D grid, vectorized over all (mu, rho) pairs and clusters
    ll = logC + (special.betaln(k[:,None]+_A[None,:], m[:,None]-k[:,None]+_B[None,:])
                 - special.betaln(_A[None,:], _B[None,:])).sum(axis=0)
    ll = ll.reshape(len(MU_GRID), len(RHO_GRID))
    logpost = special.logsumexp(ll, axis=1)   # marginalize over rho (uniform prior)
    logpost -= logpost.max()
    post = np.exp(logpost); post /= post.sum()
    cdf = np.cumsum(post)
    return MU_GRID[min(int(np.searchsorted(cdf, CONF)), len(MU_GRID)-1)]

def cluster_boot_upper(k, m, B=500):
    C = len(k); N = m.sum(); mu_hat = k.sum()/N
    # cluster-robust se of mu_hat
    se = np.sqrt(((m*(k/m - mu_hat))**2).sum()) / N
    idx = rng.integers(0, C, size=(B, C))
    mu_b = (k[idx].sum(axis=1)) / (m[idx].sum(axis=1))
    se_b = np.sqrt((m[idx]*(k[idx]/m[idx] - mu_b[:,None])**2).sum(axis=1)) / (m[idx].sum(axis=1))
    t_b = (mu_b - mu_hat) / np.maximum(se_b, 1e-9)
    q05 = np.percentile(t_b, 5)
    return max(0.0, mu_hat - q05 * se)

ESTIMATORS = {
    "iid_cp": lambda k, m: cp_upper(k.sum(), int(m.sum())),
    "deff_point": lambda k, m: deff_cp(k, m, anova_icc(k, m)),
    "deff_plus02": lambda k, m: deff_cp(k, m, min(0.9, anova_icc(k, m)+0.2)),
    "deff_floor": lambda k, m: deff_cp(k, m, max(anova_icc(k, m), 0.5)),
    "deff_icc_ub": lambda k, m: deff_cp(k, m, min(0.99, icc_boot_upper(k, m))),
    "bayes_bb": bayes_bb_upper,
    "cluster_boot": cluster_boot_upper,
}

def gen_data(mu, rho, C, trials, sz="unequal"):
    if sz == "small": m = rng.integers(1, 6, size=(trials, C))
    else: m = rng.integers(2, 21, size=(trials, C))
    a, b = beta_from(mu, rho)
    p = stats.beta.rvs(a, b, size=(trials, C), random_state=rng)
    k = stats.binom.rvs(m, p, random_state=rng)
    return m, k

def mc_ci(cov, n):
    se = np.sqrt(cov*(1-cov)/n)
    return round(max(0.0, cov-1.96*se), 4), round(min(1.0, cov+1.96*se), 4)

def run_scenarios(scenarios, trials):
    out = {}
    for key, (mu, rho, C, sz) in scenarios.items():
        m, k = gen_data(mu, rho, C, trials, sz)
        out[key] = {}
        for name, fn in ESTIMATORS.items():
            cov = fa = 0; ws = []
            for t in range(trials):
                ub = fn(k[t], m[t]); ws.append(ub)
                cov += (ub >= mu); fa += (ub <= TARGET)
            cov /= trials; fa /= trials
            out[key][name] = dict(coverage=round(cov, 4),
                                  cov_lo=mc_ci(cov, trials)[0], cov_hi=mc_ci(cov, trials)[1],
                                  false_accept=round(fa, 4), mean_ub=round(float(np.mean(ws)), 5))
    return out

if __name__ == "__main__":
    dev = {
        "dev_mu01_rho01_C100": (0.01, 0.1, 100, "unequal"),
        "dev_mu01_rho03_C100": (0.01, 0.3, 100, "unequal"),
    }
    held = {
        "held_mu005_rho05_C100": (0.005, 0.5, 100, "unequal"),
        "held_mu01_rho05_C100": (0.01, 0.5, 100, "unequal"),
        "held_mu01_rho03_C50_small": (0.01, 0.3, 50, "small"),
        "held_mu02_rho05_C100": (0.02, 0.5, 100, "unequal"),
    }
    res = {"dev": run_scenarios(dev, 300), "held": run_scenarios(held, 300)}
    json.dump(res, open("estimator_comparison.json", "w"), indent=1)
    for grp in ("dev", "held"):
        print(f"=== {grp.upper()} (valid = cov_lo >= 0.95) ===")
        for k, v in res[grp].items():
            print(" ", k)
            for name in ESTIMATORS:
                r = v[name]
                flag = "VALID" if r["cov_lo"] >= 0.95 else "      "
                print(f"     {name:13s} cov={r['coverage']} [{r['cov_lo']},{r['cov_hi']}] fa={r['false_accept']} ub={r['mean_ub']} {flag}")
