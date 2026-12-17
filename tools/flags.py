"""Repo-level evidence-discovery scan for the RSI evidence atlas (session cbace5). Stdlib only, offline.
Reads inventory/repos_public.jsonl, scan/tree/<repo>.txt (size<TAB>path), scan/readme/<repo>.md.
Writes inventory/REPOSITORY_COVERAGE.json and inventory/repo_flags.jsonl.
Flags are DISCOVERY markers only (where to look); they classify nothing as RSI. Classification is done by hand
on the actual code and data (session b08152)."""
import json
import os
import re
from collections import Counter

ROOT = "/root/cain-work/rsi-atlas-20261217"

PATH_MARKERS = {
    "plan_or_prereg": re.compile(r"(^|/)(PLAN|PREREG|PREREGISTRATION|PROTOCOL)[^/]*\.(md|txt|json)$", re.I),
    "results_doc": re.compile(r"(^|/)(RESULTS?|VERDICT|SCIENTIFIC_VERDICT|FINAL_REPORT)[^/]*\.(md|txt|json)$", re.I),
    "raw_data": re.compile(r"(^|/)(raw|results|out|data)/.+\.(jsonl|tsv|csv|json|txt)$", re.I),
    "hash_manifest": re.compile(r"(SHA256|MANIFEST|SHA256SUMS|LOCK)[^/]*$", re.I),
    "verifier": re.compile(r"(^|/)(verify|verifier|check)[^/]*\.(sh|py)$|(^|/)verifier/", re.I),
    "tamper_test": re.compile(r"tamper", re.I),
    "seeds": re.compile(r"(^|/)seeds?[^/]*\.(txt|json|py)$", re.I),
    "lineage": re.compile(r"lineage|generation|genealogy|G[0-9]+[_/]", re.I),
    "scorer": re.compile(r"(^|/)(score|scorer|rescore)[^/]*\.(py|cpp|sh)$|/scorer", re.I),
    "source_code": re.compile(r"\.(py|cpp|cc|h|hpp|rs|go|ts|js|lean|c)$", re.I),
}
README_TERMS = {
    "rsi": r"\bRSI\b|recursive self.improv",
    "self_modification": r"self.modif|edits? (its|it's) own|self.edit",
    "improver": r"\bimprover\b|meta.improv|improve the improver",
    "meta_learning": r"meta.learn|meta.optim|learning to learn",
    "invention": r"invent|primitive discovery|algorithm discovery",
    "inheritance": r"inherit|successor|lineage",
    "generations": r"\bG[0-9]\b|generation",
    "transfer": r"transfer|held.out|unseen",
    "controls": r"compute.matched|matched compute|control arm|ablation|frozen (parent|baseline)",
    "negative_result": r"not supported|failed|negative result|did not|inconclusive",
    "positive_verdict": r"\bsupported\b|\bpassed?\b|\bconfirmed\b",
    "independent_check": r"independent(ly)? (scor|verif|reproduc|replicat)|second scorer|blind",
}
STATUS_RE = re.compile(r"AGI:\s*NOT ESTABLISHED", re.I)


def main():
    repos = [json.loads(l) for l in open(f"{ROOT}/inventory/repos_public.jsonl")]
    out, cov = [], Counter()
    for r in repos:
        n = r["name"]
        tpath, rpath = f"{ROOT}/scan/tree/{n}.txt", f"{ROOT}/scan/readme/{n}.md"
        files = []
        tree_ok = os.path.exists(tpath)
        if tree_ok:
            for line in open(tpath, errors="replace"):
                if "\t" in line:
                    sz, p = line.rstrip("\n").split("\t", 1)
                    files.append((int(sz) if sz.isdigit() else 0, p))
        err = open(f"{ROOT}/scan/tree/{n}.err").read().strip() if os.path.exists(f"{ROOT}/scan/tree/{n}.err") else ""
        readme = open(rpath, errors="replace").read() if os.path.exists(rpath) else ""
        pm = {k: sum(1 for _, p in files if rx.search(p)) for k, rx in PATH_MARKERS.items()}
        rt = {k: len(re.findall(rx, readme, re.I)) for k, rx in README_TERMS.items()}
        experiment = pm["plan_or_prereg"] > 0 and (pm["raw_data"] > 0 or pm["results_doc"] > 0)
        rsi_terms = rt["rsi"] + rt["self_modification"] + rt["improver"] + rt["meta_learning"] + rt["inheritance"]
        tier = ("A_experiment_package" if experiment and pm["source_code"] > 0
                else "B_rsi_related_text_or_code" if rsi_terms >= 3 or (pm["scorer"] and pm["raw_data"])
                else "C_other")
        status = "empty" if tree_ok and not files and not err else "tree_error" if err and not files else \
                 "scanned" if tree_ok else "not_fetched"
        cov[status] += 1
        cov[tier] += 1
        out.append({"name": n, "url": r["html_url"], "description": r["description"], "default_branch": r["default_branch"],
                    "created_at": r["created_at"], "pushed_at": r["pushed_at"], "language": r["language"],
                    "archived": r["archived"], "fork": r["fork"], "size_kb": r["size"], "scan_status": status,
                    "tree_error": err[:200], "n_files": len(files), "readme_chars": len(readme),
                    "status_lines": bool(STATUS_RE.search(readme)), "path_markers": pm, "readme_terms": rt,
                    "discovery_tier": tier})
    with open(f"{ROOT}/inventory/repo_flags.jsonl", "w") as fh:
        for o in out:
            fh.write(json.dumps(o, sort_keys=True) + "\n")
    coverage = {"account": "cainstudio (GitHub user account, not an organization)",
                "public_repositories_listed": len(repos), "private_repositories": "count only, see private_count.txt",
                "scan_levels": {"inventory": "GitHub metadata for every public repo",
                                "evidence_discovery_scan": "full file list (git tree, default branch) + README text, regex markers",
                                "not_done_at_this_level": "file contents other than README, history of older commits, releases/tags"},
                "counts": dict(cov)}
    json.dump(coverage, open(f"{ROOT}/inventory/REPOSITORY_COVERAGE.json", "w"), indent=1)
    print(json.dumps(coverage["counts"]))


if __name__ == "__main__":
    main()
