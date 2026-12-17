# KSR-144 — design document (DESIGN STAGE — no experiment authorized)

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

> **Design-stage only.** Nothing in this directory is an experimental finding. No experiment has been
> launched, no sealed held-out data has been accessed, no preregistration has been published, and no
> claim of second-order or compounding RSI is made. Every document here is a *proposed protocol*
> awaiting separate preregistration and execution authorization.

## 0. Identifier authorization and governance

- **Identifier:** `KSR-144`. Verified unused immediately before this directory was created: no
  directory, file, registry entry, preregistration, or text matching `KSR-144`/`ksr144` exists anywhere
  under `cain-work` except this design record and the Phase-0 reconciliation that *proposed* it.
- **Authorization scope (recorded verbatim):** "CAIN-42 is authorized to reserve KSR-144 as the proposed
  identifier and begin the study-design and statistical power-analysis phase. This authorization is
  limited to research design, repository inspection, simulations, and preparation of proposed protocols.
  It does NOT authorize launching experiments, accessing sealed held-out data, changing existing study
  results, or publishing claims of success."
- **Superseded scaffold:** `cain-work/ksr90-f05e44-20261217/` (PREREGISTRATION.md, step3/world.py,
  step2, existing) was inspected and is **untouched and excluded**. KSR-90/91/92 artifacts are never
  reused or modified; KSR-92 results, thresholds, seeds, and conclusions are preserved as-is.
- **Status label applied to all KSR-144 material until otherwise authorized:** DESIGN STAGE.

## 1. Purpose and the three questions

KSR-144 must close the actual gaps KSR-92 left open, not re-run KSR-92. KSR-92 established: **no shared
operator** (identity at/below chance), **class reuse** (held-out cost 0.153), invariance causal, and —
as failures — **reliability (1.43% false-ID vs 1% gate)**, **no second-order gain**, **no compounding**,
and **underpowered cross-domain transfer**.

KSR-144 answers three questions, reported independently as PASS / PARTIAL / FAIL / INCONCLUSIVE:

1. **Reliability.** Can the system distinguish genuine reusable structure from accidental equivalence,
   transformation artifacts, and under-discriminative signatures, meeting a ≤1% false-identification
   gate while retaining useful sensitivity?
2. **Transfer.** Can discovered structure transfer to genuinely unseen, independently generated domains
   with ≥10% observation/compute savings at non-inferior accuracy?
3. **Second-order + compounding.** Can the system improve the *discovery procedure itself* (not just
   task-solving), and do those improvements compound across ≥4 generational transitions beyond frozen
   and compute-matched baselines?

## 2. Grounding: what KSR-92 actually measured

The KSR-92 engine works on tasks `f: F_p^K → F_p`. A task is identified by a *discovery procedure* that
queries points and, when a candidate polynomial (monomial class `(dtot, dvar)` over the coordinates it
believes relevant) passes `v` fresh confirming observations, declares the full function. Cost =
observations used. A declaration is false if it disagrees with the truth anywhere.

The hidden operator in the train family is the degree-≤2 Z5 table
`h(a,b) = c0 + c1·a + c2·b + c3·ab + c4·a² + c5·b² (mod 5)` (the low-degree class, 15625 tables), fed
through two latent affine arguments of a K=3 input. Identity is tested under four explicit symmetry
groups (G0 identity, G1 output-affine, G2 separate-affine+swap+output, G3 AGL(2,5)+output), compared to
the orbit-collision rate of independent generator draws (chance).

The *discovery procedure* that KSR-92 learns is a small, explicit state machine (see §5): degree profile,
probe (latent-argument) decision, validation length `v`, and a calibration model `vc = (h+1)/(n+2)·p`
learned from audited "wrong hypothesis passes one check" events. Its learning rules are **fixed
functions**; KSR-92 never let the system modify them, which is precisely why second-order was a null.

## 3. Two independent identification targets (KSR-92's distinction made explicit)

KSR-144 never reports class membership as operator identity. Two separate detectors, two separate
reliability gates, two separate reports:

