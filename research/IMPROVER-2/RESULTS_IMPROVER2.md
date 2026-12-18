# IMPROVER-2 / Successor Experiment (bounded toy domain)

**Status:** AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED  
**Date:** 2026-12-17 (run)  
**Scope:** Bounded numeric-policy improvers (IMPROVER-1 code lineage, `v2/` engine). Not a natural-language/neural agent. No external replication.

## 1) IMPROVER-1 preserved (baseline, not rewritten)
- Source frozen/audited: `/root/cain-work/improver1-source` (git e3a298f). `sha256sum -c FROZEN.sha256` and `results/LOCKED.sha256` **OK**.
- Audit: `improver2-20261217/AUDIT_IMPROVER1.md`.
- Verified IMPROVER-1 outcome (both scorings): S1/S2 supported (better at improving solvers; transfers to sealed kinds). **Not supported:** P1 (borderline/disagree), P2/S4/S6 (self-improvement not causal; original+same compute matched/beat), S3/S5 borderline. "Short rounds beat long" was confounded (start-score luck + uncounted check cost) — not a causal RSI proof.

## 2) IMPROVER-2 prereg + execution (actual run)
- Prereg: `IMPROVER2_PREREG.md` (frozen before this run's interpretation). Hypotheses H1-H5; arms A-E; fresh seeds; no post-hoc threshold changes.
- Harness/code: `exp2/experiment.cpp` (compiled with g++ -O3), engine `v2/{core,domains,sealed,meta}.h`.
- Run (fresh): `exp2/run_W16_B500_s9001.txt` (W=16 worlds/condition, B=500 practice trials, base seed=9001, domains 0-2 practice, 3-4 protected transfer; 95% bootstrap CIs; two-sided sign-flip p).

## 3) Results (evidence)

### Part 1 — Short rounds vs long (confound-controlled)
5 sequential rounds (B/5 each) vs 1 long (B), same total B; `long_matched` adds (k-1)*startEval trials to equalize short_seq extra internal start-evals; `short_checked` accepts a round only if heldout not worse (evaluator cost counted separately: 80 checks/domain).
- deltas short-long (pp): d0 +1.90 [-1.54,+5.30] p=0.31; d1 +1.29 [-3.41,+5.80] p=0.60; d2 +0.50 [-7.45,+8.72] p=0.91. **Inconclusive / no reliable advantage.**
- short-long_matched: also inconclusive (d0 +2.61 p=0.08, d1 +0.39 p=0.84, d2 +0.53 p=0.89).
- short_checked-long: d1 +6.19 [+0.81,+11.61] p=0.04 (signal) but d0 +2.58 p=0.21, d2 +1.19 p=0.72; uses extra heldout checks (not clean practice-budget). **Not a confirmed causal win; confound/selection cost remains.**

### Part 2 — Causal attribution (improve-the-improver)
Meta budget M=40 (each = one solver-episode), innerB=200, domains 0/1. Arms: A I0, B I0+hill meta, C I0+random meta, D HAND (manual stronger), E HAND+self-directed meta, F HAND+hill meta, G HAND+random meta.
- I0_hill == I0_rand == I0 (no change). I2_self == I2_rand == HAND (no change). I2_hill changed 1 slot but **worsened** (mean d0 3.65 vs 6.61).
- Paired deltas (avg d0-2): D_HAND-A_I0 = -0.61 [-4.97,+4.06] p=0.82 (HAND not better here). E_SELF-D_HAND = 0.00 (identical). E_SELF-F_HILL = +1.47 [-1.80,+4.44] p=0.40. **No measurable causal self-improvement advantage; no evidence self-directed > non-self-directed.**

### Part 3 — Successor (IMPROVER makes IMPROVER from I0)
Each maker improved I0-as-improver (meta M=40, innerB=200). **All products identical to I0** (A_I0/D_HAND/E_SELF/F_HILL/G_RAND -> same policy). All product deltas = 0.00. **No successor improvement demonstrated (IMPROVER-3 not achieved).**

### Part 4 — Generational compounding (G0=I0, G1=HAND, G2=self-from-G1, G3=self-from-G2)
G2 == G1 == G3 == HAND (self-directed produced no change). G1-G0 = -0.61 p=0.82; G2-G1 = 0; G3-G2 = 0. **No compounding; plateau at G1.**

### Part 5 — Economics (wall clock, this machine)
long(B=500) 0.002s; 5-round short 0.002s; self_directed meta (M=40,inner=200) 0.497s; hill_meta 0.750s.

## 4) Honest interpretation (adversarial)
- **Causal RSI advantage:** NOT supported. Self-directed meta produced no policy change and no gain over matched non-self controls.
- **Successor advantage (better improver creates better improver):** NOT demonstrated. All successor products collapsed to the baseline policy.
- **Generational compounding:** NOT demonstrated. G2/G3 identical to G1; no cumulative gain.
- **Short-round hypothesis:** NOT confirmed as a general causal mechanism under matched budgets; checked-acceptance shows a small mixed signal confounded by extra evaluator checks. The IMPROVER-1 confound (start-score luck / check cost) was controlled for but the effect did not survive cleanly.
- **Bottleneck (measured):** meta objective is extremely noisy (a "meta trial" is one solver episode) and M=40/innerB=200 gives no selectable gradient; I0 policy is minimal (4 slots) so random/hill edits rarely beat it; HAND is a local plateau under this budget. This explains the null successor/compounding result.

## 5) What would be required to close the gap (next decisive experiments)
1. **Meta-signal strengthening:** increase metaBudget/innerB and/or average K episodes per meta-eval with common random numbers (paired worlds) to reduce variance; pre-register power.
2. **Richer mutable improver representation / search operators** so meta-search has a gradient (current 4-slot I0 / 10-slot HAND may be saturation/representation-limited).
3. **Causal ablation:** self-directed vs hill vs random vs human-edit at *matched* meta-eval budget and *matched* acceptance rule, with independent scorer + fresh seeds.
4. **Successor test with acceptance gate:** only promote a successor if it beats predecessor on frozen improver-making battery (both scorers, prereg threshold); report negative if none pass.
5. **External replication & independent scorer** (this run: same model/session/machine; not independent).

## 6) Qualification against targets (not achieved)
- Level 5 (better improvement mechanism): NOT ESTABLISHED.
- Level 6 (improved improver creates better successor improver): NOT ESTABLISHED.
- Level 7 (repeated generational compounding): NOT ESTABLISHED.
- Level 8 (sustained, independently reproducible recursive improvement): NOT ESTABLISHED.

## 7) Artifacts
- Baseline audit: `AUDIT_IMPROVER1.md`
- Prereg: `IMPROVER2_PREREG.md`
- Code: `exp2/experiment.cpp`, `exp2/{core,domains,sealed,meta}.h`
- Raw run: `exp2/run_W16_B500_s9001.txt`
- This report: `RESULTS_IMPROVER2.md`

## 8) Blockers / non-claims
- **RSI-SO-2 / Project Genesis repo not present on this machine** (`/root` searched); no web-search tool available in-session to fetch `github.com/cainstudio/cain-42-meta-evolution-2026-12-12`. Therefore RSI-SO-2 reproduction and GENESIS_BASELINE_001 could **not** be executed here — reported as a blocker, not faked.
- No AGI claim. No RSI compounding claim. No hidden failures.
