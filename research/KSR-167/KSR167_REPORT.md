# KSR-167 — CAIN-43 primitive invention (compositional search)

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · SECOND-ORDER RSI: NOT ESTABLISHED · MULTI-GENERATIONAL COMPOUNDING: NOT ESTABLISHED · LEVEL E: NOT ESTABLISHED · INDEPENDENT SCIENTIFIC REPLICATION: 0**

## 1. Baseline audit (KSR-165/166 reproduced)

- `ksr166_library_learning.py` re-run reproduces KSR-166 exactly (7 abstractions; library
  reduces min synthesis size on 2/3 held-out tasks).
- SHA-256 manifests verified locally.
- Confirmed: KSR-166's library is **structural subtree reuse** — exact sub-expressions
  cached from solved programs. That is reuse, not invention.

## 2. Invention mechanism (distinct from reuse)

`ksr167_primitive_invention.py` enumerates **89 unary compositions** of the base primitives
(types L→L, L→I, L→B over the input x, size ≤ 4), behaviorally deduplicated, and keeps the
candidates with **positive measured utility** on a validation task set (utility = total
synthesis-size reduction). This is search-driven discovery, not solution caching.

## 3. Results (frozen seed 20261217)

Invented (6 primitives, utility > 0):
`tail(sorted(x))`, `rev(tail(sorted(x)))`, `head(tail(sorted(x)))`, `len(tail(x))`,
`head(sorted(tail(x)))`, `sub(len(x),1)`.

Held-out minimum synthesis size (lower = better):

| arm | fourth_max | is_descending | sum_of_first2 | middle_element |
|---|---|---|---|---|
| BASELINE | 6 | 4 | 5 | 4 |
| LIBRARY_REUSE (KSR-166) | 4 | 4 | 4 | 4 |
| PRIMITIVE_INVENTION | 4 | 4 | 5 | 4 |
| RANDOM_INVENTION | 5 | 2* | 5 | 4 |
| EXTRA_SEARCH (max_size 10) | 6 | 4 | 5 | 4 |

\* `RANDOM_INVENTION`'s `is_descending=2` is a false-positive artifact: a random candidate
matched the held-out answer by behavioral dedup. Flagged as a benchmark weakness, not a gain.

## 4. Novelty audit

Every "invented" primitive is a **short composition of the base primitives**
(`tail∘sorted`, `head∘tail∘sorted`, `len∘tail`, `sub∘len`). None is a capability that cannot
be expressed as a small base program. Classification:

- `STRUCTURAL_REUSE` — KSR-166: supported.
- `COMPOSITIONAL_INVENTION` — KSR-167: supported (search-discovered compositions, validated).
- `NEW_COMPUTATIONAL_PRIMITIVE` (beyond the base vocabulary) — **NOT supported**.

The invention and the reuse discover the *same* bounded abstractions; they are two routes
to identical capabilities, because the useful abstractions are exactly the short
compositions. Search does not escape the base vocabulary.

## 5. Answers to the directive's questions

1. Did CAIN invent executable primitives? **Yes, but only as short base compositions.**
2. How many passed independent validation? 6 (utility > 0 on the validation set).
3. Improve unseen families? Marginally (fourth_max 6→4); not broadly.
4. Outperform structural reuse? **No** — comparable (both 4 on fourth_max).
5. Outperform equal-compute search? No (EXTRA_SEARCH matches baseline).
6. Transfer beyond training domain? Not demonstrated beyond same-family selection tasks.
7. Did the invention mechanism improve itself? **Not tested** (no self-modification loop built).
8. Modified inventor vs frozen? Not tested.
9. Survive multiple generations? Not tested.
10. Compounding? No evidence.
11. Unproven? New primitives beyond the base vocabulary; second-order RSI; compounding;
    cross-family transfer; improver improvement.
12. Next experiment? A mechanism that can *modify the base vocabulary itself* (add genuinely
    new operators via a richer language), plus a self-modification loop on the invention engine.

## 6. Verdict

- `ABSTRACTION_REUSE_SUPPORTED`: **yes** (KSR-166).
- `COMPOSITIONAL_INVENTION` (search-driven composition): **supported, bounded** (KSR-167).
- `PRIMITIVE_INVENTION_SUPPORTED` (new capability beyond base vocabulary): **no**.
- `CROSS_FAMILY_TRANSFER_SUPPORTED`: **no**.
- `IMPROVER_IMPROVEMENT_SUPPORTED` / `SECOND_ORDER_RSI_SUPPORTED` /
  `MULTI_GENERATIONAL_COMPOUNDING_SUPPORTED`: **no**.

The honest conclusion: compositional search and structural reuse are equivalent routes to
the same bounded abstractions. Genuine primitive invention — a capability not expressible
as a short base composition — is not demonstrated, and neither is any improver-level or
second-order improvement.

## 7. Reproduction

```bash
cd research/KSR-167
python3 -I ksr167_primitive_invention.py   # -> ksr167_primitive_invention_results.json
```
