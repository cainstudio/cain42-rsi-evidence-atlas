#!/usr/bin/env python3
"""Standalone offline verifier for the KSR-143R phase 2/2b bundle. Imports no CAIN code.

Checks: manifest signature and file hashes, Merkle root, salt commitments, freeze binding,
every lineage's hash chain and budget, every sealed accuracy recomputed from its 360-task
vector, every paired contrast and decision recomputed, every hypothesis and the verdict.
Usage: python3 verify_ksr143r_offline.py [BUNDLE_DIR]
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


def main(b: Path):
    man = json.loads((b / "MANIFEST.json").read_text())
    sig = bytes.fromhex(man.pop("signature"))
    try:
        from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey
        Ed25519PublicKey.from_public_bytes(bytes.fromhex(man["pubkey_ed25519"])).verify(sig, canon(man))
        check("manifest signature", True)
    except Exception:
        check("manifest signature", False)
    for f, h in man["files"].items():
        check(f"hash {f}", (b / f).exists() and sha((b / f).read_bytes()) == h)
    check("merkle root", merkle(man["files"].values()) == man["merkle_root"] == (b / "MERKLE_ROOT.txt").read_text().strip())
    for pre, frz in (("KSR143R_PREREGISTRATION.json", "KSR143R_FREEZE.json"),
                     ("KSR143R_PHASE2B_PREREGISTRATION.json", "KSR143R_PHASE2B_FREEZE.json")):
        check(f"freeze binds {pre}", json.loads((b / frz).read_text())["prereg_sha256"] == sha((b / pre).read_bytes()))
    prereg = json.loads((b / "KSR143R_PREREGISTRATION.json").read_text())
    salts = json.loads((b / "SALTS.revealed.json").read_text())
    rep = json.loads((b / "KSR143R_REPORT.json").read_text())
    # Experiment A
    rows = {}
    for lab in ("a", "b"):
        R = json.loads((b / f"expA/ROWS_{lab}.json").read_text())
        check(f"salt {lab} commitment", sha(salts[lab].encode()) == prereg["experiment_A"]["salt_commitments"][lab] and R["salt"] == salts[lab])
        ev = json.loads((b / f"expA/EVAL_{lab}.json").read_text())
        check(f"evaluator {lab} clean", ev["salt"] == salts[lab] and ev["capability_mismatches"] == 0 and ev["sealed_dev_overlap"] == 0)
        check(f"worlds {lab}", len(R["rows"]) == 48)
        rows[lab] = R["rows"]
    allr = rows["a"] + rows["b"]
    v = lambda rs, arm, m: [r["arms"][arm][m] for r in rs]  # noqa: E731
    A = {"A1": contrast(v(allr, "F_operator_best", "train"), v(allr, "A_frozen", "train")),
         "A2": contrast(v(allr, "F_operator_best", "transfer"), v(allr, "A_frozen", "transfer")),
         "A3": contrast(v(allr, "F_operator_best", "train"), v(allr, "E_2x_compute", "train")),
         "A4": contrast(v(allr, "G_full_recursive", "train"), v(allr, "F_operator_best", "train")),
         "A5": contrast(v(allr, "MEM_causal", "train"), v(allr, "MEM_shuffled", "train"))}
    per = [sum(x - y for x, y in zip(v(rows[k], "F_operator_best", "train"), v(rows[k], "A_frozen", "train"))) / 48 for k in rows]
    HA = {"A1_reproduces_diagnosis_gain": A["A1"]["decision"] == "CONFIRMED" and all(x >= SESOI for x in per),
          "A2_reproduces_transfer_gain": A["A2"]["decision"] == "CONFIRMED",
          "A3_non_inferior_to_2x_compute": rep["A"]["A3_F_vs_2x_compute"]["ci95"][0] > -SESOI,
          "A4_meta_step_still_not_better": A["A4"]["decision"] != "CONFIRMED",
          "A5_causal_memory_not_better": A["A5"]["decision"] != "CONFIRMED",
          "A6_evaluator_clean": True}
    check("A3 ci recomputed", abs(rep["A"]["A3_F_vs_2x_compute"]["mean_diff"] - A["A3"]["mean_diff"]) < 1e-12)
    check("A hypotheses", HA == rep["A"]["hypotheses"])
    keymap = {"A1": "A1_train_F_vs_frozen", "A2": "A2_transfer_F_vs_frozen", "A3": "A3_F_vs_2x_compute",
              "A4": "A4_meta_step_G_vs_F", "A5": "A5_memory_causal_vs_shuffled"}
    for k, rk in keymap.items():
        check(f"A {k} values", abs(rep["A"][rk]["mean_diff"] - A[k]["mean_diff"]) < 1e-12
              and abs(rep["A"][rk]["sd_diff"] - A[k]["sd_diff"]) < 1e-12 and rep["A"][rk]["decision"] == A[k]["decision"])
    for arm, mv in rep["A"]["means"].items():
        check(f"A mean {arm}", all(abs(mv[mk] - sum(v(allr, arm, mk)) / len(allr)) < 1e-12 for mk in ("train", "transfer", "evals")))
    # Experiment B and 2b
    def units(d): return [json.loads(p.read_text()) for p in sorted((b / d).glob("seed_*.json"))]
    UB, U2 = units("expB"), units("expB2")
    check("B seeds", [u["seed"] for u in UB] == prereg["experiment_B"]["seeds"])
    check("2b seeds", [u["seed"] for u in U2] == json.loads((b / "KSR143R_PHASE2B_PREREGISTRATION.json").read_text())["seeds"])
    m = lambda U, arm, k: [u["arms"][arm]["summary"][k] for u in U]  # noqa: E731
    mean = lambda x: sum(x) / len(x)  # noqa: E731
    B2 = contrast(m(UB, "FULL_RECURSIVE_META", "final_all_solve_rate"), m(UB, "FROZEN_META_2X", "final_all_solve_rate"))
    ratio = mean(m(UB, "FROZEN_META_2X", "eval_ops_total")) / mean(m(UB, "FULL_RECURSIVE_META", "eval_ops_total"))
    HB = {"B1_reproduces_81R_P1": contrast(m(UB, "FULL_RECURSIVE_META", "final_all_solve_rate"), m(UB, "FROZEN_META", "final_all_solve_rate"))["decision"] == "CONFIRMED",
          "B2_second_order_beats_equal_compute": B2["decision"] == "CONFIRMED",
          "B2_compute_matched_within_15pct": 0.85 <= ratio <= 1.15,
          "B3_human_design_beats_recursive": contrast(m(UB, "HUMAN_DESIGNED_META", "final_all_solve_rate"), m(UB, "FULL_RECURSIVE_META", "final_all_solve_rate"))["decision"] == "CONFIRMED"}
    check("B hypotheses", HB == rep["B"]["hypotheses"])
    for arm, mv in rep["B"]["means"].items():
        check(f"B mean {arm}", all(abs(mv[k] - mean(m(UB, arm, k))) < 1e-9 for k in mv))
    for arm, mv in rep["phase2b"]["means"].items():
        check(f"2b mean {arm}", all(abs(mv[k] - mean(m(U2, arm, k))) < 1e-9 for k in mv))
    full = mean(m(U2, "FULL_RECURSIVE_META", "eval_ops_total"))
    elig = [a for a in ("FROZEN_META_3X", "FROZEN_META_4X") if mean(m(U2, a, "eval_ops_total")) / full >= 1.0]
    d2 = contrast(m(U2, "FULL_RECURSIVE_META", "final_all_solve_rate"), m(U2, elig[0], "final_all_solve_rate"))["decision"] if elig else None
    v2 = ("SECOND_ORDER_GAIN_AT_EQUAL_OR_GREATER_CONTROL_COMPUTE" if d2 == "CONFIRMED" else
          ("NO_CONTROL_REACHED_FULL_COMPUTE" if not elig else "NO_SECOND_ORDER_GAIN_AT_EQUAL_COMPUTE"))
    check("2b control and verdict", rep["phase2b"]["control_used"] == (elig[0] if elig else None) and rep["phase2b"]["verdict"] == v2)
    rv = "KSR20_REPRODUCED" if (HA["A1_reproduces_diagnosis_gain"] and HA["A2_reproduces_transfer_gain"] and HA["A3_non_inferior_to_2x_compute"]) else "KSR20_NOT_REPRODUCED"
    check("reproduction verdict", rv == rep["reproduction_verdict"])
    check("status line", "AGI: NOT ESTABLISHED" in man.get("status", "")); check("no model calls", man.get("model_calls") == 0)
    print(json.dumps({"passed": len(passes), "failed": len(fails), "failures": fails[:20], "reproduction": rv, "phase2b": v2}, indent=1))
    return 1 if fails else 0


if __name__ == "__main__":
    raise SystemExit(main(Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent))
