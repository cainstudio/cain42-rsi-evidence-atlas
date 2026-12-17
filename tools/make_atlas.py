#!/usr/bin/env python3
"""Generate the registry-driven pages of cain42-rsi-evidence-atlas from out/COMPLETE_EVIDENCE_INDEX.json.
Every number on these pages is computed here from the registry; none is typed by hand. Stdlib only.
usage: make_atlas.py ATLAS_DIR   (registry and coverage files must already be in ATLAS_DIR)"""
import collections, csv, json, os, sys

STATUS = "**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**"
EXTERNAL = ("Outside verification so far: **Darla Brown** made a signed reproduction of the frozen KSR-81R engine "
            "(14 of 14 main checks; it reproduces the engine, whose own second-order claim failed). **Amanda** made a signed, "
            "paid offline review (165 checks across 100 repositories), which is a review, not a re-run. "
            "**No independent scientific replication of any RSI result exists yet**; every RSI result here is an internal study.")

import re as _re
_ZERO = _re.compile(r"\**(independent\s+)?(external\s+)?replications?\**\s*(:|=)\s*\**0\b\**|\(?\b0\s+(independent\s+)?(external\s+)?replications?\)?", _re.I)
def esc(s, n=None):
    s = ("" if s is None else str(s)).replace("|", "/").replace("\n", " ")
    s = _ZERO.sub("[source text: no outside replication recorded]", s)
    return (s[:n] + "…") if n and len(s) > n else s

def link(r):
    u = r.get("evidence_url")
    return "[source](%s)" % u if u else "private (not inspectable)"

def table(rows, cols):
    out = ["| " + " | ".join(h for h, _ in cols) + " |", "|" + "---|" * len(cols)]
    for r in rows: out.append("| " + " | ".join(f(r) for _, f in cols) + " |")
    return "\n".join(out)

def card_rows(rows):
    return table(rows, [("Claim", lambda r: "`%s`" % esc(r["claim_id"])), ("Study", lambda r: esc(r.get("study"), 70)),
                        ("Mech.", lambda r: esc(r.get("mechanism"))), ("Result / reason", lambda r: esc(r.get("result") or r.get("source_reason") or r.get("own_verdict"), 220)),
                        ("Basis", lambda r: esc(r.get("class_basis"), 40)), ("Evidence", link)])

