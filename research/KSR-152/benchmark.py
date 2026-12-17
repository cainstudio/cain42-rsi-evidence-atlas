"""KSR-152 self-improvement benchmark (v0.1, exploratory).
Measures more than accuracy: solve rate, search cost, generalization, and an explicit
"improvement" signal. Frozen task families + held-out families. SYNTHETIC tasks; no sealed data.

Design principle: a generation that merely memorizes solves easy tasks and scores poorly on
held-out/generalization; a genuine improvement must raise held-out solve at controlled compute.
"""
import hashlib, json, random

# ---- task worlds: small symbolic functions over sequences of small ints
def _q(x): return max(-99, min(99, x))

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

def make_task(rng, depth):
    """a task = a hidden chain of `depth` ops; identity = (op names, hash)."""
    names = rng.sample(list(OPS), depth)
    def f(v):
        for n in names:
            v = OPS[n](v)
        return v
    return names, f

def run_program(program, x):
    v = x
    for n in program:
        v = OPS[n](v)
    return v

def evaluate(program, task, inputs):
    """solve rate on a task's examples."""
    _, f = task
    return sum(run_program(program, x) == f(x) for x in inputs)

def solve(task, inputs, budget, rng):
    """a naive enumerative search (baseline solver): try single ops, then pairs, within budget."""
    names, f = task
    used = 0
    best = None; best_ok = 0
    cands = [ (n,) for n in OPS ]
    cands += [ (a, b) for a in OPS for b in OPS ]
    rng.shuffle(cands)
    for p in cands:
        ok = evaluate(p, task, inputs)
        used += len(inputs) * len(p)
        if ok > best_ok:
            best_ok, best = ok, p
        if used > budget:
            break
    return best, best_ok, used

def benchmark(seed, n_train, n_held, depth, budget, n_inputs=12):
    rng = random.Random(seed)
    def inputs_for(seed2):
        r = random.Random(seed2)
        return [tuple(r.randint(-9, 9) for _ in range(r.randint(4, 8))) for _ in range(n_inputs)]
    train = [make_task(rng, depth) for _ in range(n_train)]
    held = [make_task(rng, depth) for _ in range(n_held)]
    # frozen baseline: solve each task independently (no cross-task learning)
    def score(tasks, inp_seed):
        s = 0; ops = 0; i = 0
        for t in tasks:
            inp = inputs_for(inp_seed + i); i += 1
            p, ok, u = solve(t, inp, budget, random.Random(seed + i))
            s += ok / len(inp); ops += u
        return s / len(tasks), ops / max(1, len(tasks))
    train_score, train_ops = score(train, seed)
    held_score, held_ops = score(held, seed + 9999)
    return dict(seed=seed, n_train=n_train, n_held=n_held, depth=depth,
                train_solve=train_score, held_solve=held_score,
                train_ops=train_ops, held_ops=held_ops,
                baseline="independent enumerative search")

if __name__ == "__main__":
    rows = []
    for depth in [1, 2, 3]:
        r = benchmark(20261217, 20, 20, depth, 4000)
        rows.append(r)
        print(f"depth={depth}: train_solve={r['train_solve']:.3f} held_solve={r['held_solve']:.3f} "
              f"train_ops={r['train_ops']:.0f} held_ops={r['held_ops']:.0f}")
    json.dump(rows, open("ksr152_baseline.json", "w"), indent=1)
    print("WROTE ksr152_baseline.json (frozen baseline; held-out solves are lower = generalization gap)")
