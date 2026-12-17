#!/usr/bin/env python3
"""KSR-146 Phase 1/3: independent stdlib-only re-scoring of SELFMOD-1 from raw rows.

Reproduces the per-arm solve rate, cap rate, total search ops, and the Outcome-A
two-way bootstrap contrasts directly from heldout.jsonl (no CAIN imports, no
scipy/numpy). Also recovers Outcome B (machinery curve) from arms_meta.json.

Usage: python3 -I reproduce_selmod1.py <heldout.jsonl> <arms_meta.json>
"""
from __future__ import annotations
import json
import sys
import math
import random
import collections

BOOTSTRAP_SEED = 20261217
BOOTSTRAP_RESAMPLES = 10000
ALPHA = 0.05


def load_rows(path):
    rows = []
    with open(path) as f:
        for line in f:
            line = line.strip()
            if line:
                rows.append(json.loads(line))
    return rows


def per_arm(rows):
    arms = collections.defaultdict(lambda: dict(solved=0, cells=0, ops=0, cap=0))
    for r in rows:
        a = r["arm"]
        arms[a]["cells"] += 1
        arms[a]["ops"] += r["ops"]
        if r["solved"]:
            arms[a]["solved"] += 1
        if r.get("status") == "budget":
            arms[a]["cap"] += 1
    out = {}
    for a, v in arms.items():
        n = v["cells"]
        out[a] = dict(
            solve=round(v["solved"] / n, 4),
            cap_rate=round(v["cap"] / n, 4),
            total_ops=v["ops"],
        )
    return out


def bootstrap_diff(rows, arm_a, arm_b):
    """Two-way bootstrap over (seed, task) cells. Returns (estimate, lower95, p_le0)."""
    # build cell map: (seed, task) -> solved bool per arm
    cells = collections.defaultdict(dict)
    for r in rows:
        cells[(r["seed"], r["task"])][r["arm"]] = 1 if r["solved"] else 0
    keys = list(cells.keys())
    rng = random.Random(BOOTSTRAP_SEED)
    diffs = []
    for _ in range(BOOTSTRAP_RESAMPLES):
        idx = [rng.randrange(len(keys)) for _ in keys]
        pa = sum(cells[keys[i]].get(arm_a, 0) for i in idx) / len(idx)
        pb = sum(cells[keys[i]].get(arm_b, 0) for i in idx) / len(idx)
        diffs.append(pa - pb)
    diffs.sort()
    est = sum(cells[k].get(arm_a, 0) for k in keys) / len(keys) - \
        sum(cells[k].get(arm_b, 0) for k in keys) / len(keys)
    lower = diffs[int(BOOTSTRAP_RESAMPLES * ALPHA)]
    p_le0 = sum(1 for d in diffs if d <= 0) / BOOTSTRAP_RESAMPLES
    return round(est, 4), round(lower, 4), round(p_le0, 4)


def outcome_b(meta_path):
    meta = json.load(open(meta_path))
    arms = meta.get("arms", {})
    sm = arms.get("SELF_MOD", {})
    # Scorer bug repro: scorer reads meta.arms.SELF_MOD.meta.records (absent)
    buggy_read = sm.get("meta", {}).get("records")
    # Correct location: meta.arms.SELF_MOD.records
    records = sm.get("records")
    return dict(
        buggy_read_present=(buggy_read is not None),
        records_present=(records is not None),
        meta_ops_selfmod=meta.get("meta_ops_selfmod"),
        accepted_edits=sm.get("accepted_edits"),
        chain=[(r.get("parent_test_solved"), r.get("child_test_solved"),
                r.get("accepted")) for r in (records or [])],
    )


def main():
    heldout, meta = sys.argv[1], sys.argv[2]
    rows = load_rows(heldout)
    print("rows:", len(rows))
    # integrity: grid completeness
    arms = {r["arm"] for r in rows}
    cells = collections.Counter((r["arm"], r["seed"], r["task"]) for r in rows)
    dupes = sum(1 for c, n in cells.items() if n > 1)
    missing = any(1 for r in rows if r.get("solved") is None)
    print("arms:", sorted(arms))
    print("duplicate cells:", dupes, "| missing solved:", missing)
    print("\n=== per-arm aggregates (re-derived) ===")
    pa = per_arm(rows)
    for a in sorted(pa):
        print(f"  {a:14s} solve={pa[a]['solve']:.4f} cap={pa[a]['cap_rate']:.4f} ops={pa[a]['total_ops']}")
    print("\n=== Outcome A contrasts (two-way bootstrap, seed", BOOTSTRAP_SEED, ") ===")
    controls = ["FROZEN", "EXTRA_SEARCH", "RANDOM_EDIT", "SHUFFLED", "MEMORY_ONLY", "HAND", "BEST_STATIC"]
    for c in controls:
        est, lo, p = bootstrap_diff(rows, "SELF_MOD", c)
        print(f"  SELF_MOD-{c:14s} est={est:+.4f} lower95={lo:+.4f} p(<=0)={p}")
    print("\n=== Outcome B (machinery) ===")
    ob = outcome_b(meta)
    print("  scorer-bug read (meta.records) present:", ob["buggy_read_present"])
    print("  correct read (records) present:", ob["records_present"])
    print("  meta_ops_selfmod:", ob["meta_ops_selfmod"])
    print("  accepted_edits:", ob["accepted_edits"])
    print("  parent->child chain:", ob["chain"])


if __name__ == "__main__":
    main()
