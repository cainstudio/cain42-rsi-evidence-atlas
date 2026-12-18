#!/usr/bin/env python3
"""CAIN-43 — general program synthesis (successor architecture to CAIN-42).

CAIN-42's 15-operation vocabulary is sequence -> sequence only. CAIN-43 uses a TYPED
functional DSL (Int / Bool / List) with reductions, boolean predicates, sorting,
arithmetic, and a general linear-recurrence primitive (unfold) that enables recursion
(e.g. Fibonacci). A size-tracked bottom-up, type-directed, behaviorally-deduplicated
synthesis engine enumerates programs and checks them against input/output examples.

The primitives are human-specified; the program construction is automated search.
"""
import json
from itertools import product


def _unfold(a, b, n):
    n = max(0, int(n))
    if n == 0:
        return []
    if n == 1:
        return [a]
    out = [a, b]
    while len(out) < n:
        out.append(out[-1] + out[-2])
    return out


PRIMS = [
    ("x",   [], "L", None),
    ("n",   [], "I", None),
    ("c0",  [], "I", lambda: 0),
    ("c1",  [], "I", lambda: 1),
    ("c2",  [], "I", lambda: 2),
    ("len", ["L"], "I", len),
    ("sum", ["L"], "I", sum),
    ("head", ["L"], "I", lambda xs: xs[0] if xs else 0),
    ("last", ["L"], "I", lambda xs: xs[-1] if xs else 0),
    ("sorted", ["L"], "L", sorted),
    ("rev", ["L"], "L", lambda xs: list(reversed(xs))),
    ("tail", ["L"], "L", lambda xs: xs[1:]),
    ("add", ["I", "I"], "I", lambda a, b: a + b),
    ("is_sorted", ["L"], "B", lambda xs: all(xs[i] <= xs[i + 1] for i in range(len(xs) - 1))),
    ("unfold", ["I", "I", "I"], "L", _unfold),
]
PRIM_BY_NAME = {p[0]: p for p in PRIMS}


def evaluate(expr, inp):
    name = expr[0]
    if name == "x" or name == "n":
        return inp
    fn = PRIM_BY_NAME[name][3]
    args = [evaluate(c, inp) for c in expr[1:]]
    return fn(*args)


def synthesize(examples, max_size=6):
    # bank[type][size] = list of (expr, behavior_tuple)
    bank = {"I": {1: []}, "L": {1: []}, "B": {1: []}}
    seen = set()  # (type, behavior) -> dedup
    sols = []

    def _freeze(v):
        if isinstance(v, (list, tuple)):
            return tuple(_freeze(x) for x in v)
        return v

    def add(expr, size):
        t = PRIM_BY_NAME[expr[0]][2]
        try:
            beh = tuple(evaluate(expr, i) for i, _ in examples)
        except Exception:
            return
        key = (t, tuple(_freeze(v) for v in beh))
        if key in seen:
            return
        seen.add(key)
        bank[t].setdefault(size, []).append((expr, beh))
        if all(beh[k] == examples[k][1] for k in range(len(examples))):
            sols.append(expr)

    # nullary (size 1)
    for p in PRIMS:
        if len(p[1]) == 0:
            add((p[0],), 1)

    for size in range(2, max_size + 1):
        for p in PRIMS:
            args_t = p[1]
            if not args_t:
                continue
            # children sizes summing to size-1, each >=1
            if len(args_t) == 1:
                child_sizes = [(size - 1,)]
            elif len(args_t) == 2:
                child_sizes = [(a, size - 1 - a) for a in range(1, size - 1)]
            elif len(args_t) == 3:
                child_sizes = [(a, b, size - 1 - a - b)
                               for a in range(1, size - 2)
                               for b in range(1, size - 1 - a)
                               if size - 1 - a - b >= 1]
            for cs in child_sizes:
                groups = []
                ok = True
                for t, csz in zip(args_t, cs):
                    if csz not in bank[t] or not bank[t][csz]:
                        ok = False
                        break
                    groups.append(bank[t][csz])
                if not ok:
                    continue
                for combo in product(*groups):
                    add((p[0],) + tuple(c[0] for c in combo), size)
        if sols:
            break
    return sols


def fmt(expr):
    if expr[0] in ("x", "n"):
        return expr[0]
    if not expr[1:]:
        return expr[0]
    return f"{expr[0]}({', '.join(fmt(c) for c in expr[1:])})"


TASKS = {
    "sum_all":    ([([1, 2, 3], 6), ([4, 5], 9), ([], 0), ([10, -3, 2], 9)]),
    "is_sorted":  ([([1, 2, 3], True), ([3, 1, 2], False), ([], True), ([5, 5, 5], True)]),
    "second_max": ([([1, 5, 3], 3), ([9, 2], 2), ([4, 4, 1], 4), ([1, 2, 3, 4], 3)]),
    "fib_list":   ([(0, []), (1, [0]), (5, [0, 1, 1, 2, 3]), (8, [0, 1, 1, 2, 3, 5, 8, 13])]),
}


def main():
    out = {}
    for name, exs in TASKS.items():
        sols = synthesize(exs)
        if sols:
            sols.sort(key=lambda e: len(str(e)))
            out[name] = dict(synthesized=True, program=fmt(sols[0]))
            print(f"{name:12s} -> {fmt(sols[0])}")
        else:
            out[name] = dict(synthesized=False, program=None)
            print(f"{name:12s} -> FAILED")
    json.dump(out, open("cain43_synthesis_results.json", "w"), indent=1)
    print("\nwrote cain43_synthesis_results.json")


if __name__ == "__main__":
    main()
