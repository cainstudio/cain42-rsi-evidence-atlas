# IMPROVER-2 preregistration draft (to freeze BEFORE any qualifying run)

AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED

## Objective
Test (causally) whether recursive self-directed improvement yields a measurable advantage over ordinary/automated optimization at matched compute, and whether an improved improver can produce a better successor improver (IMPROVER-3).

## Frozen baseline
- G0 = IMPROVER-1 I0 (`src/core.h,domains.h,sealed.h,meta.h` from improver-1 @ e3a298f, FROZEN.sha256 verified).
- Reference stronger hand policy HAND (sensitivity only, not the causal claim).

## Primary hypotheses (pass/fail pre-registered)
- **H1 short-round:** K short independently-gated rounds > 1 long run at matched total trials (incl. gate cost), on practice (d0-d1) and sealed transfer (d2-d4). Controls: long-with-matched-restarts, no-gate short rounds. Report gate cost explicitly.
- **H2 causal self-improvement (P2-equivalent, decisive):** D (self-directed: improver improves own improvement policy) > E (equivalent non-self-directed edits) AND > B/C, at matched compute/intervention/data/eval.
- **H3 improver-making (P1-equivalent):** D produces improvers that improve solvers more than A on heldout practice+sealed.
- **H4 successor (Level 6 test):** frozen IMPROVER-2 (G1) produces IMPROVER-3 (G2) that beats G1 on improver-making under matched budget on fresh seeds.
- **H5 compounding (Level 7 test):** G(n+1) > G(n) on improver-making and transfer across >=2 successive generations, fresh protected tasks.

## Arms (matched total trials; gate/check cost counted)
A. I0, no self-change (baseline).  
B. I0 + ordinary/manual-equivalent edits (fixed edit budget).  
C. I0 + automated/random search (matched budget).  
D. I2/self-directed: improver applied to its own policy (self-improvement).  
E. I2-equivalent non-self-directed edits (same edit/op budget as D, not self-directed).

## Evaluation
- Practice domains d0 bits, d1 lists. Protected transfer d2 nums, d3 sat, d4 sched (sealed; no selection on them).
- Two independent scorers with separately committed code + secret seed hash BEFORE score reveal; both must agree on direction and primary passes preregistered threshold.
- Fresh seeds disjoint from dev; N>=24 lineages (power per spread.py; >=48 preferred for P2). Multiple seeds, bootstrap 95% CI, sign-flip permutation p, Holm correction within primary family.
- Primary metric = level-2 improver-making gain (product improver's solver gain on heldout), reported separately from level-1 solver gain.

## Thresholds (frozen before run)
- C1 sensitivity gate: HAND-vs-I0 >=1.0pp both scorers (else measurement underpowered -> no claim).
- H2/P2 causal: mean >=0.5pp AND Holm-corrected p<0.05 AND 95% CI lower > 0, both scorers.
- H3/P1: mean >=1.0pp AND Holm-corrected p<0.05 AND CI lower > 0, both scorers.
- H4 successor: G2-G1 >=0.5pp improver-making, matched budget, fresh seeds, both scorers.
- Any near-miss reported as NOT SUPPORTED (no rounding).

## Anti-confound / integrity
- Count gate/check cost in all budget comparisons (ADDENDUM lesson).
- Control lucky-start confound (K restarts / multi-start baseline).
- No threshold changes post-hoc; no seed dropping; deviations disclosed.
- Preserve raw JSONL, genomes, scores, costs, failures; publish hashes/manifests.
- Causal ablation required: remove self-directed component -> gain disappears.

## Stop/claim rules
- If C1 fails, report underpowered measurement; no causal claim.
- If H2 fails, report "no causal RSI advantage shown" (even if H3 positive).
- No AGI/Level-E/compounding claim. Level 6/7 only if H4/H5 fully met per this prereg.
