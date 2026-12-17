# KSR-150 — statistical literature review (clustered binary inference)

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

Primary references and their relevance to the clustered-binary reliability gate. (Authors/venues cited
from the standard methodological literature; these are the canonical sources for each technique.)

## 1. Cluster-robust inference and small-sample corrections

- Cameron, A.C., Gelbach, J.B., Miller, D.L. (2008) "Bootstrap-based improvements for inference with
  clustered errors." *Review of Economics and Statistics*. Relevance: cluster-robust variance and the
  wild cluster bootstrap; documents why the naive cluster bootstrap under-covers with few clusters.
- Cameron & Miller (2015) "A practitioner's guide to cluster-robust inference." *J. Human Resources*.
  Relevance: CR2, Satterthwaite/CR3 degrees-of-freedom corrections; the small-number-of-clusters problem.
- Bell & McCaffrey (2002) "Bias reduction in standard errors for linear regression with multi-stage
  samples." Relevance: CR2 bias-reduced cluster variance.

## 2. Wild cluster bootstrap

- Cameron, Gelbach & Miller (2008) and Roodman et al. (2019) "Fast and wild." Relevance: the wild cluster
  bootstrap is the recommended small-sample correction, but for a *rate* (not a regression coefficient) it
  degenerates when cluster rates are near zero — confirmed empirically here (unstable bounds).

## 3. Hierarchical / beta-binomial models

- Skellam (1948) beta-binomial; Williams (1975) "The analysis of binary responses from toxicological
  experiments involving reproduction and teratogenicity" (Biometrics). Relevance: the beta-binomial is the
  canonical model for overdispersed binary data; its profile/Bayesian CIs are the principled approach.
- Crowder (1978) "Beta-binomial ANOVA for proportions." Relevance: MLE of (μ, ρ) and the profile-likelihood
  interval.

## 4. ICC estimation bias

- Ridout, Demétrio & Firth (1999) "Estimating intraclass correlation for binary data" (Biometrics).
  Relevance: documents the negative bias and instability of ANOVA-type ICC estimators for binary data at
  extreme prevalence — the root cause of R6/R7.

## 5. Coverage calibration and simulation-based calibration

- Modrák et al. (2023) "Simulation-based calibration checking for Bayesian computation" and Talts et al.
  (2018) "Validating Bayesian inference algorithms with simulation-based calibration." Relevance: the
  KSR-150 acceptance criterion (Monte Carlo coverage with its own uncertainty) is the SBC discipline
  applied to a frequentist bound.

## 6. Effective sample size / design effects

- Kish (1965) design effect. Relevance: `deff = 1 + (m̄−1)·ICC` is Kish's design effect; its use in R6 was
  correct in form but the ICC was mis-estimated.

## 7. Confidence interval inversion / exact tests

- Mehta & Patel exact methods; Gart & Nam (1988) for ratio/risk intervals. Relevance: inverting an exact
  beta-binomial test (a full-likelihood route) is the theoretically clean alternative to the plug-in
  design effect, and is what the Bayesian/profile candidates approximate.

## Synthesis

The literature and the KSR-150 simulations agree: for clustered *binary* rates with rare events and high
ICC, the plug-in design-effect family (R6/R7) is structurally fragile because of ICC-estimation bias, and
resampling methods degenerate at rare rates. The **full beta-binomial likelihood (profile or Bayesian with
a proper prior)** is the defensible estimator; it must be paired with cluster-count escalation and, where
the gate is the target, a reformulated margin-based test.
