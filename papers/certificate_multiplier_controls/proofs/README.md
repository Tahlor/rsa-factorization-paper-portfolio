# Proof Summary

This directory contains representative copied Lean artifacts used by the paper.
The source of record remains the original evidence root:

`/home/ubuntu/Projects/prime_factorization/rsa_factorization`

## Copied Files

| Local copy | Original path | Paper role |
| --- | --- | --- |
| `P028_kN_transfer_certificate.lean` | `problem_28_multiplier_congruence_certificate_transfer/workstreams/P028-W01-kN-to-N-square-congruence-transfer/kN_transfer_certificate.lean` | Proves the `k*N` to `N` square-congruence transfer and separate gcd-branch lemmas. |
| `P132_PublicDiscoveryPermissionGate.lean` | `problem_132_factor_certificate_public_discovery_permission_lean_gate/workstreams/P132-W01-public-discovery-permission-lean-gate/PublicDiscoveryPermissionGate.lean` | Checks the vocabulary-level public-discovery permission boundary. |
| `P272_SourceUnionGuard.lean` | `problem_272_factor_certificate_source_union_lean_guard/workstreams/P272-W01-factor-certificate-source-union-lean-guard/P272SourceUnionGuard.lean` | Checks the finite source-union constructor and verdict vocabulary. |
| `P360_SourceUnionSurface.lean` | `problem_360_factor_certificate_public_private_source_union_lean_surface/workstreams/P360-W01-lean-source-union-surface/P360SourceUnionSurface.lean` | Checks the public/private source-union surface for represented mutation rows. |
| `P738_DeniedPayloadSplice.lean` | `problem_738_p679_denied_payload_splice_nonpromotion_falsifier/workstreams/P738-W01-p679-denied-payload-splice-nonpromotion-falsifier/P679DeniedPayloadSplice.lean` | Checks the denied-payload-splice nonpromotion skeleton. |

## Main Mathematical Point

The only promoted arithmetic theorem is the elementary transfer:

If `(x*x) % (k*N) = (y*y) % (k*N)`, then `(x*x) % N = (y*y) % N`.

Factor evidence needs an additional nontrivial gcd branch condition. The copied
P028 Lean file keeps those branch premises explicit.

## Boundary

These proof files support finite local checks. They do not prove a new factor
search method, a practical RSA break, or public recovery from private/factor
seeded data.
