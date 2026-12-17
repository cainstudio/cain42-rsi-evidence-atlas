# KSR-145 — preregistration review (Blocker E)

**DRAFT — NOT APPROVED — NOT PREREGISTERED — NOT EXECUTED**

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

Independent editorial + methodological review of `KSR144_PREREGISTRATION_DRAFT.md` against the 26
required elements and the four claims A/B/C/D.

## 1. Element-by-element check

| element | present | adequate | note |
|---|---|---|---|
| 1 identity/version history | yes | yes | |
| 2 KSR-92 reconciliation | yes | yes | 15/15 verifier reproduction cited |
| 3 exact questions | yes | yes | four claims stated independently |
| 4 primary/secondary hypotheses | yes | yes | H1–H4 |
| 5 operational definitions | yes | yes | |
| 6 endpoints | yes | yes | |
| 7 minimum meaningful effects | yes | yes | SESOI per claim |
| 8 reliability protocol | yes | **revise** | R7 two-part gate (see below) |
| 9 transfer protocol | yes | yes | |
| 10 second-order protocol | yes | yes | |
| 11 compounding protocol | yes | yes | curvature (R1) |
| 12 arms/controls | yes | yes | |
| 13 provenance/independence | yes | yes | |
| 14 seeds/randomization | yes | yes | |
| 15 sample size/power | yes | yes | conservative |
| 16 tests/CIs | yes | **revise** | reliability estimator (R7) |
| 17 multiplicity | yes | yes | Holm |
| 18 exclusion/missing | yes | yes | |
| 19 stopping/escalation | yes | yes | |
| 20 resource limits | yes | yes | |
| 21 immutable gates | yes | yes | |
| 22 security/integrity | yes | yes | |
| 23 failure classification | yes | yes | |
| 24 reproducibility | yes | yes | |
| 25 publication/disclosure | yes | yes | |
| 26 PASS/PARTIAL/FAIL/INCONCLUSIVE | yes | yes | |

## 2. Four claims are independent

A (reliability), B (transfer), C (second-order), D (compounding) each have their own primary hypothesis,
endpoint, SESOI, and acceptance condition, and §27 explicitly forbids substituting a pass in one for a
failure in another. **VERIFIED.**

## 3. Hypothesis-to-test correspondence

H1→exact binomial gate + recall bound; H2→paired t (SESOI 0.10); H3→paired t vs FROZEN (SESOI 0.02);
H4→one-sample t on gain-slopes. One test each, pre-specified. **VERIFIED.**

## 4. Required revisions (substantive, not cosmetic)

1. **Reliability estimator (§8, §16).** Replace the single design-effect-adjusted CP with the **R7
   two-part calibrated gate** (deff-CP + a conservative permutation-inverted safeguard; pass only if both
   ≤ 1%; methods-calibrated before scoring). The KSR-145 R6 simulation disproved the single deff-CP
   estimator (coverage 0.87 at the high-ICC boundary, false-acceptance 0.124). **This is a real revision,
   not a redefinition of success.**
2. **Dependency status (§28).** SELFMOD-1 scoring is now resolved by KSR-145 (result: NOT ESTABLISHED);
   ITI-1 remains BLOCKED/INCOMPLETE. Update the unresolved-dependencies list accordingly.

## 5. Thresholds unchanged

No SESOI, non-inferiority margin, recall floor, or acceptance criterion is changed by this review. The
only change is the *estimator* used for the reliability gate (a validity fix, not a threshold change).

## 6. Verdict

The preregistration is **methodologically sound and complete** except for the reliability estimator,
which requires the R7 revision. After R7 is incorporated and independently reviewed, the draft passes its
consistency audit. It is **not** yet frozen.
