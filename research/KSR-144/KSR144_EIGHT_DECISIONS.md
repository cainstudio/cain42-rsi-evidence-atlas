# KSR-144 — eight human-approval decisions (DESIGN STAGE — recommendations for approval)

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

These are recommendations, not adopted decisions. Each requires explicit human approval before
preregistration. Nothing here is silently finalized.

---

## D1 — Accuracy non-inferiority margin

- **Current proposal:** 2 percentage points (absolute) solve-accuracy, transfer vs no-transfer baseline.
- **Alternatives:** 1pp (strict), 3pp (lenient), or a one-sided equivalence test with a cost-accuracy
  tradeoff curve.
- **Trade-offs:** 1pp is safest against "efficiency manufactured by sacrificing accuracy" but risks
  rejecting genuine transfer on sampling noise; 3pp risks admitting a transfer whose savings are partly
  bought with accuracy.
- **Statistical consequence:** at accuracy SD ≤ 0.03 the 2pp margin has power ≈ 1.0 at 20 seeds (S2).
  A smaller margin would need more seeds; a larger margin weakens the claim.
- **Security/resource:** none material.
- **Recommendation:** **adopt 2pp**, with a preregistered escalation that any domain whose accuracy loss
  exceeds 2pp is reported as FAIL even if its cost savings exceed 10%.
- **Evidence:** S2 non-inferiority power ≈ 1.0; KSR-92 between-seed accuracy noise is well under 2pp.
- **If changed later:** changing the margin after seeing results is a post-hoc threshold change and
  voids the transfer verdict.

## D2 — Sensitivity threshold (recall floor)

- **Current proposal (revised R2):** recall point estimate ≥ 90% AND one-sided 95% lower bound ≥ 80%,
  on ≥ 200 planted positives per target.
- **Alternatives:** a bare 90% point estimate on 34 positives (rejected — see below); a stricter lower
  bound ≥ 85%; a single threshold with no lower bound.
- **Trade-offs:** the lower-bound clause guards against a lucky small-sample 90%; ≥200 positives are
  cheap to generate synthetically.
- **Statistical consequence:** 34 positives cannot certify a 90% floor (34/34 → lower bound 0.897).
  200 positives with 180/200 observed gives lower bound ≈ 0.85. Reject-everything (0%) is decisively
  rejected.
- **Recommendation:** **adopt R2** (90% point + 80% lower bound, ≥200 positives/target).
- **Evidence:** S1 recall CIs.
- **If changed later:** lowering the floor post hoc lets a weak detector through and invalidates the
  "not reject-everything" guarantee.

## D3 — Edit-grammar expressiveness (nine-component genome)

- **Current proposal:** the nine modifiable components with a finite, declared rule library and bounded
  mutation operators (replace/compose/delete/reorder); immutable external gates enumerated.
- **Alternatives:** a larger genome (e.g. allowing edits to the monomial-class *representation* grammar),
  or a smaller one (profile + validation only).
- **Trade-offs:** too small a genome makes a second-order null uninformative (the system may simply not
  be *able* to express a useful edit); too large risks the system reaching around the immutable gates.
- **Security:** the grammar must not expose the evaluator, held-out access, seeds, budgets, or scoring.
  Any rule that encodes a human-authored winning procedure is quarantined as HUMAN_DESIGNED.
- **Recommendation:** **adopt the nine-component genome** and require a documented proof (in the
  preregistration) that no edit path reaches an immutable gate. Flag: if review finds the genome too
  inexpressive, the second-order result becomes INCONCLUSIVE, not FAIL.
- **Evidence:** the genome is the KSR-92 `state` + learning rules made explicit; every component is
  already a real, nameable procedure element.
- **If changed later:** expanding the grammar mid-study redefines "self-modification" and must be treated
  as a new study.

## D4 — Compounding slope

- **Current proposal (revised R1):** compounding = significant positive slope of the *per-generation
  gains* (curvature), minimum meaningful slope 0.01/gen, over 8 generations × ≥16 lineages, plus the
  control/lineage conditions.