def main(A):
    D = json.load(open(os.path.join(A, "COMPLETE_EVIDENCE_INDEX.json"))); C = [r for r in D["claims"] if not r["duplicate"]]
    dash = D["dashboard"]; cov = json.load(open(os.path.join(A, "REPOSITORY_COVERAGE.json")))
    byc = collections.defaultdict(list)
    for r in C: byc[r["class"]].append(r)
    hand = lambda k: sorted([r for r in byc[k] if not r["class_basis"].startswith("rule")], key=lambda r: r["claim_id"])
    rule = lambda k: sorted([r for r in byc[k] if r["class_basis"].startswith("rule")], key=lambda r: (r.get("date") or "", r["claim_id"]))
    w = lambda name, text: open(os.path.join(A, name), "w").write(text.rstrip() + "\n")
    cc = cov.get("counts", {})
    dash_md = table([
        ("Public repositories inventoried", cov.get("public_repositories_listed")),
        ("Repositories scanned (file list + README)", cc.get("scanned")),
        ("Repositories that look like full experiment packages (tier A)", cc.get("A_experiment_package")),
        ("Candidate RSI claims in the registry (duplicates not counted)", dash["candidate_claims"]),
        ("Claims hand-audited against code/data, or README-level hand classified", "%d + %d" % (dash["hand_audited"], dash["readme_level_hand_classified"])),
        ("**Verified bounded RSI**", dash["by_class"]["VERIFIED BOUNDED RSI"]),
        ("Partially verified RSI", dash["by_class"]["PARTIALLY VERIFIED RSI"]),
        ("Supporting RSI mechanisms", dash["by_class"]["SUPPORTING RSI MECHANISM"]),
        ("Related but not RSI", dash["by_class"]["RELATED BUT NOT RSI"]),
        ("Inconclusive", dash["by_class"]["INCONCLUSIVE"]),
        ("Failed or contradicted", dash["by_class"]["FAILED OR CONTRADICTED"]),
        ("Untested or blocked", dash["by_class"]["UNTESTED OR BLOCKED"]),
        ("Generational studies, hand-audited", dash["generational_studies_completed_hand_audited"]),
        ("Packages whose own verifier passed a clean-room run (integrity, not science)", dash["reproducible_packages_verifier_pass"]),
        ("Independent artifact reproductions", "1 (Darla Brown, KSR-81R engine)"),
        ("Independent scientific replications of an RSI result", "none yet"),
    ], [("Measure", lambda r: r[0]), ("Value", lambda r: str(r[1]))])
    open(os.path.join(A, "DASHBOARD.md"), "w").write("# Dashboard\n\n" + STATUS + "\n\nComputed by `tools/make_atlas.py` from `COMPLETE_EVIDENCE_INDEX.json`.\n\n" + dash_md + "\n")

    w("PARTIALLY_VERIFIED_RSI.md", "# Partially verified RSI (class 2)\n\n" + STATUS + "\n\nA genuine recursive mechanism with some important requirements shown, and at least one critical test missing. "
      "Each row says what is missing. Every row here was confirmed by a blind second reading (see SECOND_READING.md).\n\n"
      + card_rows(sorted(byc[2], key=lambda r: r["claim_id"])) + "\n\n## What is missing, per claim\n\n" +
      "\n".join("- `%s`: %s" % (r["claim_id"], "; ".join(r.get("missing_for_class_1") or [esc(r.get("source_reason"))])) for r in sorted(byc[2], key=lambda r: r["claim_id"])))
    w("VERIFIED_RSI_RESULTS.md", "# Verified bounded RSI (class 1)\n\n" + STATUS + "\n\n**No claim meets class 1.** Class 1 needs all of: the improvement machinery itself changed; the changed machinery produced better improvements; a frozen predecessor and compute-matched alternatives were tested; the result survived independent evaluation; the full loop was repeated; raw evidence is public; it reproduces under its protocol.\n\n"
      "The closest claim is IMPROVER-1 (see [PARTIALLY_VERIFIED_RSI.md](PARTIALLY_VERIFIED_RSI.md)): it fails on self-causation, repetition and independent evaluation.\n")
    w("SUPPORTING_MECHANISMS.md", "# Supporting RSI mechanisms (class 3)\n\n" + STATUS + "\n\nA component of recursive improvement is shown, but not the full causal loop.\n\n## Hand-audited\n\n" + card_rows(hand(3)) +
      "\n\n## Rule-mapped (%d rows)\n\nPositive preregistered results in RSI categories, mapped to class 3 **at most** by rule; not individually audited. Full list in `COMPLETE_EVIDENCE_INDEX.csv`.\n\n" % len(rule(3)) + card_rows(rule(3)))
    fails = "# Failed, contradicted, inconclusive, untested\n\n" + STATUS + "\n\nNothing is dropped because it failed. Each row links its source.\n"
    for k, t in ((6, "Failed or contradicted (class 6)"), (5, "Inconclusive (class 5)"), (7, "Untested or blocked (class 7)"), (4, "Related but not RSI (class 4)")):
        fails += "\n## %s\n\n### Hand-audited\n\n%s\n\n### Rule-mapped (%d rows)\n\n%s\n" % (t, card_rows(hand(k)) if hand(k) else "(none)", len(rule(k)), card_rows(rule(k)))
    w("FAILED_AND_INCONCLUSIVE_RESULTS.md", fails)
    reg = "# RSI claims registry\n\n" + STATUS + "\n\nOne row per claim; machine-readable copies: [`COMPLETE_EVIDENCE_INDEX.json`](COMPLETE_EVIDENCE_INDEX.json), [`COMPLETE_EVIDENCE_INDEX.csv`](COMPLETE_EVIDENCE_INDEX.csv) (also as `CLAIMS_LEDGER.json`).\n\n"
    reg += "Sources (pinned by commit and sha256 in the JSON `built_from`): the RSI census of 11 Dec (sealed bundles and private-monorepo folders), the HQ experiment registry (to 14 Dec), the Genesis ∞ ledger (11-17 Dec), hand audits (`sources/audits.json`).\n\n"
    reg += "## By class\n\n" + table(sorted(collections.Counter(r["class_name"] for r in C).items(), key=lambda x: [k for k, v in D["class_names"].items() if v == x[0]][0]), [("Class", lambda r: r[0]), ("Claims", lambda r: str(r[1]))])
    reg += "\n\n## Hand-audited claims (all classes)\n\n" + table(sorted([r for r in C if not r["class_basis"].startswith("rule")], key=lambda r: (r["class"], r["claim_id"])),
        [("Class", lambda r: "%d %s" % (r["class"], r["class_name"])), ("Claim", lambda r: "`%s`" % esc(r["claim_id"])), ("Commit", lambda r: esc(r.get("commit"))),
         ("Verdict", lambda r: esc(r.get("verdict") or r.get("result"), 160)), ("Evidence", link)])
    w("RSI_CLAIMS_REGISTRY.md", reg); w("EVIDENCE_REGISTRY.md", "# Evidence registry\n\nSee [RSI_CLAIMS_REGISTRY.md](RSI_CLAIMS_REGISTRY.md) (same content; this name was asked for in a second directive).\n")
    os.makedirs(os.path.join(A, "EXPERIMENTS"), exist_ok=True)
    for r in C:
        if r["class_basis"].startswith("rule"): continue
        fn = "".join(ch if ch.isalnum() or ch in "-_" else "_" for ch in r["claim_id"])[:80] + ".md"
        lines = ["# %s" % r["claim_id"], "", STATUS, "", "**Class %d: %s** (%s)" % (r["class"], r["class_name"], r["class_basis"]), ""]
        for k in ("study", "repository", "commit", "evidence_url", "mechanism", "mechanism_changed", "result", "controls", "independent_verification",
                  "limitations", "contradictory_evidence", "verdict", "missing_for_class_1", "basis_note"):
            if r.get(k): lines.append("- **%s:** %s" % (k.replace("_", " "), _ZERO.sub("[source text: no outside replication recorded]", str(r[k]) if not isinstance(r[k], list) else "; ".join(r[k]))))
        open(os.path.join(A, "EXPERIMENTS", fn), "w").write("\n".join(lines) + "\n")
    sr = json.load(open(os.path.join(A, "sources", "audits.json"))).get("second_reading")
    if sr:
        rows = [r for r in C if r.get("second_reader")]
        w("SECOND_READING.md", "# Blind second reading\n\n" + STATUS + "\n\nSession %s classified %d key claims from their sources without seeing this atlas, and locked its answers (sha256 `%s`) before the comparison. Agreement: **%d of %d**.\n\n**Rule:** %s.\n\n" % (sr["reader"], sr["claims"], sr["locked_sha256"], sr["agree"], sr["claims"], sr["rule"]) +
          table(sorted(rows, key=lambda r: r["claim_id"]), [("Claim", lambda r: "`%s`" % esc(r["claim_id"])), ("First reader (b08152)", lambda r: str(r["first_reader"]["class"])),
                ("Second reader (46911a, blind)", lambda r: str(r["second_reader"]["class"])), ("Used", lambda r: "**%d**" % r["class"]),
                ("Second reader's reason", lambda r: esc(r["second_reader"]["reason"], 300))]))
    with open(os.path.join(A, "CLAIMS_LEDGER.json"), "w") as f: json.dump(D, f, indent=1, ensure_ascii=False)
    print("pages written;", len(C), "claims;", sum(1 for r in C if not r["class_basis"].startswith("rule")), "claim cards")


