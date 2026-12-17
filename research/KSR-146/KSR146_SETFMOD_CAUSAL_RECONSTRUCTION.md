# KSR-146 — SELFMOD-1 causal reconstruction (mandate name "SETFMOD" = SELFMOD-1)

**DRAFT — NOT APPROVED — NOT PREREGISTERED — NOT EXECUTED**
**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

## 1. The preserved result (do not reinterpret)

- SELF_MOD 0.1667 vs FROZEN 0.1417 = **+0.025**, lower 95% **−0.069**, **p = 0.44**.
- HAND (human) 0.20 **beats** SELF_MOD.
- Five causality contrasts all fail (CI-low ≤ 0).
- Machinery curve 2→5→6→6 (two accepted edits, then rejected at G3).
- **NOT ESTABLISHED.** This interpretation is fixed and not altered by KSR-146.

## 2. Why SELF_MOD failed (causal reconstruction, from the recorded evidence)

1. **Small effect, high variance.** +0.025 ≈ 0.45 tasks; the two-way bootstrap CI spans −0.07 to +0.12.
   With 20 seeds × 18 tasks, a ~2.5-point effect cannot be distinguished from noise.
2. **Meta cost is enormous relative to the gain.** M = 30.98M meta ops to buy a non-significant gain,
   versus a 21.6M held-out search budget. The self-modification loop is not cost-effective here.
3. **The machinery plateaued.** The dev-test invention curve rose 2→5→6 then flat-lined; the third
   proposed edit (G2→G3) was rejected (parent 6 → child 6). The improver ran out of productive edits
   inside its two-edit reach within 3 generations.
4. **HAND > SELF_MOD.** The human-authored strategy, frozen before results, outperformed the
   self-modified strategy — a direct indicator that the edit space/acceptance rule is not yet finding
   structure the human could.
5. **No transfer of the dev gain.** The dev improvement (2→6) did not translate to a significant held-out
   gain, i.e. the improvement overfit its development curriculum.

## 3. Candidate bottlenecks (hypotheses, not conclusions)

- **Invention bottleneck:** the edit grammar (set_head_emits, set_order_key, etc.) is too shallow to
  express a materially better strategy; the improver exhausts it in 2 generations.
- **Diagnosis quality:** propose/test uses a small dev curriculum (13 tasks) and a single seed; the
  accept margin (1 task) is too coarse to distinguish real from noise.
- **Evaluation rejection:** the accept rule may reject genuinely useful edits when parent≈child.
- **Diminishing returns:** each accepted edit yields less than the previous (5→6 vs 2→5).

## 4. What KSR-146 will test (Phase 4), not assume

Whether these bottlenecks are real, via controlled new mechanisms (see
`KSR146_META_IMPROVEMENT_RESEARCH.md`). No mechanism is claimed to work until tested causally.

## 5. Status

SELFMOD-1 null is **preserved**; the causal reconstruction is **PARTIAL** (evidence-based hypotheses,
not yet causally confirmed). VERIFIED for the primary null.
