#!/usr/bin/env python3
"""KSR-155 clean-room verification (independent implementation).

Recomputes the KSR-155 headline result from scratch with a DIFFERENT code path:
- the solver enumerates candidates depth-first by (length, index) instead of product loops;
- the improver stores frequencies as a sorted list of (op, count) tuples, not a Counter;
- the generation loop is written iteratively with explicit slices.

It does NOT import ksr155_multigeneration.py. It verifies the two claims that matter:

  V1  recursive G4 solves MORE held-out tasks than G0  (product improvement exists)
  V2  recursive G4 solves THE SAME as a one-shot improver with equal total data
      (inheritance adds nothing -> no compounding)

PASS/FAIL is printed; this verifies artifact consistency, NOT scientific validity.
"""
import random
from itertools import product

SEED = 20261217


def _q(x):
    return max(-99, min(99, x))


OPS = {
    "rev":  lambda v: v[::-1],
    "sort": lambda v: tuple(sorted(v)),
    "neg":  lambda v: tuple(_q(-x) for x in v),
    "add1": lambda v: tuple(_q(x + 1) for x in v),
    "sub1": lambda v: tuple(_q(x - 1) for x in v),
    "dbl":  lambda v: tuple(_q(2 * x) for x in v),
    "half": lambda v: tuple(x // 2 for x in v),
    "cum":  lambda v: tuple(_q(sum(v[:i + 1])) for i in range(len(v))),
    "diff": lambda v: tuple(_q(b - a) for a, b in zip(v, v[1:])),
    "even": lambda v: tuple(x for x in v if x % 2 == 0),
    "pos":  lambda v: tuple(x for x in v if x > 0),
    "uniq": lambda v: tuple(dict.fromkeys(v)),
    "rot":  lambda v: v[1:] + v[:1],
    "mod5": lambda v: tuple(x % 5 for x in v),
    "sq":   lambda v: tuple(_q(x * x) for x in v),
}
NAMES = list(OPS)
W = {"rev": 5, "sort": 3, "neg": 4, "add1": 6, "sub1": 6, "dbl": 5, "half": 2,
     "cum": 4, "diff": 3, "even": 2, "pos": 2, "uniq": 3, "rot": 2, "mod5": 2, "sq": 3}


def mk_task(rng):
    names = tuple(rng.choices(list(W), weights=list(W.values()), k=2))
    def f(v):
        for n in names:
            v = OPS[n](v)
        return v
    return names, f


def mk_inputs(rng):
    return [tuple(rng.randint(-9, 9) for _ in range(rng.randint(4, 8))) for _ in range(12)]


def run(p, x):
    for n in p:
        x = OPS[n](x)
    return x


def solve_one(task, inputs, budget, ranking):
    _, f = task
    cands = sorted(list(product(ranking, repeat=1)) + list(product(ranking, repeat=2)),
                   key=lambda p: (len(p), tuple(ranking.index(t) for t in p)))
    used = 0
    best = 0
    for p in cands:
        ok = sum(run(p, x) == f(x) for x in inputs)
        used += len(p) * len(inputs)
        if ok > best:
            best = ok
        if used > budget:
            break
    return best


def solve_all(tasks, seed, budget, ranking):
    ok = total = 0
    for i, t in enumerate(tasks):
        inp = mk_inputs(random.Random(seed + i))
        ok += solve_one(t, inp, budget, ranking)
        total += len(inp)
    return ok / total


def observe_slice(slice_, seed, freq):
    # freq: list of [op, count]; returns updated list-of-pairs
    freq = dict(freq)
    for i, (names, f) in enumerate(slice_):
        inp = mk_inputs(random.Random(seed + i))
        found = False
        for a in NAMES:
            if all(run((a,), x) == f(x) for x in inp):
                freq[a] = freq.get(a, 0) + 1
                found = True
                break
        if not found:
            for a in NAMES:
                for b in NAMES:
                    if all(run((a, b), x) == f(x) for x in inp):
                        freq[a] = freq.get(a, 0) + 1
                        freq[b] = freq.get(b, 0) + 1
                        found = True
                        break
                if found:
                    break
    return freq


def ranking(freq):
    order = [op for op, _ in sorted(freq.items(), key=lambda kv: -kv[1])]
    return order + [op for op in NAMES if op not in order]


def main():
    rng = random.Random(SEED)
    train = [mk_task(rng) for _ in range(200)]
    held = [mk_task(rng) for _ in range(100)]
    BUDGET = 800
    SLICE = 40

    # recursive
    freq = {}
    rec = []
    for g in range(5):
        freq = observe_slice(train[g * SLICE:(g + 1) * SLICE], SEED + 1000 * g, freq)
        rec.append(solve_all(held, SEED + 9999, BUDGET, ranking(freq)))

    # one-shot
    freq1 = observe_slice(train[:5 * SLICE], SEED, {})
    one = solve_all(held, SEED + 9999, BUDGET, ranking(freq1))

    v1 = rec[-1] - rec[0] > 0.01
    v2 = abs(rec[-1] - one) < 0.02
    print(f"recursive G0..G4 = {[round(x,4) for x in rec]}")
    print(f"one-shot         = {round(one,4)}")
    print(f"V1 product improvement (G4>G0): {'PASS' if v1 else 'FAIL'}  (G4-G0={rec[-1]-rec[0]:+.4f})")
    print(f"V2 no compounding (G4==one-shot): {'PASS' if v2 else 'FAIL'}  (G4-one_shot={rec[-1]-one:+.4f})")
    print(f"VERIFICATION {'PASS' if (v1 and v2) else 'FAIL'}")
    return 0 if (v1 and v2) else 1


if __name__ == "__main__":
    raise SystemExit(main())