- **Target A — exact operator identity.** Two tasks share the same operator iff their recovered
  operators lie in the same orbit of the *explicitly permitted* transformation group G (a subgroup of
  the input+output symmetries; KSR-92's G2/G3). A "shared operator" claim is evidence only to the extent
  the observed same-orbit rate exceeds the chance rate of independent draws under G.
- **Target B — structural class membership.** Two tasks are in the same class iff both are representable
  in the same declared monomial/degree class (e.g. degree ≤ d over GF(p) with the latent-argument
  structure). This is a *class* claim, not an identity claim, and is labeled as such in every table.

## 4. Task families and domain independence

| Domain | carrier | arity | construction | role |
|---|---|---|---|---|
| **Z5Q** (train) | GF(5) | K=3 | degree-≤2 operator on two latent affine args | train + in-family held-out |
| **B2** | GF(2) | K=7 | arbitrary degree-≤2 Boolean functions | cross-domain (positive) |
| **LAT** | GF(5) | K=3 | KSR-82 chain/lattice generator (not low-degree) | cross-domain (out-of-class / negative) |
| **MAT** | GF(3) | K=4 | entry of a product of input-indexed 2×2 matrices over GF(3) | cross-domain (independent source) |

Independence argument: the four generators share **no** hidden implementation and no common function
class — different carriers (5/2/3), different arities, different algebraic objects (polynomial ring vs
Boolean ring vs chain/lattice vs matrix semigroup). They share only the query-and-declare harness, which
is part of the evaluation apparatus, not the task content. `CUB5` (cubic on affine args) is retained as a
degree-confusion adversarial family. Detailed provenance and hidden-dependency audit are in
`KSR144_TRANSFER_PROTOCOL.md`.

## 5. The discovery procedure genome (what may and may not change)

The discovery procedure is represented as a typed genome so that "self-modification" is a well-defined,
auditable, and controllable act. **Modifiable components** (the discovery system may propose edits to):

1. hypothesis-generation strategy (how `(dtot,dvar)` / monomial class is proposed),
2. structural representation (profile vs per-var bounds vs support set — the *choice* is modifiable),
3. candidate-ranking and search order (point ordering, coordinate ordering),
4. search/transformation operators (the degree-expansion schedule, latent-coordinate discovery),
5. experiment-selection strategy (which shadow/calibration runs to spend budget on),
6. observation-allocation strategy (how many queries to spend on fit vs validation vs probing),
7. discovery prioritization (which tasks to fit first),
8. internal stopping heuristics (when to abandon a class, when to fall back to full-table),
9. internal proposal/evaluation of the above (the meta-loop's own search policy).

**Immutable, outside the discovery system's control** (external gates): evaluation code, held-out task
generation and access, seed assignment and randomization, the preregistered analysis, total compute and
observation budgets, evidence integrity, independent scoring, security/authorization boundaries, and the
final acceptance gates. The system may change *internal* accept/reject rules; the *final external*
evaluation gate is fixed.

The exact edit grammar (a small, versioned DSL over the nine components, with bounded mutation
operators) is specified in `KSR144_SECOND_ORDER_PROTOCOL.md`.

## 6. Arms and controls (summary)

Every research question runs the same task draws under the following arm families. The full matrix
(arm × question × metric) is in `KSR144_CONTROL_MATRIX.md`.

- **FROZEN**: KSR-92's exact procedure, learned once at gen 0, never changed (the KSR-92 baseline).
- **NO_TRANSFER**: per-task from scratch, no inherited knowledge.
- **FRESH**: rediscover per generation with no inheritance.
- **COMPUTE_MATCHED**: non-recursive, pooled-train, same total budget.
- **RANDOM_EDIT / SHUFFLED_EDIT**: the self-modification loop with random / shuffled mutations.
- **BEST_STATIC**: strongest fixed procedure found on development (chosen, disclosed).
- **HUMAN_DESIGNED**: a human-specified procedure (disclosed; never scored as autonomous).
- **MEMORY_ONLY**: inherits the library of discovered structures but not the discovery *procedure*.
- **SELF_MOD**: the full recursive self-modification arm (the central test object).

## 7. Primary endpoints

- **Reliability**: one-sided 95% upper bound on false-identification rate over the preregistered
  negative population (≤1%), reported separately for target A and target B; plus sensitivity (recall),
  precision, and calibration.
- **Transfer**: held-out normalized cost (observations/table) at non-inferior solve accuracy (see margin
  in the transfer protocol).
- **Second-order**: held-out normalized cost of SELF_MOD vs FROZEN at equal compute.
- **Compounding**: the per-generation slope of (SELF_MOD − FROZEN) over ≥4 transitions, tested against
  zero and against COMPUTE_MATCHED.

## 8. What must still be approved by a human

Every element marked "UNRESOLVED / REQUIRES APPROVAL" across the protocol documents, collected in
`KSR144_EXECUTION_READINESS.md`. Nothing here is executable until preregistration is reviewed and
execution is separately authorized.
