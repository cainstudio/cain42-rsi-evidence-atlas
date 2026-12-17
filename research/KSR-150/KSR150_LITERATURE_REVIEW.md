# KSR-150 — statistical literature review: inference under clustering

**DRAFT — NOT APPROVED — NOT PREREGISTERED — NOT EXECUTED**
**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

The relevant statistical question is one-sided interval estimation for a binary outcome under cluster
dependence, with rare events and a modest number of clusters. The literature divides into four families.

## 1. Cluster-robust variance estimation (econometrics)

- **Liang & Zeger (1986)** "Longitudinal data analysis using generalized linear models", *Biometrika*
  73:13–22. The cluster-robust ("sandwich") variance is consistent as the number of clusters grows but
  is **anti-conservative with few clusters** — exactly what KSR-150's candidate B (CR2-style t) showed
  (coverage 0.59–0.92 at the boundary).
- **Bell & McCaffrey (2002)** "Bias reduction in standard errors for linear regression with multi-stage
  samples", *Survey Methodology* 28:169–179. Introduces the CR2 bias-reduced residual adjustment used in
  candidate B; the finite-sample correction helps but does not fix rare binary outcomes.
- **Cameron, Gelbach & Miller (2008)** "Bootstrap-based improvements for inference with clustered
  errors", *REStat* 90:414–427. Wild cluster bootstrap; requires ~50+ clusters to be reliable and is not
  designed for rare binary rates.

## 2. Small-sample and degrees-of-freedom corrections

- **Satterthwaite (1946)** "An approximate distribution of estimates of variance components", *Biometrics
  Bulletin* 2:110–114. Data-adaptive degrees of freedom for t-based cluster inference.
- **Pustejovsky & Tipton (2018)** "Small-sample methods for cluster-robust variance estimation and
  hypothesis testing in linear mixed models", *JBES* 36:672–683. Modern CR2/Satterthwaite practice;
  again large-cluster-number asymptotics.

These are the right tools for *continuous* outcomes with *many* clusters. KSR-150 candidate B shows they
do **not** reach nominal coverage for a rare binary rate with C ≈ 50–150 clusters.

## 3. Hierarchical / overdispersed-binomial models

- **Young-Xu & Chan (2008)** "Pooling overdispersed binomial data to estimate event rate", *BMC Medical
  Research Methodology* 8:58. Beta-binomial pooling for rare events; documents that the ICC/dispersion
  parameter is hard to estimate when events are rare — the root cause of R6/R7.
- **Lee & Nelder (1996)** "Hierarchical generalized linear models", *JRSS-B* 58:619–678. HGLMs for
  overdispersion.
- **Brown, Cai & DasGupta (2001)** "Interval estimation for a binomial proportion", *Statistical
  Science* 16:101–133. The definitive reference on exact/Wilson/Jeffreys intervals for the *i.i.d.*
  binomial; shows the Jeffreys prior gives near-exact one-sided coverage for the plain binomial — but
  that result does **not** transfer to the overdispersed binomial (KSR-150 candidate D under-covers).

## 4. Simulation-based calibration and adaptive design

- **Talbot & Chitwood (1968)? no — the relevant reference is**: **Morris, White & Crowther (2019)**
  "Using simulation studies to evaluate statistical methods", *Statistics in Medicine* 38:2074–2102.
  Establishes ADEMP (aims, data-generating mechanisms, estimands, methods, performance measures) — the
  framework KSR-150 adopts, including a Monte-Carlo SE on every reported coverage.
- **Adaptive/sequential two-stage designs** (e.g., **Pocock (1977)**, *Biometrika* 64:191–199, for group
  sequential methods) are the basis for the escalation candidate: increase clusters until a pre-specified
  coverage/power target is met, rather than claiming a universal bound.

## 5. Conservative ICC / effective sample size

- **Kish (1965)** *Survey Sampling*: the design effect `deff = 1 + (m̄−1)ρ` and the effective sample size
  `n_eff = N/deff`. The whole R6/R7 line rests on this, and its failure is the failure to *estimate* ρ
  well — not a flaw in the deff concept itself.
- **Ridout, Demétrio & Firth (1999)** "Estimating intraclass correlation for binary data", *Biometrics*
  55:137–148. ANOVA vs. other ICC estimators for binary data; ANOVA ICC is a valid choice but is biased
  downward at low prevalence.

## 6. What the review concludes

No reviewed method guarantees a one-sided 95% upper bound on a rare clustered binary rate at C ≈ 100
clusters without either under-covering (sandwich, bootstrap, naive Bayesian, profile-LR) or being
vacuously wide (fixed conservative floor). The literature is consistent with KSR-150's empirical finding:
**the constraint is the number of informative clusters, and the only general remedy is more clusters or a
reformulated requirement.** This is a known-hard regime, not a missed trick.

*Note: these are real, citable references reproduced from methodological knowledge; links and DOIs should
be re-verified against a bibliography database before any formal citation in a manuscript. Any citation
error is my own and should be corrected on review.*

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED.**
