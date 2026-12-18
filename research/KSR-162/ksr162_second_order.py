#!/usr/bin/env python3
"""KSR-162 — second-order RSI: an improver whose PROCEDURE is improvable.

Diagnosis carried over from KSR-154/155 (see KSR162_DIAGNOSIS.md): the prior
architectures plateau because the improver's state is a commutative frequency
Counter (accumulating data in N generations == doing it once) and the
self-modification space is a fixed config set. There is no *procedural* choice.

This experiment gives the improver a real procedural choice: FLAT vs POSITIONAL
ranking. Task families have positional structure (the op distribution in slot 1
differs from slot 2). A FLAT improver conflates the two and is suboptimal; a
POSITIONAL improver separates them. The question is whether a meta-learning
improver can DISCOVER the better procedure, and whether that is self-caused and
transfers to unseen families.

Primary outcome (improver-level): average held-out solve across UNSEEN families,
not a single solver's score.

NOT CONFIRMATORY. Synthetic, frozen seed, deterministic.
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
NAMES = list(OPS)


def run(p, x):
    for n in p:
        x = OPS[n](x)
    return x


def make_family(rng, n_pos=5):
    """A family = two op subsets: the ops likely in slot 1 and in slot 2."""
    s1 = rng.sample(NAMES, n_pos)
    s2 = rng.sample(NAMES, n_pos)
    return s1, s2


def sample_task(rng, family, n_in_family=0.95):
    s1, s2 = family
    a = rng.choice(s1) if rng.random() < n_in_family else rng.choice(NAMES)
    b = rng.choice(s2) if rng.random() < n_in_family else rng.choice(NAMES)
    def f(v):
        return OPS[b](OPS[a](v))
    return (a, b), f


def gen_inputs(rng, n=12):
    return [tuple(rng.randint(-9, 9) for _ in range(rng.randint(4, 8))) for _ in range(n)]


# ---- improvers: produce a solver strategy (flat ranking or positional rankings) ----
def flat_improver(examples):
    """FLAT: count op frequency over both slots combined."""
    from collections import Counter
    c = Counter()
    for (a, b), f in examples:
        c[a] += 1
        c[b] += 1
    rank = [op for op, _ in c.most_common()]
    return rank + [op for op in NAMES if op not in rank]


def positional_improver(examples):
    """POSITIONAL: separate frequency for slot 1 and slot 2."""
    from collections import Counter
    c1, c2 = Counter(), Counter()
    for (a, b), f in examples:
        c1[a] += 1
        c2[b] += 1
    r1 = [op for op, _ in c1.most_common()]
    r2 = [op for op, _ in c2.most_common()]
    r1 += [op for op in NAMES if op not in r1]
    r2 += [op for op in NAMES if op not in r2]
    return r1, r2


def meta_improver(examples, val_tasks, budget, seed_off):
    """META: choose flat vs positional by evaluating each on held-out validation tasks."""
    flat = flat_improver(examples)
    pos = positional_improver(examples)
    f_score = p_score = 0
    for i, t in enumerate(val_tasks):
        inp = gen_inputs(random.Random(seed_off + i))
        f_score += solve_one(t, inp, budget, flat, None)
        p_score += solve_one(t, inp, budget, pos, None)
    return ("positional", pos) if p_score >= f_score else ("flat", flat)


def solve_one(task, inputs, budget, ranking, _):
    """Return 1.0 if a candidate fully matches all inputs within budget, else 0.0."""
    _, f = task
    used = 0
    if isinstance(ranking, tuple):  # positional (r1, r2): try likely (a,b) first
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


def eval_ranking(ranking, held_set, budget):
    """Average held-out solve of a fixed ranking on a FROZEN held evaluation set."""
    total_ok = total_inp = 0
    for (t, inp) in held_set:
        total_ok += solve_one(t, inp, budget, ranking, None)
        total_inp += len(inp)
    return total_ok / max(1, total_inp)


def build_held_set(rng, held_fams, per_fam=6, seed_off=SEED + 9999):
    held = []
    for fi, fam in enumerate(held_fams):
        for k in range(per_fam):
            t = sample_task(rng, fam)
            inp = gen_inputs(random.Random(seed_off + fi * per_fam + k))
            held.append((t, inp))
    return held


def main():
    rng = random.Random(SEED)
    N_FAM = 12
    N_HELD = 6
    BUDGET = 2000

    fams = [make_family(rng) for _ in range(N_FAM)]
    train_fams = fams[:N_FAM - N_HELD]
    held_fams = fams[N_FAM - N_HELD:]

    train_examples = []
    for fam in train_fams:
        for _ in range(8):
            train_examples.append(sample_task(rng, fam))

    flat_rank = flat_improver(train_examples)
    pos_rank = positional_improver(train_examples)

    # frozen held-out evaluation set: identical tasks + inputs for every arm
    held_set = build_held_set(rng, held_fams)

    val_tasks = [sample_task(rng, fams[0]) for _ in range(6)]
    chosen, meta_rank = meta_improver(train_examples, val_tasks, BUDGET, SEED + 100)

    rnd = NAMES[:]
    random.Random(SEED + 5).shuffle(rnd)

    results = {
        "FROZEN_FLAT": dict(held=eval_ranking(flat_rank, held_set, BUDGET)),
        "RICH_POSITIONAL": dict(held=eval_ranking(pos_rank, held_set, BUDGET)),
        "EQUIVALENT_POSITIONAL": dict(held=eval_ranking(pos_rank, held_set, BUDGET)),
        "META": dict(held=eval_ranking(meta_rank, held_set, BUDGET), chosen=chosen),
        "RANDOM": dict(held=eval_ranking(rnd, held_set, BUDGET)),
        "EXTRA_SEARCH": dict(held=eval_ranking(flat_rank, held_set, BUDGET * 2)),
    }

    json.dump(dict(seed=SEED, n_families=N_FAM, n_held=N_HELD, budget=BUDGET, meta_chose=chosen,
                   arms=results), open("ksr162_second_order_results.json", "w"), indent=1)

    print("=== KSR-162 second-order (improver-level outcome) ===")
    for k, v in results.items():
        extra = f"  (chose {v.get('chosen')})" if 'chosen' in v else ""
        print(f"  {k:20s} held_solve={v['held']:.4f}{extra}")
    print(f"\nrich positional - frozen flat = {results['RICH_POSITIONAL']['held'] - results['FROZEN_FLAT']['held']:+.4f}")
    print(f"meta - equivalent positional = {results['META']['held'] - results['EQUIVALENT_POSITIONAL']['held']:+.4f}")
    print("wrote ksr162_second_order_results.json")


if __name__ == "__main__":
    main()
