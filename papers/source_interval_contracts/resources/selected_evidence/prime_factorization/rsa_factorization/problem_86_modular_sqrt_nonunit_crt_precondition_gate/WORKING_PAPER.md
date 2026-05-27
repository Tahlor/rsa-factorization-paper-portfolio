# Working Paper

## Current Evidence

W01 supplies a finite, generated-table precondition gate for the public
modular-square-root predicate. The checked table contains 44 toy RSA-style
semiprime rows: 24 coprime CRT rows classified as
`coprime_crt_sqrt_branch_ambiguity` and 20 nonunit rows classified as
`nonunit_direct_gcd_baseline`, with zero classification mismatches.

For each sample, the replay uses the Fermat midpoint identity
`a^2 = N + g^2` as the source of the true public-square-root predicate residue.
Coprime rows verify component public-predicate witnesses and distinct CRT
product branches under `gcd(N, M1*M2) = 1`. Nonunit rows verify that
`d = gcd(N, M)` satisfies `1 < d`, `d | N`, and `d | M`; these rows are direct
gcd/divisibility baselines, not square-root leakage examples.

Lean checks two supporting gcd precondition theorem names in
`SqrtNonunitCrtPreconditionGate.lean`. The claim remains limited to the finite
table and elementary gcd boundary recorded in `CLAIMS.yaml`.
