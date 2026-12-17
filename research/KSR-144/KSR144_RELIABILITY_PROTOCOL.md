# KSR-144 — reliability protocol (DESIGN STAGE)

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

Design-stage. This protocol defines *how* KSR-144 will distinguish genuine reusable structure from
accidental equivalence, transformation artifacts, and under-discriminative signatures. It is a proposal,
not a run.

## 1. Two identification targets, reported separately

### Target A — exact operator identity

- **Object**: a task's recovered operator is a table `h : Z5×Z5 → Z5` (or, for other carriers, the
  corresponding carrier's table).
- **Equivalence relation**: two operators are identified iff they lie in the same orbit of the
  *explicitly permitted* symmetry group G. G is fixed in advance: input generators {scale_a, shift_a,
  scale_b, shift_b, swap} plus output {scale, shift} (KSR-92's G2), and a second larger group
  G3 = G2 + shear (AGL(2,5) on inputs) for the "how permissive is too permissive" diagnostic. No other
  transformations are permitted; anything not in G is a distinct operator.
- **A "shared operator" claim is evidence only relative to chance**: the same-orbit rate among recovered
  operators must exceed the orbit-collision rate of *independent* generator draws under the same G.
  KSR-92 measured this at z = −0.926 (G2) — i.e. *no* shared identity. KSR-144 re-derives this from
  scratch and uses it as the target-A null.

### Target B — structural class membership

- **Object**: the monomial/degree class a task's function belongs to (e.g. "degree ≤ 2 over GF(5) on two
  latent affine arguments").
- **Equivalence relation**: two tasks are class-members iff both are representable in the *same declared
  class*. Class membership is a **necessary but not sufficient** condition for operator identity, and is
  reported with the label "class", never "identity".
- A class claim has its own false-positive mode: declaring an out-of-class task (cubic CUB5, lattice LAT,
  matrix MAT) in-class, or declaring a lower degree than the truth.

## 2. Causes of KSR-92's 1.43% false identification (to be fixed)

From the published artifacts, KSR-92's false identifications arise when a candidate polynomial passes
all `v` validation observations while disagreeing elsewhere. The validation length `v` is set from a
*model* of the wrong-hypothesis pass probability `P(pass) = min(0.95, c/p)`; the model is **not
calibrated to the actual empirical pass rate**, so `v` can be one check too short on a tail of tasks.
KSR-144's reliability work therefore has three concrete levers, each with its own test:

1. **Empirical calibration** of `P(pass)` per family/carrier from audited wrong-hypothesis runs, with
   confidence bounds, instead of the fixed `c/p` form.
2. **Structured residual check**: after the `v` confirming points, an additional *targeted* set of
   points chosen to break the highest-probability wrong candidates (active experiment design), rather
   than uniform fresh points.
3. **Rejection with evidence**: record *why* a candidate was accepted or rejected, so post-hoc audit can
   separate "genuine match" from "transformation artifact".

These three are themselves candidates for the *self-modification* studied in the second-order protocol
(they are procedure components, not final gates).

## 3. Example taxonomy (preregistered population)

For each target, the negative/positive populations are fixed by generator family and transformation:

| population | target A (identity) | target B (class) |
|---|---|---|
| **Positive** | same hidden operator, two coordinate systems (planted orbit) | two tasks of the same degree ≤ d, different operators |
| **Negative (independent)** | two *independent* generator draws | out-of-class task (cubic / lattice / matrix) |
| **Ambiguous** | operators differing only by a transformation *not* in G (must be declared NOT-identical) | boundary-degree tasks (d vs d+1) |
| **Adversarial** | structurally-similar draws engineered to collide under a too-large G | near-miss classes (differ in one monomial) |
| **Null controls** | randomized operators, cell-shuffled, degenerate (constant/linear), random rank-1 | same, plus structurally-similar-but-wrong classes |

Independently generated examples are a **separate, never-seen-during-development** stratum; the detector
is frozen before it sees them.

## 4. Metrics (each target, each population)

- **False-positive rate** (primary; one-sided 95% upper bound over the negative population ≤ 1%).
- **False-negative rate** and **recall/sensitivity** (recall ≥ 90% on planted positives).
- **Precision** and **FPR/FNR together** (a reject-everything detector fails the sensitivity bar).
- **Calibration**: reported-vs-actual probability that a "match" is genuine (reliability diagrams).
- **Confidence intervals**: cluster-robust (lineage-clustered) binomial intervals, not i.i.d.

## 5. Sample size (from `KSR144_POWER_ANALYSIS.md`)

- i.i.d. floor for the 1% gate: **299 negatives at 0 false positives** (95% upper bound 0.997%).
- Planned: **≥ 628 negatives at the expected FP class**, with cluster-robust inflation (design effect
  ≥ 1.5) → target **≈ 1 000 stratified negatives** across families and synthetic controls.
- Sensitivity: **≥ 34 planted positives** to certify recall ≥ 90% at 90% power (≥ 100 planned).

## 6. Gate and non-degenerate clause

The reliability gate is **passed** only when (a) the one-sided 95% upper bound on FP rate ≤ 1% on the
preregistered negative population, AND (b) recall ≥ 90% on planted positives, AND (c) the FP rate is no
higher than the matched null controls' (randomized/shuffled/degenerate). A detector that rejects
everything fails (b); a detector that accepts everything fails (a). The gate must pass before any
positive shared-structure claim is accepted.
