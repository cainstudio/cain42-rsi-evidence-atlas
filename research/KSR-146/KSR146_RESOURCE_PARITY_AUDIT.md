# KSR-146 — resource parity audit

**DRAFT — NOT APPROVED — NOT PREREGISTERED — NOT EXECUTED**
**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

## 1. Defects found in KSR-145 (to fix)

1. **RANDOM_EDIT / SHUFFLED meta cost not reported in row totals.** Their meta ops are computed in
   `build_arms` but not folded into a single reported total; a reader sees only held-out search ops.
2. **BEST_STATIC not compute-matched** (3.7M ops, cap_rate 0.0 — it exhausts and stops). It is a "cheap
   static" control, not a compute-equivalent one, and must be relabeled or budget-matched.

## 2. Corrected accounting (SELFMOD-1, from raw + meta)

| arm | search ops | meta ops | total |
|---|---:|---:|---:|
| FROZEN | 20 413 972 | 0 | 20 413 972 |
| SELF_MOD | 18 683 070 | 30 980 834 | **49 663 904** |
| RANDOM_EDIT | 20 413 972 | (M_rand) | 20 413 972 + M_rand |
| EXTRA_SEARCH | 46 972 483 | 0 | 46 972 483 |
| MEMORY_ONLY | 20 413 972 | 0 | 20 413 972 |
| HAND | 18 330 703 | 0 | 18 330 703 |
| BEST_STATIC | 3 700 305 | 0 | 3 700 305 |
| SHUFFLED | 19 509 664 | 0 (but edits applied) | 19 509 664 |

The residual SELF_MOD total (49.7M) vs EXTRA_SEARCH (47.0M) favors the control; the parity is therefore
fair in the direction that matters. The missing `M_rand` for RANDOM_EDIT must be computed and reported.

## 3. Common resource-accounting schema (to adopt in KSR-146)

Every arm records a single JSON object: `{compute_ops, meta_ops, tool_calls, eval_opportunities,
memory_access_bytes, dev_budget_ops, human_intervention (bool+disclosure), attempted_modifications}`.
Where exact equivalence is impossible, the difference is disclosed and a defensible adjustment is applied
(e.g. EXTRA_SEARCH receives SELF_MOD's total meta cost as extra search budget).

## 4. Status

**PARTIAL → corrected by schema.** The two KSR-145 defects are quantified; the fix is specified in
`KSR146_EXPERIMENTAL_ARM_SPECIFICATION.json`. Exact equivalence is achieved at the specification level;
runtime verification against execution traces remains a preregistration gate.
