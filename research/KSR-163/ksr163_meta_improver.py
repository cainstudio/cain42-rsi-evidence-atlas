#!/usr/bin/env python3
"""KSR-163 — a self-representational meta-learning improver.

The KSR-162 diagnosis: prior improvers plateau because their improvement procedure is a
hardcoded function (count frequencies, sort) — not data, so it cannot be improved. This
experiment makes the improvement procedure *data*: a level-2 SELECTOR that maps
(family observations) -> (best level-1 strategy), learned from meta-training families and
evaluated on unseen families.

Levels, measured separately:
  LEVEL 0 (solver)     : search a program given a ranking.
  LEVEL 1 (improver)   : map few-shot examples -> a solver (flat / positional / cooc).
  LEVEL 2 (meta)       : map few-shot examples -> the best LEVEL-1 strategy (learned).

The second-order question: does a LEARNED level-2 selector beat any frozen single
level-1 strategy on UNSEEN families (transfer)? If yes, the improvement *procedure*
(strategy selection) improved and generalized — a bounded second-order result.

World: three genuinely different family structures:
  POSITIONAL   slot-1 ops drawn from one subset, slot-2 from another.
  COOCCURRENCE programs drawn from a small set of fixed pairs.
  FLAT         uniform over all ops.

NOT CONFIRMATORY. Synthetic, frozen seed, deterministic.
"""
import json
import random
import math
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
NAMES = list(OPS)


def run(p, x):
    for n in p:
        x = OPS[n](x)
    return x


def make_family(rng, ftype, n=5):
    if ftype == "positional":
        s1 = rng.sample(NAMES, n)
        s2 = rng.sample(NAMES, n)
        return ("positional", s1, s2)
    if ftype == "cooccurrence":
        pairs = [(rng.choice(NAMES), rng.choice(NAMES)) for _ in range(n)]
        return ("cooccurrence", pairs)
    return ("flat",)


def sample_task(rng, family):
    ft = family[0]
    if ft == "positional":
        _, s1, s2 = family
        a = rng.choice(s1) if rng.random() < 0.95 else rng.choice(NAMES)
        b = rng.choice(s2) if rng.random() < 0.95 else rng.choice(NAMES)
        prog = (a, b)
    elif ft == "cooccurrence":
        _, pairs = family
        prog = rng.choice(pairs)
    else:
        prog = (rng.choice(NAMES), rng.choice(NAMES))
    def f(v):
        return OPS[prog[1]](OPS[prog[0]](v))
    return prog, f


def gen_inputs(rng, n=12):
    return [tuple(rng.randint(-9, 9) for _ in range(rng.randint(4, 8))) for _ in range(n)]


# ---------------- LEVEL 1 improvers: examples -> ranking ----------------
def flat_strategy(examples):
    c = Counter()
    for (a, b), f in examples:
        c[a] += 1
        c[b] += 1
    r = [op for op, _ in c.most_common()]
    return r + [op for op in NAMES if op not in r]


def positional_strategy(examples):
    c1, c2 = Counter(), Counter()
    for (a, b), f in examples:
        c1[a] += 1
        c2[b] += 1
    r1 = [op for op, _ in c1.most_common()]
    r2 = [op for op, _ in c2.most_common()]
    r1 += [op for op in NAMES if op not in r1]
    r2 += [op for op in NAMES if op not in r2]
    return (r1, r2)


def cooc_strategy(examples):
    c = Counter()
    for (a, b), f in examples:
        c[(a, b)] += 1
    pairs = [p for p, _ in c.most_common()]
    return ("pairs", pairs)


STRATEGIES = {"flat": flat_strategy, "positional": positional_strategy, "cooc": cooc_strategy}


def solve_one(task, inputs, budget, ranking):
    _, f = task
    used = 0
    if isinstance(ranking, tuple) and ranking[0] == "pairs":
        cands = list(ranking[1])
        cands += [p for p in product(NAMES, repeat=2) if p not in set(ranking[1])]
    elif isinstance(ranking, tuple):  # positional
        r1, r2 = ranking
        p1 = {op: i for i, op in enumerate(r1)}
        p2 = {op: i for i, op in enumerate(r2)}
        cands = list(product(r1, r2))
        cands.sort(key=lambda p: (p1[p[0]] + p2[p[1]], p1[p[0]] * p2[p[1]]))
    else:
        cands = list(product(ranking, repeat=2))
    for p in cands:
        if all(run(p, x) == f(x) for x in inputs):
            return 1.0
        used += 2 * len(inputs)
        if used > budget:
            break
    return 0.0


# ---------------- features + LEVEL 2 learned selector ----------------
def features(examples):
    c1, c2, cp = Counter(), Counter(), Counter()
    for (a, b), f in examples:
        c1[a] += 1
        c2[b] += 1
        cp[(a, b)] += 1
    def entropy(c, base=15):
        t = sum(c.values()) or 1
        return -sum((v / t) * math.log(v / t + 1e-9) for v in c.values())
    return dict(e1=entropy(c1), e2=entropy(c2), ep=entropy(cp),
                pair_conc=max(cp.values()) / max(1, sum(cp.values())))


