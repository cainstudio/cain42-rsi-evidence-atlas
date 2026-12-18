#!/usr/bin/env python3
"""KSR-153 — computational invention engine (executable, exploratory).

Question
--------
Can an engine *discover* a useful reusable primitive (a composite op) from unsolved
training tasks — not select it from a human list — and does that invention survive
cost accounting and the causal controls?

World
-----
A task is a single hidden token: either one of 15 base ops, or a hidden COMPOSITE
token = the 2-base-op program `dbl` then `add1` (x -> 2x + 1). The composite is
frequent. The frozen solver knows only the 15 base ops and searches depth 1, so it
solves every base-op task but cannot express any composite task (2 base ops).

The invention under test: does the engine discover the composite from unsolved
training examples and add it as one reusable primitive, thereby solving held-out
tasks it could not solve before — at accounted compute?

Provenance
----------
- Base ops, the composite, and the candidate-pair search space are HUMAN-SPECIFIED.
- The engine GENERATES candidate composites (all ordered op pairs), VALIDATES them
  against examples, and SELECTS the one that generalizes — all AUTOMATED.
- The engine is not credited for the human-specified search space.

Synthetic only. Frozen seed 20261217. Deterministic (stdlib random only).
"""
import json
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
OP_NAMES = list(OPS)

COMPOSITE = ("dbl", "add1")   # hidden frequent primitive: x -> 2x + 1


def run_task(task, x):
    tok = task[0]
    if tok == "COMPOSITE":
        return OPS[COMPOSITE[1]](OPS[COMPOSITE[0]](x))
    return OPS[tok](x)


def gen_inputs(rng, n=16):
    return [tuple(rng.randint(-9, 9) for _ in range(rng.randint(4, 8))) for _ in range(n)]


def make_task(rng, composite_w=0.4):
    return (("COMPOSITE" if rng.random() < composite_w else rng.choice(OP_NAMES)),)


def eval_program(program, task, inputs, comp=None):
    out = 0
    for x in inputs:
        v = x
        for tok in program:
            if tok == "INV":
                v = OPS[comp[1]](OPS[comp[0]](v))
            else:
                v = OPS[tok](v)
        out += (v == run_task(task, x))
    return out


def op_cost(program, n_inputs):
    return sum(2 if tok == "INV" else 1 for tok in program) * n_inputs


def solve(task, inputs, budget, library, max_depth, rng, comp=None):
    cands = []
    for d in range(1, max_depth + 1):
        cands.extend(product(library, repeat=d))
    cands.sort(key=lambda p: (sum(op_cost((t,), 1) for t in p), len(p)))
    used = 0
    best_ok = 0
    for p in cands:
        ok = eval_program(p, task, inputs, comp)
        used += op_cost(p, len(inputs))
        if ok > best_ok:
            best_ok = ok
        if used > budget:
            break
    return best_ok, used


def run_solver(tasks, inp_seed, budget, library, max_depth, rng, comp=None):
    total_ok = total_inp = total_used = 0
    solved = 0
    for i, t in enumerate(tasks):
        r = random.Random(inp_seed + i)
        inp = gen_inputs(r)
        ok, used = solve(t, inp, budget, library, max_depth, r, comp)
        total_ok += ok
        total_inp += len(inp)
        total_used += used
        if ok == len(inp):
            solved += 1
    return dict(solve_rate=total_ok / max(1, total_inp),
                frac_solved=solved / max(1, len(tasks)), op_cost=total_used)


def discover(train_tasks, inp_seed, budget):
    """From the first unsolved training task, test every ordered pair (a,b);
    collect pairs that match all examples. Disambiguate with more unsolved tasks
    if needed. Returns (candidates, discovery_cost, n_unsolved)."""
    unsolved = []
    for i, t in enumerate(train_tasks):
        r = random.Random(inp_seed + i)
        inp = gen_inputs(r)
        ok, _ = solve(t, inp, budget, OP_NAMES, 1, r)
        if ok < len(inp):
            unsolved.append((t, inp))
    if not unsolved:
        return [], 0, 0
    pairs = list(product(OP_NAMES, OP_NAMES))
    cost = 0
    survivors = None
    for (t, inp) in unsolved:
        if survivors is None:
            cand = []
            for (a, b) in pairs:
                cost += 2 * len(inp)
                if all(OPS[b](OPS[a](x)) == run_task(t, x) for x in inp):
                    cand.append((a, b))
            survivors = cand
        else:
            # disambiguate: keep only pairs that also match this task
            cost += 2 * len(inp) * len(survivors)
            survivors = [(a, b) for (a, b) in survivors
                         if all(OPS[b](OPS[a](x)) == run_task(t, x) for x in inp)]
        if len(survivors) <= 1:
            break
    return survivors, cost, len(unsolved)


