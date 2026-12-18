# CAIN-42 — Solution-leakage audit (Part 3 of PROJECT REBIRTH)

Date: 2026-12-18. This audit answers: **was CAIN inventing mechanisms, or being given the
answer (the hidden program) by the experiment designer?**

## Method

Grepped every improver for direct access to the hidden task program (`names` / `(a,b)`
labels) versus learning only from input/output examples.

## Findings

| experiment | line | access | verdict |
|---|---|---|---|
| KSR-152 | `ksr152_self_improvement.py:179-180` (`freq.update(names)`) | reads **hidden program labels** directly | **LEAK** |
| KSR-154 | `build_ranking` "full"/"weak" diagnostics | tests candidate ops/pairs against observed I/O (`f`) | clean |
| KSR-155 | `observe()` (unpacks `names`, uses `f`) | tests candidate ops/pairs against I/O | clean |
| KSR-162 | `flat_improver`/`positional_improver` | reads `(a,b)` labels from examples | **LEAK** (the examples carry labels) |
| KSR-163 | strategies read `(a,b)` labels from examples | **LEAK** (same) |

## Conclusion

1. **KSR-152's improver had oracle access to hidden programs** — it counted op frequencies
   from the answer itself. It was documented as a "known simplification" but is a genuine
   solution leak.
2. **KSR-162/163 pass the hidden program labels through the examples** — the improver
   received `(a,b)` tuples, so it never had to infer structure from raw I/O.
3. **KSR-154/155 are clean** — they infer op/pair frequencies by testing candidates against
   observed input/output behavior. Crucially, KSR-155 (clean) and KSR-154 (clean) reached
   the same negative second-order conclusion as the leaky KSR-152 — so the leaks did **not**
   rescue the result; the no-compounding conclusion is robust to the leakage.

## Action

KSR-164 removes the leak: the improver receives **only raw input/output pairs** (no program
labels), and infers features by testing candidate ops against I/O. It also replaces the
four-option / fixed-strategy space with an **open-ended real-valued strategy space**.
