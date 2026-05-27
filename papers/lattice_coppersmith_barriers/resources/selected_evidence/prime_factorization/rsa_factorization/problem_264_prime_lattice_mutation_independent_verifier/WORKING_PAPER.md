# Working Paper

This draft records only claims tied to `CLAIMS.yaml` and the W01 artifacts.

## Planned Appendix Item

P264 is scoped as an independent verifier for the prime-lattice mutation guard.
W01 produced a second checker confirming that the named P228/P250 artifacts
deny aggregate-only, replay-field-missing, relation-scarcity,
rank-threshold-only, endpoint-payload-deleted, and unsupported-lattice labels as
endpoint-permission or factor-certificate evidence, while keeping
`nontrivial_gcd_endpoint` and `replayable_relation_endpoint` as finite
positive controls only.

The checker represents all 156 P228 mutation rows exactly once and agrees with
P250 on row count, required row fields, label counts, forbidden-promotion
counters, positive-control counters, source hashes, empty blockers, and P250
Lean theorem names. It also checks P236 only as constructor-vocabulary support:
the accepted constructors match the five expected constructors, the
`P229.nonunit_gcd_endpoint -> P236.nontrivial_gcd_endpoint` alias is present,
denied buckets with accepted constructors are empty, unsupported-only public
factor promotions are empty, and no row-level P228/P236 join is inferred.

This is finite artifact reconciliation. It is not a factor discovery method,
relation-generation method, lattice-reduction improvement, GNFS improvement,
asymptotic speed-up, or practical RSA break claim.
