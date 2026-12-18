# CAIN-43 — General program synthesis (architectural successor)

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · SECOND-ORDER RSI: NOT ESTABLISHED · MULTI-GENERATIONAL COMPOUNDING: NOT ESTABLISHED · LEVEL E: NOT ESTABLISHED · INDEPENDENT SCIENTIFIC REPLICATION: 0**

## 1. The CAIN-42 limitation, made precise

CAIN-42's solver is a search over a 15-operation, **sequence → sequence** vocabulary
(elementwise/reordering ops on integer lists). This representation cannot express:

- reductions to a scalar (`sum_all`),
- boolean predicates (`is_sorted`),
- scalar outputs (`second_max`),
- recursion / sequence generation (`fib_list`).

Those are exactly the four tasks the external pilot could not represent. The limitation is
**representational**, not a search failure: no composition of sequence→sequence ops can
return a scalar or boolean or grow a sequence by a recurrence.

## 2. CAIN-43: a typed functional DSL + bottom-up synthesis

CAIN-43 replaces the flat 15-op set with a **typed DSL** (`Int` / `Bool` / `List`) with:

- reductions: `sum`, `len`, `head`, `last`,
- predicates: `is_sorted`,
- list combinators: `sorted`, `rev`, `tail`,
- arithmetic: `add`,
- recursion: `unfold(a, b, n)` — a general second-order linear recurrence
  (`[a, b, a+b, b+(a+b), …]`), from which Fibonacci is the special case `unfold(0, 1, n)`.

A size-tracked, type-directed, behaviorally-deduplicated **bottom-up synthesis** engine
enumerates programs and checks them against input/output examples.

## 3. Result (all four previously-unrepresentable tasks)

| task | synthesized program |
|---|---|
| `sum_all` | `sum(x)` |
| `is_sorted` | `is_sorted(x)` |
| `second_max` | `head(tail(rev(sorted(x))))` |
| `fib_list` | `unfold(c0, c1, n)` |

Every task the old architecture could not express is now synthesized compositionally. The
new representation is what made them expressible — no hand-written "sum_all" or "fib" op
was added; `sum` is a general reduction, and `unfold` is a general recurrence.

## 4. Honest boundaries (unchanged)

- The DSL **primitives are still human-specified** (sum, sorted, unfold, …). What is
  automated is the *composition* (synthesis) into novel programs. This is program
  synthesis, not the system inventing new primitive operations from nothing.
- This is a **solver-level** architectural improvement (Level 0), not improver improvement,
  second-order RSI, or compounding. None of those statuses changes.
- `fib_list` relies on `unfold` being a provided primitive; a version that invents the
  recurrence combinator itself is future work.

## 5. Answers

1. **CAIN-42's fundamental limitation**: a sequence→sequence vocabulary with no scalars,
   booleans, reductions, or recursion.
2. **Can CAIN-43 construct programs outside the 15-op vocabulary?** Yes — demonstrated on
   all four tasks.
3. **Discover new algorithms?** It composes known primitives into correct programs; it does
   not invent new primitive operations.
4. **Solve unfamiliar software problems?** Not yet — this is integer/list computation, not
   real source editing (see the KSR-164 external harness).
5. **Learn reusable abstractions?** Not yet (no library-learning loop).
6–9. Improver/second-order/generational improvement: **not demonstrated**.
10. **Strongest reproducible result**: CAIN-43 synthesizes the four tasks CAIN-42 could not
    represent.
11. **Unproven**: second-order RSI, compounding, transfer to real software.
12. **Next**: an abstraction/library-learning loop (synthesize → cache reusable
    subprograms → reuse), and an improver that edits the DSL/grammar itself.

## 6. Reproduction

```bash
cd research/KSR-165
python3 -I cain43_synthesis.py   # -> cain43_synthesis_results.json
```
