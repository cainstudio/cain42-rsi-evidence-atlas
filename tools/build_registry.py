#!/usr/bin/env python3
"""Build the CAIN-42 RSI claim registry for the evidence atlas from the public source registries.

Sources (each pinned by commit + sha256 in the output):
  census   cainstudio/cain-42-rsi-evidence-2026-12-09  rsi-census-2026-12-11/RSI_EVIDENCE_LEDGER.json (289 sealed bundles, to 11 Dec)
           + FOLDERS.json (private-monorepo folders judged by the census; listed, not linkable)
  hq       cainstudio/cain42-agi-rsi-superorganism-evidence-2026-12-14  EXPERIMENT_REGISTRY.json (264 rows, to 14 Dec)
  ledger   Genesis-infinity ledger (studies 11-17 Dec), cainstudio/CAIN-42-PROJECT-GENESIS-INFINITY ledger/genesis_ledger.json
  audits   audits.json in this folder: hand forensic audits; they override the rule-mapped class

Every row gets one of the 7 atlas classes. Rows not hand-audited carry class_basis = "rule-mapped from <source> status",
so a reader can tell a hand judgement from a mechanical mapping. No class is ever raised by the rules above class 3.
"""
import csv, hashlib, json, os, re, sys, collections

HERE = os.path.dirname(os.path.abspath(__file__))
CLASSES = {1: "VERIFIED BOUNDED RSI", 2: "PARTIALLY VERIFIED RSI", 3: "SUPPORTING RSI MECHANISM", 4: "RELATED BUT NOT RSI",
           5: "INCONCLUSIVE", 6: "FAILED OR CONTRADICTED", 7: "UNTESTED OR BLOCKED"}
CENSUS_MAP = {"PARTIALLY VERIFIED RSI EVIDENCE": 2, "SUPPORTING RSI EVIDENCE": 3, "RSI-RELATED BUT NOT RSI PROOF": 4,
              "INCONCLUSIVE": 5, "FAILED": 6, "INVALID": 6, "BLOCKED": 7, "DUPLICATE": None}
HQ_MAP = {"PREREGISTERED RESULT": 3, "POSITIVE RESULT": 3, "INTERNALLY REPRODUCED": 3, "PARTIAL RESULT": 5, "INFORMATIVE NULL": 5,
          "UNVERIFIED": 5, "NOT SUPPORTED": 6, "DEVELOPMENT ONLY": 7, "VERIFIED INTEGRITY": 4}
NOT_MECH_CATEGORIES = {"Reproducibility & cryptographic evidence", "Long-horizon autonomy", "Multi-agent intelligence"}
MECH = [  # taxonomy letter, keyword pattern (assigned by keywords unless hand-audited)
    ("A", r"improver|meta.?improv|improvement (policy|process)|editor|second.?order|meta.?step"),
    ("B", r"invent|primitive|operator synth|construction|candidate gen|vocab"),
    ("C", r"search|order|prior|frontier|racing|screen"),
    ("D", r"experiment|hypothes|active|research strateg|probing|discrimination|query"),
    ("E", r"curriculum|self.?train|training|replay|distill|practice"),
    ("F", r"architecture|catalog|depth|representation|ast|program"),
    ("G", r"memory|inherit|retention|library|notes|genome"),
    ("H", r"evaluat|verif|calibrat|witness|recall|false.?pos|audit|identifiab"),
    ("I", r"generation|lineage|successor|compound|recursive|third.?order"),
    ("J", r"transfer|cross.?domain|domain"),
]

def sha(p): return hashlib.sha256(open(p, "rb").read()).hexdigest()
def mech(text):
    t = text.lower(); return "".join(k for k, p in MECH if re.search(p, t)) or "-"

