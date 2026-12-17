# Lineage files

- `genesis_lineage.json`: append-only lineage of the Genesis ∞ line. Two lineages: `GENESIS-INF` (G0 = the RSI-SO-2 engine) and `GENESIS-INF-1` (G0 = the INF-1 inventor without a prior, then G1 and G2 with learned priors). `generation_id` = sha256 of the canonical record without its id. Intelligence and improver axes are kept separate, never combined. Checked by `VERIFIERS/genesis_verify.py`.
- `inf1_generations.json`: the three INF-1 records on their own.
