#!/usr/bin/env python3
"""Check the CAIN-42 RSI evidence atlas. Stdlib only; imports no CAIN code; no network.
  python3 -I tools/check_atlas.py            verify
  python3 -I tools/check_atlas.py --update   (maintainers) rewrite SHA256SUMS.txt after a rebuild
Checks: (1) every file matches SHA256SUMS.txt; (2) the dashboard stored in the registry equals counts recomputed from
the claim rows, and DASHBOARD.md shows those numbers; (3) every hand-classified claim has a card in EXPERIMENTS/;
(4) no claim is above class 3 without a hand audit; (5) no page prints a bare zero replication counter (manifest-locked files and quoted old wording excepted);
(6) every class-2 claim states what it is missing;
(7, added 18 Dec 2026) SHA256SUMS.txt has no duplicate, malformed or unsafe line; every folder seal under research/
(*SHA256SUMS*.txt, and KSR-147's evidence manifest) verifies, with two disclosed mismatches pinned to their exact
current bytes; a sealed folder holds no file outside its seals except STATUS_NOTE.md / PUBLICATION_NOTE.md;
(8, added 18 Dec 2026) source anchor: a git checkout must equal its HEAD, and with --expect-commit SHA (a value
taken from outside the atlas) HEAD must equal it. Without it the result is printed as UNANCHORED, because
SHA256SUMS.txt only checks the atlas against itself: a file edited together with its line would pass.
  python3 -I tools/check_atlas.py --expect-commit <sha>"""
import collections, hashlib, json, os, re, subprocess, sys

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
    for n, l in enumerate(open(SUMS), 1):
        m = re.fullmatch(r"([0-9a-f]{64})  (.+)", l.rstrip("\n"))
        if not m:
            bad.append("SHA256SUMS.txt line %d malformed" % n); continue
        h, p = m.groups()
        if p.startswith("/") or ".." in p.split("/") or "\\" in p:
            bad.append("SHA256SUMS.txt line %d unsafe path: %s" % (n, p)); continue
        if p in listed:
            bad.append("SHA256SUMS.txt line %d duplicate entry: %s" % (n, p))
        listed[p] = h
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
    bad += folder_seals()
    anchor_bad, anchor_note = source_anchor()
    bad += anchor_bad
    for b in bad: print("PROBLEM:", b)
    print("source anchor:", anchor_note)
    print("checked %d files, %d claims (%s)" % (len(listed), len(C), ", ".join("%s %d" % (k, v) for k, v in recomputed.items())))
    print("ATLAS CHECK PASS" if not bad else "ATLAS CHECK FAIL"); sys.exit(1 if bad else 0)

# Disclosed mismatches inside ORIGINAL folder manifests (see the folders' PUBLICATION_NOTE.md). Each is accepted only
# with these exact current bytes; any other content, or any other mismatch, fails.
SEAL_EXCEPTIONS = {
    ("research/KSR-145/KSR145_SHA256SUMS.txt", "r6_results.json"): "0f30ca757da658d405ccadfbe3d30df460e67f805ab53f00916fafbe126c62ce",
    ("research/KSR-146/KSR146_SHA256SUMS.txt", "KSR146_BASELINE_RECONSTRUCTION.md"): "5d6e1095996fd01ab6c193e45fd56b0c6f0895948a40b6039a780357cb7cced2",
}
UNSEALED_OK = {"STATUS_NOTE.md", "PUBLICATION_NOTE.md"}
EXTRA_MANIFESTS = {"research/KSR-147/KSR147_EVIDENCE_MANIFEST.json"}


def folder_seals():
    bad, cov, seals = [], collections.defaultdict(set), collections.defaultdict(set)
    for p in sorted(files()):
        if p.startswith("research/") and re.search(r"sha256sums[^/]*\.txt$", p, re.I):
            d = os.path.dirname(p); seals[d].add(os.path.basename(p))
            for n, l in enumerate(open(os.path.join(A, p)), 1):
                if not l.strip(): continue
                m = re.fullmatch(r"([0-9a-f]{64}) [ *](.+)", l.rstrip("\n"))
                if not m: bad.append("%s line %d malformed" % (p, n)); continue
                h, rel = m.group(1), os.path.normpath(m.group(2))
                if rel.startswith("..") or os.path.isabs(rel): bad.append("%s line %d unsafe path" % (p, n)); continue
                if rel in cov[d] and p.endswith("/SHA256SUMS.txt"): bad.append("%s duplicate entry %s" % (p, rel))
                cov[d].add(rel)
                f = os.path.join(A, d, rel)
                got = sha(os.path.relpath(f, A)) if os.path.isfile(f) else "missing"
                if got != h:
                    exc = SEAL_EXCEPTIONS.get((p, rel))
                    if not (exc and got == exc):
                        bad.append("folder seal %s: %s %s" % (p, rel, "missing" if got == "missing" else "hash differs"))
    for p in EXTRA_MANIFESTS:
        d = os.path.dirname(p); seals[d].add(os.path.basename(p))
        fl = json.load(open(os.path.join(A, p)))["files"]
        items = fl.items() if isinstance(fl, dict) else [(x.get("path") or x.get("file"), x.get("sha256")) for x in fl]
        for rel, h in items:
            f = os.path.join(d, rel)
            if not os.path.isfile(os.path.join(A, f)) or sha(f) != h: bad.append("manifest %s: %s differs" % (p, rel))
    for d in seals:
        for root, dirs, fs in os.walk(os.path.join(A, d)):
            dirs[:] = [x for x in dirs if x != "__pycache__"]
            for f in fs:
                rel = os.path.relpath(os.path.join(root, f), os.path.join(A, d))
                if rel not in cov[d] and rel not in seals[d] and rel not in UNSEALED_OK:
                    bad.append("file in sealed folder %s not covered by its seal: %s" % (d, rel))
    return bad


def source_anchor():
    expect = ""
    if "--expect-commit" in sys.argv:
        i = sys.argv.index("--expect-commit")
        expect = sys.argv[i + 1].strip().lower() if i + 1 < len(sys.argv) else "MISSING"
    git = lambda *a: subprocess.run(["git", "-C", A, *a], capture_output=True, text=True, timeout=30).stdout.strip()
    has_git = os.path.isdir(os.path.join(A, ".git")) or os.path.isfile(os.path.join(A, ".git"))
    bad, notes = [], []
    head = git("rev-parse", "HEAD") if has_git else ""
    if head:
        dirty = git("status", "--porcelain")
        if dirty: bad.append("working tree differs from commit %s: %s" % (head[:12], dirty.splitlines()[:5]))
        else: notes.append("tree clean at %s" % head[:12])
    else:
        notes.append("no git metadata")
    if expect:
        if not head: bad.append("--expect-commit given but no git metadata")
        elif len(expect) < 12 or not head.startswith(expect): bad.append("HEAD %s != expected commit %s" % (head[:12], expect[:12]))
        else: notes.append("HEAD == expected commit")
    else:
        notes.append("UNANCHORED (checked only against SHA256SUMS.txt; pass --expect-commit <sha> from outside the atlas)")
    return bad, "; ".join(notes)


if __name__ == "__main__":
    main()
