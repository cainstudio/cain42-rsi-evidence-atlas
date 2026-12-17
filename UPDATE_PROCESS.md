# Update process (continuous evidence discovery)

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

When a CAIN-42 experiment finishes:

1. Add a row to `sources/audits.json`: its claim id, repository, commit, result and class, with a reason. **Never promote on a README label or a title.**
2. Run its standalone verifier and save the report under `REPRODUCTIONS/`.
3. Rebuild: `python3 -I tools/build_registry.py <census dir> <HQ registry> <genesis ledger> sources/sources_meta.json .` then `python3 -I tools/make_atlas.py .` then `python3 -I tools/check_atlas.py --update`.
4. Add a CHANGELOG entry; commit; tag a new version.
5. To catch new repositories: rerun `tools/flags.py` over a fresh scan. Any tier A repository with no claim row must get one.

Corrections are additive. A superseded classification stays in git history and is named in the CHANGELOG.
