#!/usr/bin/env python3
"""KSR-155 — controlled multi-generation improver experiment (executable, exploratory).

Question (E in the program): does an improver keep improving across generations
G0 -> G4, and does inheritance (passing the accumulated improvement state) beat
non-inheritance at equal total compute?

What is measured (not a solver score): the IMPROVER's capability = held-out solve
rate of the solver it produces, at a fixed per-generation solver budget.

World: depth-2 symbolic programs over a NON-UNIFORM op distribution, so a better
op-frequency prior yields a better ranking and a better solver. The improver's
improvement state is its accumulated op-frequency prior (its "knowledge").

Arms (equal total compute across the whole experiment):
  RECURSIVE   G0..G4 each inherit the prior and add a fixed data slice; total data grows.
  FROZEN      G0 re-run every generation with the SAME per-generation data slice, no accumulation.
  ONE_SHOT    a single improver given the recursive arm's TOTAL data in one diagnostic (no generations).

The scientific contrast is RECURSIVE vs ONE_SHOT: if inheritance is worth anything
beyond merely accumulating data, RECURSIVE must beat ONE_SHOT. If they are equal,
the "multi-generation" advantage is fully explained by accumulated compute, not by
an improving improvement mechanism.

NOT CONFIRMATORY. Synthetic, frozen seed, deterministic (stdlib random only).
"""
import json
import random
from collections import Counter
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
OP_NAMES = list(OPS)
OP_WEIGHTS = {"rev": 5, "sort": 3, "neg": 4, "add1": 6, "sub1": 6, "dbl": 5,
              "half": 2, "cum": 4, "diff": 3, "even": 2, "pos": 2, "uniq": 3,
              "rot": 2, "mod5": 2, "sq": 3}
_WK, _WV = list(OP_WEIGHTS.keys()), list(OP_WEIGHTS.values())


def sample_program(rng, depth=2):
    return tuple(rng.choices(_WK, weights=_WV, k=depth))


def run_program(p, x):
    v = x
    for n in p:
        v = OPS[n](v)
    return v


def gen_inputs(rng, n=12):
    return [tuple(rng.randint(-9, 9) for _ in range(rng.randint(4, 8))) for _ in range(n)]


def make_task(rng):
    names = sample_program(rng)
    def f(v):
        for n in names:
            v = OPS[n](v)
        return v
    return names, f


def observe(tasks, inp_seed, prior):
    """Observe every task in the given slice; for each, solve it by trying single ops
    then pairs, and add the ops of the first full match to the prior (Counter). This is
    the improver's data-collection step. Returns the updated prior."""
    prior = Counter(prior)
    for i, (names, f) in enumerate(tasks):
        r = random.Random(inp_seed + i)
        inp = gen_inputs(r)
        found = False
        for a in OP_NAMES:
            if all(run_program((a,), x) == f(x) for x in inp):
                prior[a] += 1
                found = True
                break
        if not found:
            for a in OP_NAMES:
                for b in OP_NAMES:
                    if all(run_program((a, b), x) == f(x) for x in inp):
                        prior[a] += 1
                        prior[b] += 1
                        found = True
                        break
                if found:
                    break
    return prior


def ranking_from(prior):
    order = [op for op, _ in Counter(prior).most_common()]
    for op in OP_NAMES:
        if op not in order:
            order.append(op)
    return order


def solve_rate(tasks, inp_seed, budget, ranking):
    total_ok = total_inp = 0
    for i, t in enumerate(tasks):
        r = random.Random(inp_seed + i)
        inp = gen_inputs(r)
        _, f = t
        used = 0
        best_ok = 0
        for d in (1, 2):
            for p in product(ranking, repeat=d):
                ok = sum(run_program(p, x) == f(x) for x in inp)
                used += len(p) * len(inp)
                if ok > best_ok:
                    best_ok = ok
                if used > budget:
                    break
            if used > budget:
                break
        total_ok += best_ok
        total_inp += len(inp)
    return total_ok / max(1, total_inp)


def main():
    rng = random.Random(SEED)
    N_TRAIN = 200
    N_HELD = 100
    SOLVER_BUDGET = 800
    SLICE = 40          # per-generation data slice
    N_GEN = 5           # G0..G4

    train = [make_task(rng) for _ in range(N_TRAIN)]
    held = [make_task(rng) for _ in range(N_HELD)]

    # ---- RECURSIVE arm: inherit prior, add a fresh slice each generation ----
    prior = Counter()
    recursive = []
    for g in range(N_GEN):
        slice_ = train[g * SLICE:(g + 1) * SLICE]
        prior = observe(slice_, SEED + 1000 * g, prior)
        rank = ranking_from(prior)
        sr = solve_rate(held, SEED + 9999, SOLVER_BUDGET, rank)
        recursive.append(dict(generation=f"G{g}", data_observed=(g + 1) * SLICE,
                              solve_rate=round(sr, 4), prior_top=rank[:5]))

    # ---- FROZEN arm: no inheritance; each generation observes only its own slice ----
    frozen = []
    for g in range(N_GEN):
        slice_ = train[g * SLICE:(g + 1) * SLICE]
        p = observe(slice_, SEED + 1000 * g, Counter())
        sr = solve_rate(held, SEED + 9999, SOLVER_BUDGET, ranking_from(p))
        frozen.append(dict(generation=f"G{g}", data_observed=SLICE, solve_rate=round(sr, 4)))

    # ---- ONE_SHOT arm: single improver with the recursive arm's TOTAL data ----
    p_total = observe(train[:N_GEN * SLICE], SEED, Counter())
    one_shot = dict(data_observed=N_GEN * SLICE,
                    solve_rate=round(solve_rate(held, SEED + 9999, SOLVER_BUDGET,
                                                ranking_from(p_total)), 4))

    results = dict(seed=SEED, n_train=N_TRAIN, n_held=N_HELD, solver_budget=SOLVER_BUDGET,
                   slice=SLICE, n_generations=N_GEN,
                   recursive=recursive, frozen=frozen, one_shot=one_shot)
    json.dump(results, open("ksr155_multigeneration_results.json", "w"), indent=1)

    print("=== KSR-155 multi-generation improver ===")
    print("RECURSIVE (inherits prior):")
    for r in recursive:
        print(f"  {r['generation']}  data={r['data_observed']:3d}  held_solve={r['solve_rate']:.4f}  top={r['prior_top']}")
    print("FROZEN (no inheritance):")
    for r in frozen:
        print(f"  {r['generation']}  data={r['data_observed']:3d}  held_solve={r['solve_rate']:.4f}")
    print(f"ONE_SHOT (total data in one diagnostic): data={one_shot['data_observed']} held_solve={one_shot['solve_rate']:.4f}")
    print(f"\nrecursive G4 - G0 = {recursive[-1]['solve_rate'] - recursive[0]['solve_rate']:+.4f}")
    print(f"recursive G4 - one_shot = {recursive[-1]['solve_rate'] - one_shot['solve_rate']:+.4f}")
    print("\nwrote ksr155_multigeneration_results.json")


if __name__ == "__main__":
    main()
