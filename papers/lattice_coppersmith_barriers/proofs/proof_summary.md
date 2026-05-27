# Proof Summary

The main proof idea is endpoint retention.

1. Coppersmith-style claims need theorem-compatible inputs: polynomial,
   modulus, bound, source, and witness payload.
2. Relation dependencies need retained rows and a dependency mask whose product
   creates a square congruence modulo `N`.
3. The square congruence is still only a certificate after a nontrivial gcd
   branch is checked.

Representative copied artifacts:

- `resources/claim_artifacts/problem_85_coppersmith_template_support_readiness_gate/`
- `resources/claim_artifacts/problem_23_multi_relation_dependency_certificate_kernel/`
- `resources/claim_artifacts/problem_36_relation_matrix_rank_threshold_gate/`
- `resources/claim_artifacts/problem_72_cfrac_denominator_free_equivalence_gate/`
- `resources/claim_artifacts/problem_436_prime_lattice_positive_control_dependency_corpus/`
