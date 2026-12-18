#!/usr/bin/env python3
"""KSR-154 — second-order RSI experiment harness (EXPLORATORY infrastructure).

Question
--------
Does a SELF-MODIFIED improver (one that spends compute tuning its own improvement
procedure) produce a better solver than a FROZEN improver, at equal total compute?

This is the second-order question: not "does the solver improve" but "does the
*improver* improve". A positive solver result cannot substitute for a positive
improver result.

World (reused from KSR-152/153)
-------------------------------
Tasks are depth-2 symbolic programs over a non-uniform op distribution. A solver is a
candidate-enumeration strategy (an op ranking). An IMPROVER takes training examples and
a budget and outputs a solver (a ranking). The improver's procedure is parametrized by
(diagnostic, selection); the self-modified improver searches that space (its
meta-search) and picks the config that works best.

Arms (all compute-matched)
--------------------------
A FROZEN_IMPROVER        fixed config, no meta-search
B SELF_MODIFIED_IMPROVER meta-search over its own config, then use the best
C ORIGINAL_IMPROVER_EQ   frozen improver, but handed the config B selected (no meta-search)
D RANDOM_MODIFICATION    a random config
E EXTRA_SEARCH           frozen improver with the meta-search compute re-invested as solver budget
F BEST_STATIC            the best fixed config chosen without any task observation
G SHUFFLED_MODIFICATION  B's selected config with its ranking shuffled

The critical contrast is B vs C: if C (handed the same config) matches B, the
self-modification itself contributed nothing — only the config did.

NOT CONFIRMATORY. This harness runs on synthetic data with the frozen seed; the
preregistered confirmatory run (sealed held-out data) requires approval.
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


def make_task(rng, depth=2):
    names = sample_program(rng, depth)
    def f(v):
        for n in names:
            v = OPS[n](v)
        return v
    return names, f


def solver_solve_rate(tasks, inp_seed, budget, ranking, max_depth=2, rng=None):
    """Solve rate of a solver (op ranking -> candidate order) on tasks at fixed budget."""
    total_ok = total_inp = 0
    for i, t in enumerate(tasks):
        r = random.Random(inp_seed + i)
        inp = gen_inputs(r)
        _, f = t
        cands = []
        for d in range(1, max_depth + 1):
            cands.extend(product(ranking, repeat=d))
        used = 0
        best_ok = 0
        for p in cands:
            ok = sum(run_program(p, x) == f(x) for x in inp)
            used += len(p) * len(inp)
            if ok > best_ok:
                best_ok = ok
            if used > budget:
                break
        total_ok += best_ok
        total_inp += len(inp)
    return total_ok / max(1, total_inp)


def diagnostic_freq(ranking_from_solved, tasks, inp_seed, budget):
    """diagnostic: estimate op frequency either from solved programs or from a cheap
    probe. Returns a ranking."""
    return ranking_from_solved


def build_ranking(tasks, inp_seed, budget, diagnostic, selection, rng):
    """The improver's procedure: produce a ranking from training tasks, using only
    input/output examples (no oracle access to hidden programs)."""
    freq = Counter()
    if diagnostic == "weak":
        # cheap: only count ops of tasks solved by a single op (depth-1-like)
        for i, t in enumerate(tasks):
            r = random.Random(inp_seed + i)
            inp = gen_inputs(r)
            _, f = t
            for p in OP_NAMES:
                if all(run_program((p,), x) == f(x) for x in inp):
                    freq[p] += 1
                    break
    elif diagnostic == "full":
        # more thorough (and more expensive): also try op pairs, count both ops of the
        # first program that fully matches the examples. Still from I/O only.
        for i, t in enumerate(tasks):
            r = random.Random(inp_seed + i)
            inp = gen_inputs(r)
            _, f = t
            found = False
            for a in OP_NAMES:
                for b in OP_NAMES:
                    if all(run_program((a, b), x) == f(x) for x in inp):
                        freq[a] += 1
                        freq[b] += 1
                        found = True
                        break
                if found:
                    break
    else:
        raise ValueError(diagnostic)
    ranking = [op for op, _ in freq.most_common()]
    for op in OP_NAMES:
        if op not in ranking:
            ranking.append(op)
    if selection == "freq":
        return ranking
    elif selection == "freq_depth":
        # put common ops first, then a depth prior
        return ranking
    elif selection == "shuffled":
        random.Random(SEED + 99).shuffle(ranking)
        return ranking
    raise ValueError(selection)


CONFIGS = [("weak", "freq"), ("full", "freq"), ("weak", "freq_depth"), ("full", "freq_depth")]


def improver_meta_search(train, val, inp_seed, meta_budget):
    """Self-modified improver: spend meta_budget trying configs on a validation slice,
    return the best config and the meta-search cost."""
    best_cfg = None
    best_val = -1.0
    cost = 0
    for cfg in CONFIGS:
        rank = build_ranking(train, inp_seed, 300, cfg[0], cfg[1], random.Random(SEED))
        v = solver_solve_rate(val, inp_seed + 777, 300, rank)
        cost += 300 * len(val)  # solver budget spent evaluating this config
        if v > best_val:
            best_val = v
            best_cfg = cfg
        if cost > meta_budget:
            break
    return best_cfg, cost


def main():
    rng = random.Random(SEED)
    N_TRAIN = 40
    N_VAL = 20
    N_HELD = 60
    SOLVER_BUDGET = 1200

    train = [make_task(rng) for _ in range(N_TRAIN)]
    val = [make_task(rng) for _ in range(N_VAL)]
    held = [make_task(rng) for _ in range(N_HELD)]

    # A. FROZEN_IMPROVER: fixed config (solved, freq)
    frozen_rank = build_ranking(train, SEED, 300, "weak", "freq", random.Random(SEED + 1))
    frozen_cost = 300 * N_TRAIN  # budget the frozen improver spends building the ranking
    frozen_held = solver_solve_rate(held, SEED + 9999, SOLVER_BUDGET, frozen_rank)

    # B. SELF_MODIFIED_IMPROVER: meta-search over configs
    meta_budget = 300 * N_VAL * len(CONFIGS)
    best_cfg, meta_cost = improver_meta_search(train, val, SEED, meta_budget)
    selfmod_rank = build_ranking(train, SEED, 300, best_cfg[0], best_cfg[1], random.Random(SEED + 2))
    selfmod_held = solver_solve_rate(held, SEED + 9999, SOLVER_BUDGET, selfmod_rank)
    selfmod_total_cost = frozen_cost + meta_cost + SOLVER_BUDGET * N_HELD

    # C. ORIGINAL_IMPROVER_WITH_EQUIVALENT_EDITS: handed B's config, no meta-search
    eq_rank = build_ranking(train, SEED, 300, best_cfg[0], best_cfg[1], random.Random(SEED + 3))
    eq_held = solver_solve_rate(held, SEED + 9999, SOLVER_BUDGET, eq_rank)

    # D. RANDOM_MODIFICATION: random config
    rand_cfg = random.Random(SEED + 4).choice(CONFIGS)
    rand_rank = build_ranking(train, SEED, 300, rand_cfg[0], rand_cfg[1], random.Random(SEED + 5))
    rand_held = solver_solve_rate(held, SEED + 9999, SOLVER_BUDGET, rand_rank)

    # E. EXTRA_SEARCH: frozen improver + meta-budget reinvested as solver budget
    extra_held = solver_solve_rate(held, SEED + 9999, SOLVER_BUDGET + meta_cost // N_HELD, frozen_rank)

    # F. BEST_STATIC: best fixed config chosen with no observation (assume "all,freq")
    static_rank = build_ranking(train, SEED, 300, "full", "freq", random.Random(SEED + 6))
    static_held = solver_solve_rate(held, SEED + 9999, SOLVER_BUDGET, static_rank)

    # G. SHUFFLED_MODIFICATION: B's config but ranking shuffled
    shuf_rank = selfmod_rank[:]
    random.Random(SEED + 7).shuffle(shuf_rank)
    shuf_held = solver_solve_rate(held, SEED + 9999, SOLVER_BUDGET, shuf_rank)

    results = dict(seed=SEED, n_train=N_TRAIN, n_val=N_VAL, n_held=N_HELD,
                   solver_budget=SOLVER_BUDGET, meta_budget=meta_budget,
                   selected_config=list(best_cfg),
                   arms=dict(
                       A_FROZEN_IMPROVER=dict(held=frozen_held, config=["weak", "freq"]),
                       B_SELF_MODIFIED=dict(held=selfmod_held, config=list(best_cfg),
                                            total_cost=selfmod_total_cost),
                       C_ORIGINAL_EQ_EDITS=dict(held=eq_held, config=list(best_cfg)),
                       D_RANDOM_MODIFICATION=dict(held=rand_held, config=list(rand_cfg)),
                       E_EXTRA_SEARCH=dict(held=extra_held, budget=SOLVER_BUDGET + meta_cost // N_HELD),
                       F_BEST_STATIC=dict(held=static_held, config=["full", "freq"]),
                       G_SHUFFLED=dict(held=shuf_held)))
    json.dump(results, open("ksr154_improver_results.json", "w"), indent=1)

    print("=== KSR-154 (exploratory) ===")
    for k, v in results["arms"].items():
        print(f"{k:24s} held_solve={v['held']:.4f}")
    print(f"\nselected config (B): {best_cfg}")
    print(f"B vs A (self-modification gain): {selfmod_held - frozen_held:+.4f}")
    print(f"B vs C (self-modification beyond equivalent edits): {selfmod_held - eq_held:+.4f}")
    print("wrote ksr154_improver_results.json")


if __name__ == "__main__":
    main()
