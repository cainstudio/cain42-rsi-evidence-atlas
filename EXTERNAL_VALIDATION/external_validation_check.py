#!/usr/bin/env python3
"""Check the external-validation registry and recompute the category matrix from it.

Standard library only. Run from the atlas root:
    python3 -I EXTERNAL_VALIDATION/external_validation_check.py          # check
    python3 -I EXTERNAL_VALIDATION/external_validation_check.py --write  # rewrite CLASSIFICATION_MATRIX.md

Checks: every entry has every required field; ids are unique; every category is A-G;
the matrix file equals the matrix computed from the registry; the statements audit
is consistent (each row classified, each non-true row has an action).
It does not prove any party's independence: that is stated per entry, not computed.
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
REQ = ["id", "date", "party", "categories", "validated", "url", "artifact_sha256", "environment",
       "methodology", "result", "outcome", "authenticated", "independence", "limitations", "status"]
CATS = {
    "A": "Outside execution of individual CAIN components (verifiers, packages)",
    "B": "Outside reproduction of published benchmark results",
    "C": "Outside reproduction of a specific scientific experiment",
    "D": "Outside validation of security and cryptographic mechanisms (seals, manifests, tamper tests)",
    "E": "Outside reproduction of a self-modification experiment",
    "F": "Outside replication of a recursive self-improvement claim",
    "G": "Outside scientific replication of the complete RSI system",
}
OUTCOMES = {"successful", "partial", "failed", "reported, not verified"}


def matrix(reg):
    rows = []
    for c, label in CATS.items():
        es = [e for e in reg["entries"] if c in e["categories"]]
        rows.append({
            "category": c, "label": label,
            "documented": len(es),
            "completed": sum(1 for e in es if e["outcome"] != "failed"),
            "successful": sum(1 for e in es if e["outcome"] == "successful"),
            "partial": sum(1 for e in es if e["outcome"] == "partial"),
            "failed": sum(1 for e in es if e["outcome"] == "failed"),
            "reported_unverified": sum(1 for e in es if e["outcome"] == "reported, not verified"),
            "signature_verified": sum(1 for e in es if e["authenticated"].startswith("Ed25519 signature")),
            "independence_established": sum(1 for e in es if e["independence"].lower().startswith("established")),
            "entries": ", ".join("%s (%s)" % (e["id"], e["party"].split(" (")[0]) for e in es) or "none found",
        })
    return rows


def render(rows):
    out = ["# Classification matrix", "",
           "Computed from `EXTERNAL_VALIDATION_REGISTRY.json` by `external_validation_check.py --write`. Do not edit by hand.", "",
           "Columns: documented attempts · completed · successful · partial · failed · reported but not verified · signature verified · independence established by evidence.", "",
           "| Cat. | What | Documented | Completed | Successful | Partial | Failed | Reported, unverified | Signature verified | Independence established | Entries |",
           "|---|---|---|---|---|---|---|---|---|---|---|"]
    for r in rows:
        out.append("| %s | %s | %d | %d | %d | %d | %d | %d | %d | %d | %s |" % (
            r["category"], r["label"], r["documented"], r["completed"], r["successful"], r["partial"], r["failed"],
            r["reported_unverified"], r["signature_verified"], r["independence_established"], r["entries"]))
    out += ["", "One record can sit in more than one category (EXT-002 is both A and D; EXT-004 is both C and E). Do not add the rows together.", ""]
    return "\n".join(out)


def main():
    reg = json.load(open(os.path.join(HERE, "EXTERNAL_VALIDATION_REGISTRY.json")))
    st = json.load(open(os.path.join(HERE, "STATEMENTS_AUDIT.json")))
    bad = []
    ids = [e.get("id") for e in reg["entries"]]
    if len(ids) != len(set(ids)): bad.append("duplicate ids")
    for e in reg["entries"]:
        for k in REQ:
            if not e.get(k): bad.append("%s: missing %s" % (e.get("id"), k))
        for c in e.get("categories", []):
            if c not in CATS: bad.append("%s: unknown category %s" % (e["id"], c))
        if e.get("outcome") not in OUTCOMES: bad.append("%s: unknown outcome %s" % (e["id"], e.get("outcome")))
    kinds = {"false_positive", "study_scoped_and_true", "zero_counter_reads_programme_wide", "outdated_in_reviewed_scope"}
    for s in st:
        if s.get("classification") not in kinds: bad.append("statement without class: %s" % s.get("repo"))
        if s["classification"] in ("zero_counter_reads_programme_wide", "outdated_in_reviewed_scope") and not s.get("action"):
            bad.append("statement without action: %s" % s["repo"])
    text = render(matrix(reg))
    mp = os.path.join(HERE, "CLASSIFICATION_MATRIX.md")
    if "--write" in sys.argv:
        open(mp, "w").write(text)
    elif not os.path.exists(mp) or open(mp).read() != text:
        bad.append("CLASSIFICATION_MATRIX.md differs from the registry; run with --write")
    for b in bad: print("PROBLEM:", b)
    print("registry entries %d, statements %d" % (len(reg["entries"]), len(st)))
    print("EXTERNAL VALIDATION CHECK " + ("PASS" if not bad else "FAIL"))
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
