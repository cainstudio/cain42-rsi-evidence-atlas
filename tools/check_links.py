#!/usr/bin/env python3
"""Check Markdown links in the atlas. Stdlib only.
  python3 -I tools/check_links.py            relative links must point to files or folders that exist
  python3 -I tools/check_links.py --remote   also check github.com/cainstudio and zenodo/doi links (network)
Only the entry pages and research/ are checked; generated cards (EXPERIMENTS/, inventory/) are skipped."""
import os, re, sys, urllib.request, urllib.error
A = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAGES = ["README.md", "RSI_EVIDENCE_DASHBOARD.md", "INDEPENDENT_RESEARCHER_START_HERE.md", "SCIENTIFIC_CORRECTIONS.md",
         "CONTRIBUTING.md", "SECURITY.md", "CODE_OF_CONDUCT.md", "CHANGELOG.md"]
for root, _, fs in os.walk(os.path.join(A, "research")):
    PAGES += [os.path.relpath(os.path.join(root, f), A) for f in fs if f.endswith(".md")]
LINK = re.compile(r"\]\(([^)\s]+)\)")
def heads(path):
    out = set()
    for l in open(path, errors="replace"):
        if l.startswith("#"):
            t = l.lstrip("#").strip().lower()
            out.add(re.sub(r"[^\w\- ]", "", t).replace(" ", "-"))
    return out
bad, remote = [], set()
for p in PAGES:
    full = os.path.join(A, p)
    if not os.path.exists(full): continue
    for i, l in enumerate(open(full, errors="replace"), 1):
        for u in LINK.findall(l):
            if u.startswith(("http://", "https://")):
                if "github.com/cainstudio/" in u or "zenodo" in u or "doi.org" in u: remote.add(u)
                continue
            if u.startswith("mailto:"): continue
            path, _, frag = u.partition("#")
            tgt = os.path.normpath(os.path.join(os.path.dirname(full), path)) if path else full
            if not os.path.exists(tgt): bad.append("%s:%d missing %s" % (p, i, u)); continue
            if frag and tgt.endswith(".md") and frag.lower() not in heads(tgt): bad.append("%s:%d missing anchor %s" % (p, i, u))
if "--remote" in sys.argv:
    for u in sorted(remote):
        try:
            r = urllib.request.urlopen(urllib.request.Request(u, method="HEAD", headers={"User-Agent": "atlas-link-check"}), timeout=20)
            if r.status >= 400: bad.append("remote %d %s" % (r.status, u))
        except urllib.error.HTTPError as e:
            bad.append("remote %d %s" % (e.code, u))
        except Exception as e:
            bad.append("remote error %s %s" % (type(e).__name__, u))
for b in bad: print("PROBLEM:", b)
print("checked %d pages, %d remote links%s" % (len(PAGES), len(remote), "" if "--remote" in sys.argv else " (not fetched)"))
print("LINK CHECK PASS" if not bad else "LINK CHECK FAIL"); sys.exit(1 if bad else 0)
