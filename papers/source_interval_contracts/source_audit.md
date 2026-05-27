# Source Audit

Paper: `source_interval_contracts`

## Promoted Claims

- P062, P075, P086, P070, and P076 support modular-square-root, CRT,
  product-residue, and nonunit-precondition barriers.
- P074 and P088 support lambda/cofactor and phi/lambda dual-source
  consistency boundaries.
- P026 supports discriminant-residue ambiguity lower bounds.
- P029, P031, and P063 support reciprocal, quotient, and interval endpoint
  contracts.
- P027 supports the leakage source taxonomy.

## Evidence Snapshot

- `resources/selected_evidence/` contains 304 selected-record evidence files.
- `resources/claim_artifacts/` contains 164 resolved proof, replay, fixture,
  report, and package files.
- `resources/selected_records.md` lists selected records and declared evidence.

## Checked External Sources

RSA, Euler phi, Carmichael-style side information, congruences, and Chinese
remaindering were checked against RSA, HAC, and Shoup.

## Excluded Claims

- No new interval-generation method is claimed.
- No hidden leakage discovery is claimed.
- No public endpoint table is claimed to factor RSA without an endpoint
  theorem or supplied nonpublic source.
