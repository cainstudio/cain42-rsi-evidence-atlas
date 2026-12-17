# Contributing

This atlas records evidence. It is not a place for claims. Contributions are welcome, especially reproductions and failed reproductions.

## Rules for every change

1. **Additive only.** Never delete or rewrite a published result. Add a correction to [SCIENTIFIC_CORRECTIONS.md](SCIENTIFIC_CORRECTIONS.md) and a [CHANGELOG.md](CHANGELOG.md) entry.
2. **No claim without a source.** Every number must link to a file at a pinned commit.
3. **Lower credit wins.** If two readers classify a result differently, use the class that gives less RSI credit.
4. **Status labels stay exact:** `AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · SECOND-ORDER RSI: NOT ESTABLISHED · LEVEL E: NOT ESTABLISHED`. Do not print a bare zero replication counter. Name the outside work that exists (see the README), and say plainly that independent scientific replication of RSI has not been obtained.
5. **Never** add sealed test data, secrets, private infrastructure details or personal contact details.
6. Files locked by an evidence package's own manifest are never edited. Explain any problem in a new note next to them.

## Before opening a pull request

```bash
python3 -I tools/check_atlas.py --update   # only if you added or changed files; then review the diff of SHA256SUMS.txt
python3 -I tools/check_atlas.py
python3 -I tools/check_links.py
```

The `verify-evidence` workflow in [`ci/verify.yml`](ci/verify.yml) runs the same checks, the HDA-1 offline verifier, the SELFMOD-1 scoring and the KSR-147 engines. It is not active yet ([ci/README.md](ci/README.md)).

## Reporting a reproduction

See [INDEPENDENT_RESEARCHER_START_HERE.md §10](INDEPENDENT_RESEARCHER_START_HERE.md#10-report-your-reproduction). Please state any affiliation with FIRME AI CORPORATION.
