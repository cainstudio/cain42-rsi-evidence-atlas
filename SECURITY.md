# Security policy

This repository holds research documents and small, standard-library verification scripts. It runs no service.

**To report a vulnerability or an exposed secret**, do not put the details in a public issue. GitHub private vulnerability reporting is **not yet enabled** on this repository; a maintainer must turn it on (Settings → Code security). Until then, open an issue titled `Private contact request` that contains **no details**, and a maintainer will reply with a private channel.

Examples in scope:

- a credential, private key or token found in any CAIN-42 public repository;
- a sealed held-out test set or protected re-check secret published by mistake;
- a verifier that can be made to report PASS on tampered evidence.

**Integrity reports** (a hash that does not match, or a number that does not match its source) are not security issues. Please open a normal issue for those, because they belong in the public record.

No certification, compliance audit or external security audit of CAIN-42 is claimed.
