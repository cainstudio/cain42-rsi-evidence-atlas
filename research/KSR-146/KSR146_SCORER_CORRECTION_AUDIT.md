# KSR-146 — scorer correction audit

**DRAFT — NOT APPROVED — NOT PREREGISTERED — NOT EXECUTED**
**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

## 1. The defect

`scorer.py` (SELFMOD-1 independent scorer) reads Outcome B from
`meta["arms"]["SELF_MOD"]["meta"]["records"]`, but `run_selfmod.py` writes it at
`meta["arms"]["SELF_MOD"]["records"]` (no intermediate `"meta"` key). The result: `outcome_B_machinery`
is `null` despite the records being present.

## 2. Correction (one key path, no numerical logic changed)

```diff
- sm_meta = meta.get("arms", {}).get("SELF_MOD", {}).get("meta", {})
+ sm_meta = meta.get("arms", {}).get("SELF_MOD", {})
```

## 3. Corrected Outcome B

From `arms.SELF_MOD.records` (3 records, 4-generation chain):

| transition | parent_test_solved | child_test_solved | accepted | selfmod_ops |
|---|---|---|---|---|
| G0→G1 | 2 | 5 | True | 11 917 327 |
| G1→G2 | 5 | 6 | True | 9 760 955 |
| G2→G3 | 6 | 6 | False | 9 302 552 |

- accepted edits: 2 (`set_head_emits`, `set_order_key`); meta ops M = 30 980 834.
- **Corrected Outcome B:** machinery curve **2 → 5 → 6 → 6** (rise, rise, plateau). PARTIAL — the
  improvement machinery improved for two generations, then plateaued.

## 4. Does the correction change any reported result?

- **Outcome A (primary): unchanged.** The bug only affects the secondary Outcome B; the primary
  contrasts (all NOT MET) and the per-arm solve rates are unaffected.
- **KSR-145's reported interpretation is unchanged** (NOT ESTABLISHED). The corrected Outcome B actually
  *strengthens* the picture: the machinery rose on dev then plateaued, consistent with the null.
- **Original result preserved**; this is a transparent correction history, not a reinterpretation.

## 5. Status

Defect **VERIFIED and corrected**; corrected Outcome B **REPRODUCED**. The frozen scorer artifact is not
modified in place; the corrected key path is documented here and in `KSR146_CLEAN_ROOM_VERIFIER/`.
