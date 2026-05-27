# Proof Summary

The main proof surface is P028.

1. If `x^2 == y^2 (mod k*N)`, then `x^2 == y^2 (mod N)` because every multiple
   of `k*N` is a multiple of `N`.
2. If the transferred congruence is paired with a branch gcd strictly between
   `1` and `N`, that gcd is a nontrivial factor of `N`.
3. The control papers add source and payload guards before this theorem can be
   used.

Representative copied artifacts:

- `P028_kN_transfer_certificate.lean`
- `P132_PublicDiscoveryPermissionGate.lean`
- `P272_SourceUnionGuard.lean`
- `P360_SourceUnionSurface.lean`
- `P738_DeniedPayloadSplice.lean`

The copied Lean files are representative proof artifacts. The source of record
is still the original evidence tree under
`/home/ubuntu/Projects/prime_factorization/rsa_factorization`. The demo scripts
are explanatory smoke checks only.
