# KSR-160 — Integration contracts (schemas and status)

**Status: SCHEMAS IMPLEMENTED (data contracts only); the full integrated harness is PLANNED.**

This defines the shared data contracts that let KSR-153/154 feed KSR-155 (multi-generation),
KSR-156 (transfer), KSR-157 (governed cycle), KSR-158 (replication), and KSR-159 (atlas).
Each component is labelled PLANNED / IMPLEMENTED / EXECUTED.

## 1. Shared experiment-result schema (IMPLEMENTED in KSR-151..154 output)

Every KSR result JSON already emits these fields; this contract makes them uniform.

```json
{
  "schema": "cain42-rsi-experiment/1",
  "ksr": "KSR-153",
  "seed": 20261217,
  "status": "EXPLORATORY | CONFIRMATORY",
  "arms": { "<arm>": { "held_solve": 0.0, "op_cost": 0 } },
  "accepted": ["..."], "rejected": ["..."],
  "sha256": { "<file>": "<hash>" },
  "verdict": "SUPPORTED | NOT_SUPPORTED | INCONCLUSIVE"
}
```

- **EXECUTED** for KSR-152/153/154 (exploratory, seed 20261217).
- **PLANNED** to be emitted by KSR-155/156.

## 2. Generation-lineage schema (IMPLEMENTED, unused until KSR-155)

For KSR-155 G0–G4, each generation record must carry:

```json
{
  "generation": "G1",
  "parent": "G0",
  "engine_sha256": "<hash>",
  "changes": ["<accepted modification id>"],
  "rejected": ["<rejected modification id>"],
  "benchmark": { "held_solve": 0.0, "op_cost": 0 },
  "inherited_from": "G0",
  "reset_control": { "held_solve": 0.0 },
  "verification": { "clean_room": true, "sha256_match": true }
}
```

This is the data contract only; the G0–G4 experiment itself is **PLANNED** (not executed).

## 3. Evidence-record fields (IMPLEMENTED, aligns with atlas registry)

Aligned with `CLAIMS_LEDGER.json` (`cain42-rsi-atlas-registry/1`): `claim_id`, `study`,
`source`, `repository`, `evidence_url`, `own_verdict`, `preregistered`, `seal`,
`clean_room_verifier`, `independent_reproductions`, `class`.

Known defect (documented, not yet fixed): 57 of 814 claims have `class: null`.

## 4. Governed-cycle stage transitions (PLANNED)

KSR-157's OBSERVE → DIAGNOSE → HYPOTHESIZE → INVENT → IMPLEMENT → TEST → VERIFY →
ACCEPT/REJECT → RECORD → INHERIT maps onto these state values:

```
PROPOSED -> IMPLEMENTED -> TESTED -> VERIFIED -> ACCEPTED | REJECTED -> INHERITED
```

No stage transition may skip the authorization gate (MCPGate / human approval). This is
the state machine contract; wiring it to the actual gate is **PLANNED**.

## 5. Status boundary

The schemas are implemented and backward-compatible with the four executed KSR packages.
Nothing here claims the multi-generation or governed-cycle systems are built — they are
data contracts awaiting the KSR-155/157 implementations.
