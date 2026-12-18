#!/usr/bin/env python3
"""KSR-166 — CAIN-43 library-learning loop (synthesize -> cache abstractions -> reuse).

Question: can the synthesis engine LEARN reusable sub-programs from solved tasks and
reuse them to solve NEW tasks with smaller programs (found at a smaller synthesis size)?
This is "learn reusable abstractions", the next capability up the RSI ladder from
solver improvement.

Mechanism:
1. Synthesize solutions for TRAINING tasks with base primitives.
2. Extract every proper sub-expression (of composite type, size >= 2) from those
   solutions as a reusable ABSTRACTION (a zero-argument primitive over the bound input x).
3. For each HELD-OUT task, synthesize twice: base-only, and base+library, recording the
   minimum program size at which a solution is found. A smaller size with the library =
   the abstraction transferred.

Honest scope: abstractions are extracted by structural reuse (sub-tree caching), not
invented. This is library learning / program re-use, not primitive invention.

NOT CONFIRMATORY. Deterministic.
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


def evaluate(expr, inp, lib=None):
    name = expr[0]
    if name == "x" or name == "n":
        return inp
    if lib is not None and name in lib:
        return lib[name][0](inp)
    fn = PRIM_BY_NAME[name][3]
    args = [evaluate(c, inp, lib) for c in expr[1:]]
    return fn(*args)


def expr_type(expr):
    return PRIM_BY_NAME[expr[0]][2]


def synthesize(examples, max_size=6, lib=None):
    bank = {"I": {1: []}, "L": {1: []}, "B": {1: []}}
    seen = set()
    sols = []

    def _freeze(v):
        if isinstance(v, (list, tuple)):
            return tuple(_freeze(x) for x in v)
        return v

    def add(expr, size):
        if expr[0] in PRIM_BY_NAME:
            t = expr_type(expr)
        elif lib and expr[0] in lib:
            t = lib[expr[0]][1]
        else:
            return
        try:
            beh = tuple(evaluate(expr, i, lib) for i, _ in examples)
        except Exception:
            return
        key = (t, tuple(_freeze(v) for v in beh))
        if key in seen:
            return
        seen.add(key)
        bank[t].setdefault(size, []).append((expr, beh))
        if all(beh[k] == examples[k][1] for k in range(len(examples))):
            sols.append(expr)

    # nullary base prims
    for p in PRIMS:
        if len(p[1]) == 0:
            add((p[0],), 1)
    # library abstractions (zero-argument over x)
    if lib:
        for name in lib:
            add((name,), 1)

    for size in range(2, max_size + 1):
        for p in PRIMS:
            args_t = p[1]
            if not args_t:
                continue
            if len(args_t) == 1:
                cs = [(size - 1,)]
            elif len(args_t) == 2:
                cs = [(a, size - 1 - a) for a in range(1, size - 1)]
            elif len(args_t) == 3:
                cs = [(a, b, size - 1 - a - b)
                      for a in range(1, size - 2) for b in range(1, size - 1 - a)
                      if size - 1 - a - b >= 1]
            for cszs in cs:
                groups = []
                ok = True
                for t, csz in zip(args_t, cszs):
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


def size_of(expr):
    return 1 + sum(size_of(c) for c in expr[1:])


def extract_abstractions(solutions):
    """All proper sub-expressions of composite type, size >= 2."""
    lib = {}
    seen = set()
    for sol in solutions:
        def walk(e):
            for c in e[1:]:
                walk(c)
            if e[0] in ("x", "n") or len(e[1:]) == 0:
                return
            if size_of(e) < 2:
                return
            key = str(e)
            if key in seen:
                return
            seen.add(key)
            name = f"abs_{len(lib)}"
            lib[name] = (lambda inp, _e=e: evaluate(_e, inp), expr_type(e))
        walk(sol)
    return lib


def fmt(expr):
    if expr[0] in ("x", "n"):
        return expr[0]
    if not expr[1:]:
        return expr[0]
    return f"{expr[0]}({', '.join(fmt(c) for c in expr[1:])})"


def min_size(examples, max_size, lib=None):
    sols = synthesize(examples, max_size=max_size, lib=lib)
    if not sols:
        return None
    return min(size_of(s) for s in sols)


TRAIN = {
    "sum_all":    ([([1, 2, 3], 6), ([4, 5], 9), ([], 0)]),
    "is_sorted":  ([([1, 2, 3], True), ([3, 1, 2], False), ([], True)]),
    "second_max": ([([1, 5, 3], 3), ([9, 2], 2), ([4, 4, 1], 4)]),
    "fib_list":   ([(0, []), (5, [0, 1, 1, 2, 3])]),
}
HELD = {
    "third_max":      ([([1, 5, 3, 9], 3), ([9, 2, 8], 2), ([4, 4, 1, 7], 4)]),
    "is_descending":  ([([3, 2, 1], True), ([1, 3, 2], False), ([], True)]),
    "second_smallest": ([([1, 5, 3], 3), ([9, 2], 9), ([4, 4, 1], 4)]),
}


def main():
    out = {}
    # train: synthesize and extract library
    train_sols = {name: synthesize(exs) for name, exs in TRAIN.items()}
    lib = extract_abstractions([s[0] for s in train_sols.values() if s])
    out["library_size"] = len(lib)
    out["library"] = list(lib.keys())

    # held-out: base vs library
    for name, exs in HELD.items():
        base_size = min_size(exs, max_size=8, lib=None)
        lib_size = min_size(exs, max_size=8, lib=lib)
        out[name] = dict(base_min_size=base_size, library_min_size=lib_size,
                         helped=(lib_size is not None and (base_size is None or lib_size < base_size)))
        print(f"{name:16s} base_min_size={base_size}  library_min_size={lib_size}  "
              f"{'HELPED' if out[name]['helped'] else 'no-help'}")

    json.dump(out, open("ksr166_library_learning_results.json", "w"), indent=1)
    print(f"\nlibrary abstractions learned: {out['library_size']}")
    print("wrote ksr166_library_learning_results.json")


if __name__ == "__main__":
    main()
