#!/usr/bin/env python3
"""Offline verifier for the published KSR-143R folder (research/KSR-143R). Standard library only;
imports no CAIN code and needs no network.

It checks, and exits non-zero on any failure:
  1. every file against SHA256SUMS.txt;
  2. each freeze record binds its preregistration (SHA-256);
  3. the original code files match the hashes pinned in the preregistrations;
  4. the regenerated rows cover exactly the preregistered seeds and arms;
  5. every mean, paired contrast, decision, hypothesis and verdict in the ORIGINAL 8 Dec 2026
     reports is recomputed from the REGENERATED rows (tolerance 1e-9).
The statistics below are copied unchanged from the original verify_ksr143r_offline.py.
Usage: python3 -I verify_ksr143r_public.py [FOLDER]
"""
from __future__ import annotations

import hashlib
import json
import math
import sys
from pathlib import Path

ALPHA, POWER = 0.05, 0.80
SESOI = 0.05
fails, passes = [], []


def check(name, ok):
    (passes if ok else fails).append(name)


def sha(b):
    return hashlib.sha256(b).hexdigest()


def canon(o):
    return json.dumps(o, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()


def merkle(hs):
    l = sorted(hs)
    while len(l) > 1:
        if len(l) % 2:
            l.append(l[-1])
        l = [sha((l[i] + l[i + 1]).encode()) for i in range(0, len(l), 2)]
    return l[0] if l else sha(b"")


def _betacf(a, b, x):
    qab, qap, qam, c, d = a + b, a + 1.0, a - 1.0, 1.0, 1.0 - (a + b) * x / (a + 1.0)
    d = 1.0 / (d if abs(d) > 1e-300 else 1e-300)
    h = d
    for m in range(1, 201):
        m2 = 2 * m
        for aa in (m * (b - m) * x / ((qam + m2) * (a + m2)), -(a + m) * (qab + m) * x / ((a + m2) * (qap + m2))):
            d = 1.0 + aa * d
            d = 1.0 / (d if abs(d) > 1e-300 else 1e-300)
            c = 1.0 + aa / c
            c = c if abs(c) > 1e-300 else 1e-300
            h *= d * c
        if abs(d * c - 1.0) < 3e-12:
            break
    return h


def _betai(a, b, x):
    if x <= 0:
        return 0.0
    if x >= 1:
        return 1.0
    front = math.exp(math.lgamma(a + b) - math.lgamma(a) - math.lgamma(b) + a * math.log(x) + b * math.log(1 - x))
    return front * _betacf(a, b, x) / a if x < (a + 1) / (a + b + 2) else 1 - front * _betacf(b, a, 1 - x) / b


def t_cdf(t, df):
    p = 0.5 * _betai(df / 2.0, 0.5, df / (df + t * t))
    return 1 - p if t > 0 else p


def t_ppf(q, df):
    lo, hi = -1e4, 1e4
    for _ in range(120):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if t_cdf(mid, df) < q else (lo, mid)
    return (lo + hi) / 2


def paired(xs, ys):
    n = len(xs)
    d = [a - b for a, b in zip(xs, ys)]
    m = sum(d) / n
    sd = math.sqrt(sum((x - m) ** 2 for x in d) / (n - 1)) if n > 1 else 0.0
    se, df = sd / math.sqrt(n), n - 1
    p = 2 * (1 - t_cdf(abs(m / se), df)) if se > 0 else (1.0 if m == 0 else 0.0)
    mde = (t_ppf(0.975, df) + t_ppf(POWER, df)) * se
    return {"mean_diff": m, "sd_diff": sd, "p": p, "mde80": mde}


def classify(s, sesoi):
    p, d, mde, sd = s["p"], s["mean_diff"], s["mde80"], s["sd_diff"]
    if sd == 0 and d == 0:
        return "IDENTICAL_BY_CONSTRUCTION"
    if p < ALPHA and d >= sesoi:
        return "CONFIRMED"
    if p < ALPHA and d <= -sesoi:
        return "NEGATIVE"
    if p < ALPHA:
        return "SIGNIFICANT_BELOW_SESOI"
    return "INFORMATIVE_NULL" if mde <= sesoi else "UNDERPOWERED"



def contrast(xs, ys):
    s = paired(xs, ys); s["decision"] = classify(s, SESOI); return s


def sha(b):
    return hashlib.sha256(b).hexdigest()


def main(b: Path) -> int:
    fails, passes = [], []

    def check(name, ok):
        (passes if ok else fails).append(name)

    # 1. checksum list
    listed = {}
    for line in (b / "SHA256SUMS.txt").read_text().splitlines():
        h, f = line.split(None, 1)
        listed[f.lstrip("*").strip()] = h
    for f, h in listed.items():
        p = b / f
        check(f"sha256 {f}", p.is_file() and sha(p.read_bytes()) == h)
    actual = {p.relative_to(b).as_posix() for p in b.rglob("*") if p.is_file()} - {"SHA256SUMS.txt"}
    extra = sorted(actual - set(listed))
    check(f"no unlisted files {extra[:5]}", not extra)
    R = b / "record"
    # 2. freeze binding
    pre = json.loads((R / "KSR143R_PREREGISTRATION.json").read_text())
    pre2 = json.loads((R / "KSR143R_PHASE2B_PREREGISTRATION.json").read_text())
    for p, frz in (("KSR143R_PREREGISTRATION.json", "KSR143R_FREEZE.json"),
                   ("KSR143R_PHASE2B_PREREGISTRATION.json", "KSR143R_PHASE2B_FREEZE.json")):
        check(f"freeze binds {p}", json.loads((R / frz).read_text())["prereg_sha256"] == sha((R / p).read_bytes()))
    # 3. code pinned by the preregistrations (phase-2 analyze.py hash differs by design: deviation D2)
    code = b / "code"
    check("run.py pinned (phase 2)", sha((code / "cain/ksr143r/run.py").read_bytes()) == pre["engine_sha256"]["cain/ksr143r/run.py"])
    check("run2b.py pinned (phase 2b)", sha((code / "cain/ksr143r/run2b.py").read_bytes()) == pre2["engine_sha256"]["cain/ksr143r/run2b.py"])
    check("analyze.py pinned (phase 2b)", sha((code / "cain/ksr143r/analyze.py").read_bytes()) == pre2["engine_sha256"]["cain/ksr143r/analyze.py"])
    # 4. rows
    def units(d):
        return [json.loads(p.read_text()) for p in sorted((b / "regenerated_rows" / d).glob("seed_*.json"))]
    UB, U2 = units("expB"), units("expB2")
    if not UB or not U2:
        print(f"[FAIL] rows missing: expB={len(UB)} expB2={len(U2)} seed files")
        print("SUMMARY: 1 CHECK(S) FAILED")
        return 1
    check("B seeds = prereg", [u["seed"] for u in UB] == pre["experiment_B"]["seeds"])
    check("2b seeds = prereg", [u["seed"] for u in U2] == pre2["seeds"])
    check("B arms", all(set(u["arms"]) == {"FULL_RECURSIVE_META", "FROZEN_META", "FROZEN_META_2X", "HUMAN_DESIGNED_META"} for u in UB))
    check("2b arms", all(set(u["arms"]) == set(pre2["arms"]) for u in U2))
    check("budget multipliers", all(u["arms"]["FROZEN_META_2X"]["budget_multiplier"] == 2 for u in UB)
          and all(u["arms"]["FROZEN_META_3X"]["budget_multiplier"] == 3 and u["arms"]["FROZEN_META_4X"]["budget_multiplier"] == 4 for u in U2))
    # 5. recompute the original reports
    rep = json.loads((R / "KSR143R_REPORT.json").read_text())
    rep2 = json.loads((R / "KSR143R_PHASE2B_REPORT.json").read_text())
    m = lambda U, arm, k: [u["arms"][arm]["summary"][k] for u in U]  # noqa: E731
    mean = lambda x: sum(x) / len(x)  # noqa: E731
    close = lambda a, c: abs(a - c) < 1e-9  # noqa: E731
    for arm, mv in rep["B"]["means"].items():
        check(f"B mean {arm}", all(close(mv[k], mean(m(UB, arm, k))) for k in mv))
    S = "final_all_solve_rate"
    BC = {"B1_full_vs_frozen": contrast(m(UB, "FULL_RECURSIVE_META", S), m(UB, "FROZEN_META", S)),
          "B2_full_vs_frozen_2x": contrast(m(UB, "FULL_RECURSIVE_META", S), m(UB, "FROZEN_META_2X", S)),
          "B3_human_vs_full": contrast(m(UB, "HUMAN_DESIGNED_META", S), m(UB, "FULL_RECURSIVE_META", S)),
          "B4_transfer_full_vs_frozen_2x": contrast(m(UB, "FULL_RECURSIVE_META", "transfer_dynamic_rate"), m(UB, "FROZEN_META_2X", "transfer_dynamic_rate"))}
    for k, c in BC.items():
        o = rep["B"][k]
        check(f"B {k}", close(o["mean_diff"], c["mean_diff"]) and close(o["sd_diff"], c["sd_diff"]) and o["decision"] == c["decision"])
    ratio = mean(m(UB, "FROZEN_META_2X", "eval_ops_total")) / mean(m(UB, "FULL_RECURSIVE_META", "eval_ops_total"))
    check("B compute ratio", close(rep["B"]["compute_ratio_2x_over_full"], ratio))
    HB = {"B1_reproduces_81R_P1": BC["B1_full_vs_frozen"]["decision"] == "CONFIRMED",
          "B2_second_order_beats_equal_compute": BC["B2_full_vs_frozen_2x"]["decision"] == "CONFIRMED",
          "B2_compute_matched_within_15pct": 0.85 <= ratio <= 1.15,
          "B3_human_design_beats_recursive": BC["B3_human_vs_full"]["decision"] == "CONFIRMED"}
    check("B hypotheses", HB == rep["B"]["hypotheses"])
    for arm, mv in rep2["means"].items():
        check(f"2b mean {arm}", all(close(mv[k], mean(m(U2, arm, k))) for k in mv))
    full = mean(m(U2, "FULL_RECURSIVE_META", "eval_ops_total"))
    out2 = {}
    for a in ("FROZEN_META_3X", "FROZEN_META_4X"):
        for suffix, key in (("", S), ("_transfer", "transfer_dynamic_rate")):
            c = contrast(m(U2, "FULL_RECURSIVE_META", key), m(U2, a, key))
            o = rep2[f"FULL_vs_{a}{suffix}"]
            check(f"2b FULL_vs_{a}{suffix}", close(o["mean_diff"], c["mean_diff"]) and close(o["sd_diff"], c["sd_diff"])
                  and close(o["p"], c["p"]) and o["decision"] == c["decision"])
            out2[f"FULL_vs_{a}{suffix}"] = c
        r = mean(m(U2, a, "eval_ops_total")) / full
        check(f"2b ops ratio {a}", close(rep2[f"ops_ratio_{a}"], r))
        out2[f"ops_ratio_{a}"] = r
    elig = [a for a in ("FROZEN_META_3X", "FROZEN_META_4X") if out2[f"ops_ratio_{a}"] >= 1.0]
    d2 = out2[f"FULL_vs_{elig[0]}"]["decision"] if elig else None
    v2 = ("SECOND_ORDER_GAIN_AT_EQUAL_OR_GREATER_CONTROL_COMPUTE" if d2 == "CONFIRMED" else
          ("NO_CONTROL_REACHED_FULL_COMPUTE" if not elig else "NO_SECOND_ORDER_GAIN_AT_EQUAL_COMPUTE"))
    check("2b control used", rep2["control_used"] == (elig[0] if elig else None))
    check("2b verdict", rep2["verdict"] == v2 and rep["phase2b_verdict"] == v2)
    for p in passes:
        print(f"[PASS] {p}")
    for f in fails:
        print(f"[FAIL] {f}")
    key = out2.get("FULL_vs_FROZEN_META_3X", {})
    print(json.dumps({"passed": len(passes), "failed": len(fails), "phase2b_verdict": v2,
                      "FULL_minus_FROZEN_META_3X": key.get("mean_diff"), "ops_ratio_3X": out2.get("ops_ratio_FROZEN_META_3X")}, indent=1))
    print("SUMMARY:", "ALL CHECKS PASSED" if not fails else f"{len(fails)} CHECK(S) FAILED")
    return 1 if fails else 0


if __name__ == "__main__":
    try:
        rc = main(Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent)
    except Exception as exc:  # malformed or missing input is a failure, never a pass
        print(f"[FAIL] could not verify: {type(exc).__name__}: {exc}")
        print("SUMMARY: VERIFICATION FAILED")
        rc = 1
    raise SystemExit(rc)