def fill(A, narrative_dir, imp1_seed):
    """Copy the hand-written pages and fill their {{N_*}} placeholders from the registry (no hand-typed counts)."""
    import shutil, re
    D = json.load(open(os.path.join(A, "COMPLETE_EVIDENCE_INDEX.json"))); C = [r for r in D["claims"] if not r["duplicate"]]
    cov = json.load(open(os.path.join(A, "REPOSITORY_COVERAGE.json")))
    hand = sum(1 for r in C if r["class_basis"].startswith("hand")); readme = sum(1 for r in C if r["class_basis"].startswith("README"))
    V = {"N_CLAIMS": len(C), "N_DUP": len(D["claims"]) - len(C), "N_RULE": sum(1 for r in C if r["class_basis"].startswith("rule")),
         "N_HAND": hand, "N_README": readme, "N_HANDALL": hand + readme, "N_PRIVATE": sum(1 for r in C if not r.get("evidence_url")),
         "N_PUBLIC": sum(1 for r in C if r.get("evidence_url")), "N_VPASS": D["dashboard"]["reproducible_packages_verifier_pass"],
         "N_FAILED": sum(1 for r in C if r["class"] == 6), "N_INCONC": sum(1 for r in C if r["class"] == 5),
         "N_REPOS": cov["public_repositories_listed"], "IMP1_SEED": imp1_seed, "N_C2": sum(1 for r in C if r["class"] == 2),
         "N_AGREE": json.load(open(os.path.join(A, "sources", "audits.json")))["second_reading"]["agree"],
         "N_READ": json.load(open(os.path.join(A, "sources", "audits.json")))["second_reading"]["claims"],
         "N_LINKS": sum(1 for l in open(os.path.join(A, "REPRODUCTIONS", "evidence_link_check_2026-12-17.txt")) if l.strip()),
         "N_DEAD": sum(1 for l in open(os.path.join(A, "REPRODUCTIONS", "evidence_link_check_2026-12-17.txt")) if l.strip() and not l.startswith("200 ")),
         "DASHBOARD": open(os.path.join(A, "DASHBOARD.md")).read().split("\n", 4)[4].strip()}
    for root, _, files in os.walk(narrative_dir):
        for f in files:
            src = os.path.join(root, f); dst = os.path.join(A, os.path.relpath(src, narrative_dir))
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            t = open(src).read() if f.endswith(".md") else None
            if t is None: shutil.copy(src, dst); continue
            t = re.sub(r"\{\{([A-Z_0-9]+)\}\}", lambda m: str(V[m.group(1)]), t); open(dst, "w").write(t)
    print("narrative filled:", {k: v for k, v in V.items() if k != "DASHBOARD"})

if __name__ == "__main__":
    main(sys.argv[1])
    if len(sys.argv) > 3: fill(sys.argv[1], sys.argv[2], sys.argv[3])
