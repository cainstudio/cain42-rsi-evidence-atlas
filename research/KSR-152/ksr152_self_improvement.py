#!/usr/bin/env python3
"""KSR-152 — first-order self-improvement benchmark (executable, exploratory).

Measures whether an adaptive improvement loop (diagnose -> hypothesize -> modify
-> evaluate -> accept/reject -> G1) raises HELD-OUT solve rate at matched compute,
against four controls. FIRST-ORDER only: the solver improves. Improving the
improver itself is KSR-154.

World: a "task" is a hidden program = a chain of `depth` ops applied to a
sequence of small ints. The solver sees a few input/output examples and must
reconstruct a matching program within a fixed op-evaluation budget.

The transferable regularity under test is a NON-UNIFORM op distribution: tasks
are drawn from weighted ops, so an improver that learns op frequencies from
training and re-orders the search solves held-out tasks of the same distribution
faster AT EQUAL COMPUTE. The controls check the gain is the *learning*, not more
search, a random edit, a static heuristic, or meaningless ordering.

Known simplification (documented, not hidden): the improver observes the training
task programs to estimate op frequencies. A future variant must infer the prior
from examples alone (that is a KSR-153/154 concern). The controls still bind.

Synthetic only. Frozen seed. Deterministic (stdlib `random` only).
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
_WKEYS = list(OP_WEIGHTS.keys())
_WVALS = list(OP_WEIGHTS.values())


def sample_program(rng, depth):
    return tuple(rng.choices(_WKEYS, weights=_WVALS, k=depth))


def run_program(program, x):
    v = x
    for n in program:
        v = OPS[n](v)
    return v


def make_task(rng, depth):
    names = sample_program(rng, depth)
    def f(v):
        for n in names:
            v = OPS[n](v)
        return v
    return names, f


def gen_inputs(rng, n=12):
    return [tuple(rng.randint(-9, 9) for _ in range(rng.randint(4, 8))) for _ in range(n)]


def evaluate(program, task, inputs):
    _, f = task
    return sum(run_program(program, x) == f(x) for x in inputs)


# ---- candidate enumeration over the FULL op space, with an ordering policy ----
def _all_candidates(order, max_depth):
    cands = []
    for d in range(1, max_depth + 1):
        cands.extend(product(order, repeat=d))
    return cands


def policies():
    def uniform(order, rng, max_depth):
        c = _all_candidates(order, max_depth)
        rng.shuffle(c)
        return c

    def freq_first(order, rng, max_depth):
        rank = {op: i for i, op in enumerate(order)}
        c = _all_candidates(order, max_depth)
        c.sort(key=lambda p: (sum(rank[o] for o in p), len(p)))
        return c

    def freq_reverse(order, rng, max_depth):
        rank = {op: i for i, op in enumerate(order)}
        c = _all_candidates(order, max_depth)
        c.sort(key=lambda p: (-sum(rank[o] for o in p), len(p)))
        return c

    def depth_first(order, rng, max_depth):
        rank = {op: i for i, op in enumerate(order)}
        c = _all_candidates(order, max_depth)
        c.sort(key=lambda p: (len(p), sum(rank[o] for o in p)))
        return c

    return {"uniform": uniform, "freq_first": freq_first,
            "freq_reverse": freq_reverse, "depth_first": depth_first}


def solve(task, inputs, budget, policy, op_ranking, rng, max_depth):
    _, f = task
    used = 0
    best = None
    best_ok = 0
    for p in policy(op_ranking, rng, max_depth):
        ok = evaluate(p, task, inputs)
        used += len(inputs) * len(p)
        if ok > best_ok:
            best_ok, best = ok, p
        if used > budget:
            break
    return best, best_ok, used


def run_solver(tasks, inp_seed, budget, policy, op_ranking, rng, max_depth):
    total_ok = 0
    total_inp = 0
    total_used = 0
    for i, t in enumerate(tasks):
        r = random.Random(inp_seed + i)
        inp = gen_inputs(r)
        _, ok, used = solve(t, inp, budget, policy, op_ranking, r, max_depth)
        total_ok += ok
        total_inp += len(inp)
        total_used += used
    return total_ok / max(1, total_inp), total_used


def main():
    rng = random.Random(SEED)
    N_TRAIN = 40
    N_HELD = 40
    DEPTH = 2
    BUDGET = 700
    MAX_DEPTH = 2

    train = [make_task(rng, DEPTH) for _ in range(N_TRAIN)]
    held = [make_task(rng, DEPTH) for _ in range(N_HELD)]

    P = policies()
    op_ranking_baseline = OP_NAMES[:]  # alphabetical, no learning

    # ---- G0: frozen baseline (uniform shuffle, alphabetical ranking) ----
    g0_train, g0_train_ops = run_solver(train, SEED, BUDGET, P["uniform"],
                                        op_ranking_baseline, random.Random(SEED + 1), MAX_DEPTH)
    g0_held, g0_held_ops = run_solver(held, SEED + 9999, BUDGET, P["uniform"],
                                      op_ranking_baseline, random.Random(SEED + 2), MAX_DEPTH)

    # ---- diagnose: estimate op frequencies from TRAINING programs ----
    freq = Counter()
    for names, _ in train:
        freq.update(names)
    op_ranking_learned = [op for op, _ in freq.most_common()]
    for op in OP_NAMES:
        if op not in op_ranking_learned:
            op_ranking_learned.append(op)

    candidates = {
        "M1_freq_first":   ("freq_first",   op_ranking_learned, "prioritize ops by training frequency"),
        "M2_freq_reverse": ("freq_reverse", op_ranking_learned, "prioritize RARE ops (expect worse)"),
        "M3_depth_first":  ("depth_first",  op_ranking_baseline, "search short chains first (static heuristic)"),
    }

    results = {"seed": SEED, "depth": DEPTH, "max_depth": MAX_DEPTH, "n_train": N_TRAIN,
               "n_held": N_HELD, "budget": BUDGET, "g0": {}, "candidates": {}, "controls": {}}
    results["g0"] = dict(train_solve=round(g0_train, 4), held_solve=round(g0_held, 4),
                         train_ops=g0_train_ops, held_ops=g0_held_ops)

    accepted, rejected = {}, {}
    for name, (pname, ranking, rationale) in candidates.items():
        tr_solve, tr_ops = run_solver(train, SEED, BUDGET, P[pname], ranking,
                                      random.Random(SEED + 3), MAX_DEPTH)
        he_solve, he_ops = run_solver(held, SEED + 9999, BUDGET, P[pname], ranking,
                                      random.Random(SEED + 4), MAX_DEPTH)
        results["candidates"][name] = dict(rationale=rationale, policy=pname,
                                            train_solve=round(tr_solve, 4),
                                            held_solve=round(he_solve, 4),
                                            train_ops=tr_ops, held_ops=he_ops)
        improved = he_solve - g0_held > 0.02
        (accepted if improved else rejected)[name] = dict(
            held_delta=round(he_solve - g0_held, 4), accepted=improved)
        print(f"{name:16s} {rationale:42s} train={tr_solve:.3f} held={he_solve:.3f} "
              f"delta={he_solve - g0_held:+.3f} -> {'ACCEPT' if improved else 'REJECT'}")

    results["decision"] = dict(accepted=accepted, rejected=rejected)

    # ---- G1 = G0 augmented with all ACCEPTED modifications ----
    g1_policy = "freq_first" if "M1_freq_first" in accepted else "uniform"
    g1_held, g1_held_ops = run_solver(held, SEED + 9999, BUDGET, P[g1_policy], op_ranking_learned,
                                      random.Random(SEED + 5), MAX_DEPTH)
    results["g1"] = dict(held_solve=round(g1_held, 4), held_ops=g1_held_ops,
                         held_delta=round(g1_held - g0_held, 4), modification=list(accepted.keys()))

    # ---- controls, compute-matched ----
    learning_cost = g0_train_ops                       # improver observed training at G0's cost
    extra_budget = BUDGET + learning_cost // N_TRAIN    # G0 + the per-task learning spend

    results["controls"]["FROZEN_BASELINE"] = dict(held_solve=g0_held)
    es_held, _ = run_solver(held, SEED + 9999, extra_budget, P["uniform"], op_ranking_baseline,
                            random.Random(SEED + 6), MAX_DEPTH)
    results["controls"]["EXTRA_SEARCH"] = dict(held_solve=round(es_held, 4), budget=extra_budget)

    random_rank = OP_NAMES[:]
    random.Random(SEED + 7).shuffle(random_rank)
    re_held, _ = run_solver(held, SEED + 9999, BUDGET, P["freq_first"], random_rank,
                            random.Random(SEED + 8), MAX_DEPTH)
    results["controls"]["RANDOM_EDIT"] = dict(held_solve=round(re_held, 4))

    bs_held, _ = run_solver(held, SEED + 9999, BUDGET, P["depth_first"], op_ranking_baseline,
                            random.Random(SEED + 9), MAX_DEPTH)
    results["controls"]["BEST_STATIC"] = dict(held_solve=round(bs_held, 4))

    shuffled_rank = op_ranking_learned[:]
    random.Random(SEED + 10).shuffle(shuffled_rank)
    sh_held, _ = run_solver(held, SEED + 9999, BUDGET, P["freq_first"], shuffled_rank,
                            random.Random(SEED + 11), MAX_DEPTH)
    results["controls"]["SHUFFLED"] = dict(held_solve=round(sh_held, 4))

    json.dump(results, open("ksr152_self_improvement_results.json", "w"), indent=1)

    print("\n=== summary ===")
    print(f"G0 frozen baseline held-out solve : {g0_held:.4f}")
    print(f"G1 (accepted) held-out solve      : {g1_held:.4f}  (delta {g1_held - g0_held:+.4f})")
    print("controls:")
    for c, v in results["controls"].items():
        extra = f" budget={v['budget']}" if "budget" in v else ""
        print(f"  {c:18s} held={v['held_solve']:.4f}{extra}")
    print("\nwrote ksr152_self_improvement_results.json")


if __name__ == "__main__":
    main()
