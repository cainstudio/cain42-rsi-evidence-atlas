# Classification matrix

Computed from `EXTERNAL_VALIDATION_REGISTRY.json` by `external_validation_check.py --write`. Do not edit by hand.

Columns: documented attempts · completed · successful · partial · failed · reported but not verified · signature verified · independence established by evidence.

| Cat. | What | Documented | Completed | Successful | Partial | Failed | Reported, unverified | Signature verified | Independence established | Entries |
|---|---|---|---|---|---|---|---|---|---|---|
| A | Outside execution of individual CAIN components (verifiers, packages) | 2 | 2 | 1 | 1 | 0 | 0 | 2 | 0 | EXT-001 (Amanda), EXT-002 (Amanda) |
| B | Outside reproduction of published benchmark results | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | none found |
| C | Outside reproduction of a specific scientific experiment | 2 | 2 | 1 | 0 | 0 | 1 | 1 | 0 | EXT-003 (unnamed reviewer, reported by FIRME AI CORPORATION), EXT-004 (Darla Brown) |
| D | Outside validation of security and cryptographic mechanisms (seals, manifests, tamper tests) | 2 | 2 | 1 | 1 | 0 | 0 | 2 | 0 | EXT-001 (Amanda), EXT-002 (Amanda) |
| E | Outside reproduction of a self-modification experiment | 1 | 1 | 1 | 0 | 0 | 0 | 1 | 0 | EXT-004 (Darla Brown) |
| F | Outside replication of a recursive self-improvement claim | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | none found |
| G | Outside scientific replication of the complete RSI system | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | none found |

One record can sit in more than one category (EXT-002 is both A and D; EXT-004 is both C and E). Do not add the rows together.