def main(census_dir, hq_reg, ledger_path, sources_meta, out_dir):
    meta = json.load(open(sources_meta)); audits = json.load(open(os.path.join(HERE, "audits.json")))
    rows = []
    L = json.load(open(os.path.join(census_dir, "RSI_EVIDENCE_LEDGER.json")))
    L = L if isinstance(L, list) else next(v for v in L.values() if isinstance(v, list))
    for r in L:
        c = CENSUS_MAP[r["classification"]]
        rows.append({"claim_id": r["evidence_id"], "study": r["title"] or r["bundle"], "source": "census", "date": r["date"],
                     "repository": "cainstudio/cain-42-rsi-evidence-2026-12-09 (census row); bundle " + r["bundle"],
                     "evidence_url": r["bundle_url"], "own_verdict": r["own_verdict"], "source_status": r["classification"],
                     "source_reason": r["reason"], "improvement_level": r["improvement_level"], "preregistered": r["preregistered"],
                     "seal": r.get("seal"), "clean_room_verifier": r.get("clean_room_verifier_2026_12_11"),
                     "independent_reproductions": r.get("independent_reproductions"),
                     "class": c, "duplicate": c is None, "mechanism": mech(r["bundle"] + " " + (r["title"] or "") + " " + r["reason"]),
                     "class_basis": "rule-mapped from census classification (census judged by the same team; verifier PASS = integrity only)"})
    F = json.load(open(os.path.join(census_dir, "FOLDERS.json")))["rows"]
    for r in F:
        c = CENSUS_MAP[r["classification"]]
        rows.append({"claim_id": "FOLDER:" + r["folder"], "study": r["folder"], "source": "census-private-folder", "date": None,
                     "repository": "private monorepo (not public)", "evidence_url": None, "own_verdict": None,
                     "source_status": r["classification"], "source_reason": r["reason"], "improvement_level": None,
                     "preregistered": None, "class": c, "duplicate": c is None or not r.get("new_unit"),
                     "mechanism": mech(r["folder"] + " " + r["reason"]),
                     "class_basis": "rule-mapped from census folder judgement; source not public, cannot be inspected"})
    H = json.load(open(hq_reg))["rows"]
    for r in H:
        c = HQ_MAP[r["audit_status"]]
        if c == 3 and r["category"] in NOT_MECH_CATEGORIES: c = 4
        url = r["artifact"] if r["artifact"].startswith("http") else \
            "https://github.com/cainstudio/cain42-agi-rsi-superorganism-evidence-2026-12-14/tree/main/" + r["artifact"]
        rows.append({"claim_id": r["id"], "study": r["title"], "source": "hq", "date": r["date"],
                     "repository": url.split("/tree/")[0] if "/tree/" in url else url, "evidence_url": url,
                     "own_verdict": r["verdict"], "source_status": r["audit_status"], "source_reason": r["verdict_detail"],
                     "category": r["category"], "preregistered": bool(r["preregistration_files"]) and str(r["preregistration_files"]) not in ("0", "none", "None"),
                     "offline_verifier": r["offline_verifier"], "verifier_result": r["audit_verifier_result"],
                     "key_report_sha256": r["key_report_sha256"], "class": c, "duplicate": False,
                     "mechanism": mech(r["id"] + " " + r["title"] + " " + r["category"] + " " + r["verdict"]),
                     "class_basis": "rule-mapped from HQ audit status (positive preregistered results map to class 3 at most)"})
    G = json.load(open(ledger_path))
    for s in G["studies"]:
        cid = s["id"] + (" [cain-42-meta-evolution-2026-12-12]" if s["id"].startswith(("RSI-SO", "RSI-HO")) else "")
        rows.append({"claim_id": cid, "study": s["id"], "source": "genesis-ledger", "date": None,
                     "repository": ("cainstudio/" + s["repository"]) if s.get("repository") and "/" not in s["repository"] else s.get("repository"),
                     "evidence_url": ("https://github.com/%s/tree/%s" % (s["repository"] if "/" in s["repository"] else "cainstudio/" + s["repository"], s["commit"])) if s.get("repository") and s.get("commit") else None,
                     "commit": s.get("commit"), "own_verdict": s.get("result"), "source_status": s.get("status"),
                     "source_reason": s.get("result"), "class": None, "duplicate": False, "mechanism": "-",
                     "class_basis": "needs hand audit (no rule mapping for ledger studies)"})
    # de-duplicate: an ID present in several sources keeps the most recent source's row; the others are marked
    order = {"genesis-ledger": 0, "hq": 1, "census": 2, "census-private-folder": 3}
    seen = {}
    for r in sorted(rows, key=lambda r: order[r["source"]]):
        k = re.sub(r"[^A-Z0-9]", "", r["claim_id"].upper())
        if k in seen and not r["duplicate"]: r["duplicate"] = True; r["duplicate_of"] = seen[k]
        else: seen.setdefault(k, r["claim_id"])
    # hand audits override
    by = {r["claim_id"]: r for r in rows}
    for a in audits["audits"]:
        for cid in a["claim_ids"]:
            if cid not in by:
                by[cid] = {"claim_id": cid, "study": a["study"], "source": "hand-audit", "duplicate": False}; rows.append(by[cid])
            r = by[cid]; r.update({k: v for k, v in a.items() if k not in ("claim_ids",)})
            if not r.get("evidence_url") and (r.get("repository") or "").startswith("http"): r["evidence_url"] = r["repository"]
            r["class_basis"] = a["class_basis_override"] if a.get("class_basis_override") else ("README-level hand classification of a repository found by the scan (b08152, %s); code not re-run" if a.get("basis_note") else "hand forensic audit (b08152, %s)") % audits["date"]; r["duplicate"] = r.get("duplicate", False) and cid != a["claim_ids"][0]
    for r in rows:
        if r["class"] is None and not r["duplicate"]: r["class"] = 5; r["class_basis"] += "; unclassified -> 5 until audited"
        r["class_name"] = CLASSES.get(r["class"]) if r["class"] else None
    live = [r for r in rows if not r["duplicate"]]
    counts = collections.Counter(r["class_name"] for r in live)
    dash = {"candidate_claims": len(live), "duplicates_kept_not_counted": len(rows) - len(live),
            "by_class": {CLASSES[i]: counts.get(CLASSES[i], 0) for i in CLASSES},
            "hand_audited": sum(1 for r in live if r["class_basis"].startswith("hand")),
            "readme_level_hand_classified": sum(1 for r in live if r["class_basis"].startswith("README")),
            "public_source": sum(1 for r in live if r.get("evidence_url")),
            "private_source_only": sum(1 for r in live if not r.get("evidence_url")),
            "generational_studies_completed_hand_audited": sum(1 for r in live if r["class_basis"].startswith("hand") and "I" in (r.get("mechanism") or "") and r["class"] in (2, 3, 5, 6)),
            "reproducible_packages_verifier_pass": sum(1 for r in live if r.get("clean_room_verifier") == "PASS" or (r.get("offline_verifier") not in (None, "", "NONE") and r.get("verifier_result") not in ("NOT_STANDALONE", "FAIL", None))),
            "independent_artifact_reproductions": audits["independent_artifact_reproductions"],
            "independent_scientific_replications_of_rsi_results": audits["independent_scientific_replications_of_rsi_results"]}
    os.makedirs(out_dir, exist_ok=True)
    doc = {"schema": "cain42-rsi-atlas-registry/1", "built_from": meta, "class_names": CLASSES, "dashboard": dash, "claims": rows}
    json.dump(doc, open(os.path.join(out_dir, "COMPLETE_EVIDENCE_INDEX.json"), "w"), indent=1, sort_keys=False)
    cols = ["claim_id", "class", "class_name", "class_basis", "mechanism", "study", "source", "date", "repository", "evidence_url",
            "own_verdict", "source_status", "duplicate", "duplicate_of"]
    with open(os.path.join(out_dir, "COMPLETE_EVIDENCE_INDEX.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, cols, extrasaction="ignore"); w.writeheader(); [w.writerow(r) for r in rows]
    print(json.dumps(dash, indent=1))

if __name__ == "__main__":
    main(*sys.argv[1:6])