def learn_selector(meta_train, budget, seed_off):
    """Fit a simple rule: for each meta-train family, record (features, best strategy)."""
    rows = []
    for fi, fam in enumerate(meta_train):
        exs = [sample_task(random.Random(SEED + 1000 + fi), fam) for _ in range(8)]
        feats = features(exs)
        best = None
        best_score = -1
        for name, strat in STRATEGIES.items():
            rank = strat(exs)
            score = 0
            for _ in range(4):
                t = sample_task(random.Random(SEED + 2000 + fi), fam)
                inp = gen_inputs(random.Random(SEED + 3000 + fi))
                score += solve_one(t, inp, budget, rank)
            if score > best_score:
                best_score, best = score, name
        rows.append((feats, best, fam[0]))
    return rows


def selector_predict(feats, rows):
    """Nearest-neighbor (by feature distance) over learned rows."""
    best_row = None
    best_d = 1e9
    for feats2, name, _ in rows:
        d = sum((feats[k] - feats2[k]) ** 2 for k in feats)
        if d < best_d:
            best_d, best_row = d, (feats2, name)
    return best_row[1]


def eval_strategy(strategy_name, held_fams, held_set, budget):
    total = 0
    for fam_tasks in held_set:  # held_set: list of (family, [(task, inputs)])
        fam, tasks = fam_tasks
        exs = [sample_task(random.Random(SEED + 4000), fam) for _ in range(8)]
        rank = STRATEGIES[strategy_name](exs)
        for (t, inp) in tasks:
            total += solve_one(t, inp, budget, rank)
    return total / max(1, sum(len(tasks) for _, tasks in held_set))


def main():
    rng = random.Random(SEED)
    BUDGET = 1200
    N_META_TRAIN = 9   # 3 of each type
    N_HELD = 6         # 2 of each type

    types = ["positional", "cooccurrence", "flat"]
    meta_fams = [make_family(rng, types[i % 3]) for i in range(N_META_TRAIN)]
    held_fams = [make_family(rng, types[i % 3]) for i in range(N_HELD)]

    # frozen held evaluation set (identical tasks for all arms)
    held_set = []
    for fi, fam in enumerate(held_fams):
        tasks = []
        for k in range(6):
            t = sample_task(random.Random(SEED + 9000 + fi * 10 + k), fam)
            inp = gen_inputs(random.Random(SEED + 9100 + fi * 10 + k))
            tasks.append((t, inp))
        held_set.append((fam, tasks))

    rows = learn_selector(meta_fams, BUDGET, SEED)

    # arms
    results = {}
    for name in STRATEGIES:
        results[f"LEVEL1_{name}"] = dict(held=eval_strategy(name, held_fams, held_set, BUDGET))

    # level-2 learned selector
    def meta_eval(held_fams, held_set, budget):
        total = 0
        n = 0
        for fam_tasks in held_set:
            fam, tasks = fam_tasks
            exs = [sample_task(random.Random(SEED + 4000), fam) for _ in range(8)]
            chosen = selector_predict(features(exs), rows)
            rank = STRATEGIES[chosen](exs)
            for (t, inp) in tasks:
                total += solve_one(t, inp, budget, rank)
                n += 1
        return total / max(1, n)

    results["LEVEL2_SELECTOR"] = dict(held=meta_eval(held_fams, held_set, BUDGET))

    # equivalent-edits: oracle selector that uses the TRUE family type
    def oracle_eval(held_fams, held_set, budget):
        total = n = 0
        for fam_tasks in held_set:
            fam, tasks = fam_tasks
            exs = [sample_task(random.Random(SEED + 4000), fam) for _ in range(8)]
            ft = fam[0]
            chosen = {"positional": "positional", "cooccurrence": "cooc", "flat": "flat"}[ft]
            rank = STRATEGIES[chosen](exs)
            for (t, inp) in tasks:
                total += solve_one(t, inp, budget, rank)
                n += 1
        return total / max(1, n)

    results["ORACLE"] = dict(held=oracle_eval(held_fams, held_set, BUDGET))

    json.dump(dict(seed=SEED, budget=BUDGET, n_meta=N_META_TRAIN, n_held=N_HELD,
                   meta_learned=[(r[2], r[1]) for r in rows], arms=results),
              open("ksr163_meta_improver_results.json", "w"), indent=1)

    print("=== KSR-163 meta-learning improver (levels 0/1/2) ===")
    print("meta-train (type -> learned best strategy):")
    for r in rows:
        print(f"  {r[2]:14s} -> {r[1]}")
    print("arms (held solve rate on unseen families):")
    for k, v in results.items():
        print(f"  {k:20s} held_solve={v['held']:.4f}")
    best_l1 = max(results[f"LEVEL1_{n}"]["held"] for n in STRATEGIES)
    print(f"\nLEVEL2 selector - best frozen LEVEL1 = {results['LEVEL2_SELECTOR']['held'] - best_l1:+.4f}")
    print(f"LEVEL2 selector - ORACLE = {results['LEVEL2_SELECTOR']['held'] - results['ORACLE']['held']:+.4f}")
    print("wrote ksr163_meta_improver_results.json")


if __name__ == "__main__":
    main()
