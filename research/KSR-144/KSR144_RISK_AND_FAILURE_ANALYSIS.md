# KSR-144 — risk and failure analysis (DESIGN STAGE)

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

Design-stage. Enumerates the ways KSR-144 can fail or be wrong, and how each is classified. The design's
purpose is to falsify the RSI hypothesis, so failure modes are first-class, not exceptions.

## 1. Scientific failure modes (expected, preserved)

| Failure | Classification | Consequence |
|---|---|---|
| False-ID rate still > 1% after the reliability work | Q1 FAIL | no positive shared-structure claim is accepted |
| No transfer savings at non-inferior accuracy | Q2 FAIL | class reuse does not generalize to independent domains |
| SELF_MOD does not beat FROZEN at equal compute | Q3a FAIL | no second-order improvement |
| Positive slope not significant / not beyond compute-matched | Q3b FAIL | no compounding (plateau / cumulative-resource) |
| Later generations regress | REGRESSION | reported visibly; contradicts compounding |
| Transfer hurts out-of-class domains | NEGATIVE TRANSFER | reported; transfer scored FAIL on that direction |

## 2. Degenerate-detector traps (explicitly gated)

- **Reject-everything**: meets the ≤1% FP gate trivially; blocked by the recall ≥ 90% gate and the
  "no higher FP than matched nulls" clause.
- **Accept-everything / too-permissive group**: a group so large that independent draws coincide
  (KSR-92's "identity is not evidence under G3"); blocked by reporting identity relative to *chance*
  orbit-collision, not absolute.
- **Threshold gaming**: choosing the sensitivity threshold post hoc to look successful; blocked by
  preregistering the ≥90% recall / ≤1% FP thresholds and the escalation rule before any data.

## 3. Procedural / integrity risks

- **Runner bugs**: KSR-92 and the SELFMOD-1 build both needed runner repairs. Mitigation: freeze the
  runner, run a seed-0 equivalence check, keep crash evidence, and disclose any post-freeze repair with a
  one-line diff and a zero-rows-produced attestation (the SELFMOD-1 `RUNNER_CORRECTION.md` pattern).
- **Held-out leakage**: the discovery system reading sealed data. Mitigation: held-out generation and
  access live outside the system; hashes committed before the procedure freezes.
- **Dev-salt overfitting**: tuning the procedure to the development salt. Mitigation: independent seeds
  and domains; the pilot/tune surface is disclosed in full.
- **Post-hoc threshold changes / selective reporting / seed replacement**: prohibited by the governance
  section; every dropped seed is disclosed and re-run with the same seed.
- **Shared hidden implementation between domains** (transfer validity): blocked by the independence
  audit in `KSR144_TRANSFER_PROTOCOL.md` and by demoting any domain with a material shared dependency.

## 4. Compute / resource risk

The full design (8 generations × ≥16 lineages × 10 arms × 4 domains × 20–30 seeds) is materially larger
than KSR-92 (20 seeds × 10 gens × 13 arms). Resource estimates are in
`KSR144_EXECUTION_READINESS.md`. The risk is compute overrun on the single shared host; mitigation is a
staged execution plan (reliability first, then transfer, then second-order/compounding) and an explicit
early-stop rule that is *itself* preregistered.

## 5. Over-claiming risk (governance, not statistics)

A first-order transfer result is not second-order RSI; a second-order result is not compounding RSI; a
reproducible internal result is not independent external replication. These non-inflation boundaries are
stated in the design and enforced by the status line, which remains unchanged until each gate is met.

## 6. Unknown-unknowns

The biggest residual risk is model misspecification in the discovery-procedure genome (the edit grammar
might not expose a change that would actually help). This is itself a scientific outcome: if the grammar
is too restrictive, the second-order null is uninformative about "can CAIN improve its procedure" and is
reported as INCONCLUSIVE rather than FAIL. The grammar's expressiveness is a declared, reviewable design
choice, flagged for human approval.
