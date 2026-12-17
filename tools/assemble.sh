#!/bin/bash
# Rebuild the atlas folder from sources. Deterministic; no network.
set -e; W=/root/cain-work/atlas-b08152-20261217; A=$W/atlas; cd $W
python3 -I build_registry.py src/census src/EXPERIMENT_REGISTRY.json src/genesis_ledger.json sources_meta.json out > /dev/null
find $A -mindepth 1 -maxdepth 1 ! -name .git -exec rm -rf {} +
mkdir -p $A/{sources/census,tools,VERIFIERS,REPRODUCTIONS,GENERATIONS,inventory}
cp out/COMPLETE_EVIDENCE_INDEX.json out/COMPLETE_EVIDENCE_INDEX.csv $A/
cp coverage/REPOSITORY_COVERAGE.json coverage/COMPLETE_REPOSITORY_INVENTORY.md $A/
cp coverage/repo_flags.jsonl coverage/tier_A_candidates.txt $A/inventory/
cp coverage/flags.py coverage/make_inventory_md.py build_registry.py make_atlas.py check_atlas.py assemble.sh $A/tools/
cp audits.json sources_meta.json $A/sources/; cp src/census/*.json $A/sources/census/; cp src/EXPERIMENT_REGISTRY.json src/genesis_ledger.json $A/sources/
cp /root/cain-work/genesis-infinity-20261217/verifier/genesis_verify.py /root/cain-work/genesis-infinity-20261217/verifier/inf1_verify.py /root/cain-work/rsi-proof-20261217/handover/verifier/protected_eval.py $A/VERIFIERS/
cp repro/inf1_reports/inf1.txt $A/REPRODUCTIONS/GENESIS-INF-1_third_path_inf1_verify.txt
cp repro/inf1_reports/inf1.json $A/REPRODUCTIONS/GENESIS-INF-1_third_path_inf1_verify.json
cp /root/cain-work/genesis-infinity-20261217/verifier/reports/so2.txt $A/REPRODUCTIONS/RSI-SO-2_standalone_verifier.txt
cp /root/cain-work/genesis-infinity-20261217/verifier/reports/tamper.txt $A/REPRODUCTIONS/RSI-SO-2_verifier_tamper_tests.txt
if [ -f repro/improver1_verify_rerun_5001.txt ]; then cp repro/improver1_verify_rerun_5001.txt $A/REPRODUCTIONS/IMPROVER-1_verify_rerun_5001.txt; fi
cp repro/inf1_ledger/lineage.json $A/GENERATIONS/genesis_lineage.json
cp repro/inf1_ledger/inf1_generations.json $A/GENERATIONS/
cp repro/link_check.txt $A/REPRODUCTIONS/evidence_link_check_2026-12-17.txt
python3 -I make_atlas.py $A narrative ${IMP1_SEED:-5001}
python3 -I -B $A/EXTERNAL_VALIDATION/external_validation_check.py
python3 -I $A/tools/check_atlas.py --update > /dev/null 2>&1 || true
python3 -I $A/tools/check_atlas.py