- **Alternatives:** positive gap-slope (rejected — confuses constant improvement with compounding);
  a higher/lower minimum slope.
- **Trade-offs:** 0.01/gen at gain SD 0.02 is the smallest curvature the 8-generation design can detect
  at 90% power; a smaller target would be underpowered, a larger one less sensitive.
- **Recommendation:** **adopt R1** (curvature, slope ≥ 0.01/gen, g=8, L≥16).
- **Evidence:** S4 (constant → 2.2% false-declare, accelerating → 100% power).
- **If changed later:** switching to gap-slope after observing results would re-admit constant
  improvement as "compounding" and invalidate the claim.

## D5 — Design effect (dependence)

- **Current proposal:** lineage-clustered bound; design effect ≥ 1.5; negative population ≈ 1 000.
- **Alternatives:** i.i.d. (rejected — S1 shows 7× false-acceptance inflation at ICC 0.3); a fixed
  design effect of 2 or 3; a beta-binomial fit from a pilot.
- **Trade-offs:** a larger design effect costs more negative examples; a smaller one risks an
  anti-conservative gate.
- **Recommendation:** **adopt design effect ≥ 1.5 with a preregistered escalation** — if the pilot
  estimates ICC > 0.1, scale the negative population by the fitted design effect (bounded at 3.0).
- **Evidence:** S1 dependence table (tfp=1%, ρ=0.3 → 17.6% vs 2.4% i.i.d.).
- **If changed later:** reverting to i.i.d. after seeing clustered results voids the reliability gate.

## D6 — Resource plan

- **Current proposal:** staged execution (reliability → transfer → second-order → compounding), with the
  compounding stage gated on its own compute authorization.
- **Alternatives:** run everything at once (risk: compute overrun on one host); run a reduced
  compounding grid.
- **Recommendation:** **adopt the staged plan** and the budget in `KSR144_RESOURCE_BUDGET.md`, with the
  second-order+compounding stage (≈ 10²–10³× KSR-92's lineage-runs) requiring separate authorization.
- **Evidence:** KSR-92 ran 20×10×13 arms on one host; the compounding stage is the dominant cost.
- **If changed later:** an un-staged run that overruns budget forces seed-dropping or threshold changes —
  both prohibited.

## D7 — Escalation rule (20 → 40 seeds)

- **Current proposal:** escalate transfer seeds from 20 to 40 iff the pre-registered pilot SD exceeds
  0.08 in normalized-cost units; equivalent rule for second-order (SD > 0.022 → 60 seeds) and for the
  reliability design effect (ICC > 0.1 → scale negatives).
- **Alternatives:** fixed 40 everywhere (simpler, costlier); no escalation (risk under-power).
- **Recommendation:** **adopt the SD-based escalation rule**, written into the preregistration before the
  pilot, applied mechanically and disclosed.
- **Evidence:** S2/S3 power curves; 20 seeds already ≥90% at SD 0.08.
- **If changed later:** escalation decided after seeing the pilot is post-hoc and must be disclosed as a
  deviation.

## D8 — KSR-90 archive decision

- **Current proposal:** preserve the superseded `ksr90-f05e44-20261217` scaffold untouched; add a
  one-line README pointer marking it "superseded, not part of KSR-144, do not cite as a KSR-144
  artifact"; do **not** modify any historical KSR-90/91/92 file.
- **Alternatives:** delete it (risk of losing provenance); leave it completely unlabeled (risk of
  confusion with KSR-144).
- **Recommendation:** **adopt the pointer-only archive** — add a marker file, never edit historical
  content, and record the marker's SHA-256 in the KSR-144 manifest.
- **Evidence:** the scaffold exists and its content is unrelated to KSR-144's questions.
- **If changed later:** deleting historical artifacts destroys provenance; relabeling them as KSR-144
  would be a provenance violation.

---

**Bottom line:** D1–D8 are recommended for approval as stated; D2 and D4 incorporate the two substantive
corrections (R2 and R1) the simulations forced. No decision is final until a human approves it, and the
approved values are frozen into the preregistration verbatim.