def main():
    rng = random.Random(SEED)
    N_TRAIN = 40
    N_HELD = 80
    BUDGET = 2000

    train = [make_task(rng) for _ in range(N_TRAIN)]
    held = [make_task(rng) for _ in range(N_HELD)]

    # FROZEN_BASELINE: depth-1 base-op search
    g0 = run_solver(held, SEED + 9999, BUDGET, OP_NAMES, 1, random.Random(SEED + 1))
    g0_train = run_solver(train, SEED, BUDGET, OP_NAMES, 1, random.Random(SEED + 2))

    # DISCOVERY
    survivors, disc_cost, n_unsolved = discover(train, SEED, BUDGET)
    print(f"unsolved training: {n_unsolved}/{N_TRAIN}; discovery cost {disc_cost}")
    print("discovered composites:", [list(p) for p in survivors])

    inventions = []
    for comp in survivors[:3]:
        is_true = comp == COMPOSITE
        lib = OP_NAMES + ["INV"]
        inv_held = run_solver(held, SEED + 9999, BUDGET, lib, 1, random.Random(SEED + 3), comp=comp)
        inv_train = run_solver(train, SEED, BUDGET, lib, 1, random.Random(SEED + 4), comp=comp)
        net = dict(inv_held)
        net["op_cost"] = inv_held["op_cost"] + disc_cost
        inventions.append(dict(composite=list(comp), is_true_composite=is_true,
                               discovery_cost=disc_cost, train=inv_train,
                               held=inv_held, held_net=net))

    best_inv = max(inventions, key=lambda x: x["held"]["frac_solved"]) if inventions else None

    # CONTROLS (equal nominal budget = BUDGET; COMPUTE_MATCHED = net per-task budget)
    net_per_task = (best_inv["held_net"]["op_cost"] // N_HELD) if best_inv else BUDGET
    controls = {}
    controls["FROZEN_BASELINE"] = g0
    controls["EXTRA_SEARCH"] = run_solver(held, SEED + 9999, BUDGET, OP_NAMES, 2, random.Random(SEED + 5))
    controls["COMPUTE_MATCHED_SEARCH"] = run_solver(held, SEED + 9999, net_per_task, OP_NAMES, 2,
                                                    random.Random(SEED + 9))
    controls["EXTRA_SEARCH_SUFFICIENT"] = run_solver(held, SEED + 9999, 4000, OP_NAMES, 2,
                                                     random.Random(SEED + 10))
    controls["RANDOM_EDIT"] = run_solver(held, SEED + 9999, BUDGET, OP_NAMES + ["INV"], 1,
                                         random.Random(SEED + 6), comp=("add1", "sub1"))
    controls["SHUFFLED"] = run_solver(held, SEED + 9999, BUDGET, OP_NAMES + ["INV"], 1,
                                      random.Random(SEED + 7), comp=(COMPOSITE[1], COMPOSITE[0]))

    results = dict(seed=SEED, budget=BUDGET, n_train=N_TRAIN, n_held=N_HELD,
                   composite=dict(impl=list(COMPOSITE)), g0=g0, g0_train=g0_train,
                   discovery=dict(cost=disc_cost, n_unsolved=n_unsolved,
                                  discovered=[list(p) for p in survivors]),
                   inventions=inventions,
                   accepted_composite=best_inv["composite"] if best_inv else None,
                   controls=controls)
    json.dump(results, open("ksr153_invention_results.json", "w"), indent=1)

    print(f"\n=== KSR-153 ===")
    print(f"FROZEN_BASELINE held frac_solved={g0['frac_solved']:.3f} solve={g0['solve_rate']:.3f} cost={g0['op_cost']}")
    for inv in inventions:
        print(f"candidate {inv['composite']} true={inv['is_true_composite']} "
              f"held frac_solved={inv['held']['frac_solved']:.3f} cost={inv['held']['op_cost']} "
              f"(+disc {inv['discovery_cost']} = net {inv['held_net']['op_cost']})")
    if best_inv:
        print(f"accepted composite: {best_inv['composite']} (true={best_inv['is_true_composite']})")
    print("controls:")
    for c, v in controls.items():
        print(f"  {c:16s} frac_solved={v['frac_solved']:.3f} solve={v['solve_rate']:.3f} cost={v['op_cost']}")
    print("\nwrote ksr153_invention_results.json")


if __name__ == "__main__":
    main()
