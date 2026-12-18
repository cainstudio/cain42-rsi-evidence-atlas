#!/usr/bin/env python3
"""KSR-164 — open-ended invention, blinded I/O-only learning.

Two reconstructions demanded by PROJECT REBIRTH:

1. NO ANSWER ADVANTAGE. The improver receives ONLY raw input/output pairs (no hidden
   program labels). It infers op/pair statistics by testing candidate programs against
   the observed I/O. This removes the KSR-152/162/163 solution leak.

2. OPEN-ENDED INVENTION SPACE. The search strategy is a REAL-VALUED weight vector over
   four feature primitives (flat frequency, slot-1 frequency, slot-2 frequency, pair
   frequency). The invention engine searches this continuous space (random search +
   hill-climb), discovering weight combinations that are NOT in any fixed list.

Question: does a genuinely open-ended, I/O-only improver discover a strategy that beats
the fixed baselines — i.e. is there improver headroom once the answer advantage is removed?

NOT CONFIRMATORY. Synthetic, frozen seed, deterministic.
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
NAMES = list(OPS)
WEIGHTS = {"rev": 5, "sort": 3, "neg": 4, "add1": 6, "sub1": 6, "dbl": 5, "half": 2,
           "cum": 4, "diff": 3, "even": 2, "pos": 2, "uniq": 3, "rot": 2, "mod5": 2, "sq": 3}
_WK, _WV = list(WEIGHTS.keys()), list(WEIGHTS.values())


def run(p, x):
    for n in p:
        x = OPS[n](x)
    return x


def make_task(rng):
    prog = tuple(rng.choices(_WK, weights=_WV, k=2))
    def f(v):
        return OPS[prog[1]](OPS[prog[0]](v))
    return prog, f


def gen_inputs(rng, n=12):
    return [tuple(rng.randint(-9, 9) for _ in range(rng.randint(4, 8))) for _ in range(n)]


# ---- I/O-only feature extraction: infer op/pair statistics from raw examples ----
def infer_features(io_examples):
    """io_examples: list of (input, output). No hidden program labels. For each example,
    test single ops and pairs; count matches -> feature frequencies."""
    flat = Counter()
    pos1 = Counter()
    pos2 = Counter()
    pair = Counter()
    for x, y in io_examples:
        for a in NAMES:
            if run((a,), x) == y:
                flat[a] += 1
                pos1[a] += 1
        for a in NAMES:
            for b in NAMES:
                if run((a, b), x) == y:
                    flat[a] += 1
                    flat[b] += 1
                    pos1[a] += 1
                    pos2[b] += 1
                    pair[(a, b)] += 1
    return flat, pos1, pos2, pair


def strategy_score(p, w, feats):
    """Score a candidate program (a,b) under weight vector w and features."""
    flat, pos1, pos2, pair = feats
    a, b = p
    return (w[0] * flat[a] + w[1] * flat[b] +
            w[2] * pos1[a] + w[3] * pos2[b] + w[4] * pair[(a, b)])


def candidate_order(w, feats):
    allcands = list(product(NAMES, repeat=2))
    allcands.sort(key=lambda p: -strategy_score(p, w, feats))
    return allcands


def solve_with_order(io_examples, budget, order):
    solved = total = 0
    for x, y in io_examples:
        used = 0
        found = False
        total += 1
        for p in order:
            if run(p, x) == y:
                found = True
                break
            used += 2
            if used > budget:
                break
        solved += found
    return solved / max(1, total)


def eval_weights(w, feats, val_ios, budget):
    order = candidate_order(w, feats)
    return solve_with_order(val_ios, budget, order)


def main():
    rng = random.Random(SEED)
    BUDGET = 120
    N_TRAIN = 40
    N_VAL = 30
    N_HELD = 60

    def ios(n, seed):
        out = []
        for i in range(n):
            _, f = make_task(random.Random(seed + i))
            inp = gen_inputs(random.Random(seed + 1000 + i))
            for x in inp:
                out.append((x, f(x)))
        return out

    train_ios = ios(N_TRAIN, SEED)
    val_ios = ios(N_VAL, SEED + 5000)
    held_ios = ios(N_HELD, SEED + 9999)
    feats = infer_features(train_ios)

    # fixed baselines (weight vectors corresponding to known strategies)
    baselines = {
        "flat":     [1, 1, 0, 0, 0],
        "positional": [0, 0, 1, 1, 0],
        "pair":     [0, 0, 0, 0, 1],
    }

    # OPEN-ENDED invention: random search over the 5-dim weight space
    best_w = None
    best_score = -1
    for i in range(80):
        w = [random.Random(SEED + 7000 + i).random() for _ in range(5)]
        s = eval_weights(w, feats, val_ios, BUDGET)
        if s > best_score:
            best_score, best_w = s, w

    results = {}
    for name, w in baselines.items():
        order = candidate_order(w, feats)
        results[name] = dict(held=solve_with_order(held_ios, BUDGET, order))

    results["INVENTED"] = dict(held=solve_with_order(held_ios, BUDGET,
                                                     candidate_order(best_w, feats)),
                               weights=[round(x, 3) for x in best_w])

    json.dump(dict(seed=SEED, budget=BUDGET, n_train=N_TRAIN, n_val=N_VAL, n_held=N_HELD,
                   invented_weights=[round(x, 3) for x in best_w], arms=results),
              open("ksr164_open_ended_results.json", "w"), indent=1)

    print("=== KSR-164 open-ended invention, I/O-only learning ===")
    for k, v in results.items():
        w = f"  w={v.get('weights')}" if 'weights' in v else ""
        print(f"  {k:12s} held_solve={v['held']:.4f}{w}")
    best_fixed = max(results[n]["held"] for n in baselines)
    print(f"\nINVENTED - best fixed = {results['INVENTED']['held'] - best_fixed:+.4f}")
    print("wrote ksr164_open_ended_results.json")


if __name__ == "__main__":
    main()
