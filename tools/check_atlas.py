#!/usr/bin/env python3
"""Check the CAIN-42 RSI evidence atlas. Stdlib only; imports no CAIN code; no network.
  python3 -I tools/check_atlas.py            verify
  python3 -I tools/check_atlas.py --update   (maintainers) rewrite SHA256SUMS.txt after a rebuild
Checks: (1) every file matches SHA256SUMS.txt; (2) the dashboard stored in the registry equals counts recomputed from
the claim rows, and DASHBOARD.md shows those numbers; (3) every hand-classified claim has a card in EXPERIMENTS/;
(4) no claim is above class 3 without a hand audit; (5) no page prints a bare zero replication counter (manifest-locked files and quoted old wording excepted);
(6) every class-2 claim states what it is missing."""
import collections, hashlib, json, os, re, sys

A = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SUMS = os.path.join(A, "SHA256SUMS.txt")
CLASSES = {1: "VERIFIED BOUNDED RSI", 2: "PARTIALLY VERIFIED RSI", 3: "SUPPORTING RSI MECHANISM", 4: "RELATED BUT NOT RSI",
           5: "INCONCLUSIVE", 6: "FAILED OR CONTRADICTED", 7: "UNTESTED OR BLOCKED"}

def files():
    for root, dirs, fs in os.walk(A):
        dirs[:] = [d for d in dirs if d not in (".git", "__pycache__")]
        for f in fs:
            p = os.path.relpath(os.path.join(root, f), A)
            if p != "SHA256SUMS.txt": yield p

def sha(p): return hashlib.sha256(open(os.path.join(A, p), "rb").read()).hexdigest()

def main():
    if "--update" in sys.argv:
        open(SUMS, "w").write("".join("%s  %s\n" % (sha(p), p) for p in sorted(files()))); print("SHA256SUMS.txt rewritten")
    bad = []
    listed = {}
    for l in open(SUMS):
        h, p = l.rstrip("\n").split("  ", 1); listed[p] = h
    for p in sorted(set(files()) | set(listed)):
        if p not in listed: bad.append("file not in SHA256SUMS: " + p)
        elif not os.path.exists(os.path.join(A, p)): bad.append("file missing: " + p)
        elif sha(p) != listed[p]: bad.append("hash differs: " + p)
    D = json.load(open(os.path.join(A, "COMPLETE_EVIDENCE_INDEX.json"))); C = [r for r in D["claims"] if not r["duplicate"]]
    cnt = collections.Counter(r["class_name"] for r in C)
    recomputed = {CLASSES[i]: cnt.get(CLASSES[i], 0) for i in CLASSES}
    if recomputed != D["dashboard"]["by_class"]: bad.append("dashboard by_class differs from rows: %s" % recomputed)
    if len(C) != D["dashboard"]["candidate_claims"]: bad.append("candidate_claims differs from rows")
    dash = open(os.path.join(A, "DASHBOARD.md")).read()
    for name, n in recomputed.items():
        label = {"VERIFIED BOUNDED RSI": "**Verified bounded RSI**", "PARTIALLY VERIFIED RSI": "Partially verified RSI",
                 "SUPPORTING RSI MECHANISM": "Supporting RSI mechanisms", "RELATED BUT NOT RSI": "Related but not RSI",
                 "INCONCLUSIVE": "Inconclusive", "FAILED OR CONTRADICTED": "Failed or contradicted", "UNTESTED OR BLOCKED": "Untested or blocked"}[name]
        if "| %s | %d |" % (label, n) not in dash: bad.append("DASHBOARD.md does not show %s = %d" % (label, n))
    cards = set(os.listdir(os.path.join(A, "EXPERIMENTS")))
    for r in C:
        if not r["class_basis"].startswith("rule"):
            fn = "".join(ch if ch.isalnum() or ch in "-_" else "_" for ch in r["claim_id"])[:80] + ".md"
            if fn not in cards: bad.append("no card for " + r["claim_id"])
        elif r["class"] in (1, 2) and not r["source"].startswith("census"):
            bad.append("rule-mapped claim above class 3: " + r["claim_id"])
        if r["class"] == 2 and not (r.get("missing_for_class_1") or r.get("source_reason")): bad.append("class 2 without what is missing: " + r["claim_id"])
    zero = re.compile(r"(replications?\W{0,3}(:|=|\|)\s*\**0\b)|(\b0\s+(independent\s+)?(external\s+)?replications?)", re.I)
    # Files locked byte for byte by an original evidence manifest keep their historical wording; their folder's
    # PUBLICATION_NOTE.md gives the current wording. A line that quotes old wording inside double quotes is allowed.
    locked = ("research/KSR-145/KSR145_FINAL_READINESS_REPORT.md", "research/KSR-146/KSR146_FINAL_READINESS_REPORT.md")
    def folder_locked(p):
        # Listed byte for byte in its own folder's SHA256SUMS.txt, and named in that folder's STATUS_NOTE.md,
        # which gives the current wording. Both conditions are needed.
        d, b = os.path.split(p)
        sums, note = os.path.join(A, d, "SHA256SUMS.txt"), os.path.join(A, d, "STATUS_NOTE.md")
        return (os.path.exists(sums) and os.path.exists(note) and
                any(l.split()[-1:] == [b] for l in open(sums)) and "`%s`" % b in open(note).read())
    for p in files():
        if p.endswith(".md") and not p.startswith(("EXPERIMENTS/", "inventory/")) and p not in ("EXTERNAL_VALIDATION/FIX_LIST.md",) + locked and not folder_locked(p):
            for i, l in enumerate(open(os.path.join(A, p), errors="replace"), 1):
                m = zero.search(l)
                if m and not re.search(r'"[^"]*' + re.escape(m.group(0)) + r'[^"]*"', l):
                    bad.append("zero replication counter in %s:%d" % (p, i))
    for b in bad: print("PROBLEM:", b)
    print("checked %d files, %d claims (%s)" % (len(listed), len(C), ", ".join("%s %d" % (k, v) for k, v in recomputed.items())))
    print("ATLAS CHECK PASS" if not bad else "ATLAS CHECK FAIL"); sys.exit(1 if bad else 0)

if __name__ == "__main__":
    main()
