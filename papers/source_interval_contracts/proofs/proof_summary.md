# Proof Summary

The proof surface is a collection of endpoint contracts. Each promoted claim
keeps three items together: the source of the row, the compatibility
preconditions, and the endpoint theorem or finite replay that justifies the
claim.

## Proof Surfaces

- Modular square-root rows require explicit branch and CRT preconditions:
  P062 gives finite public-predicate non-singleton witnesses; P075 composes two
  branch rows through a product modulus; P086 separates coprime CRT ambiguity
  from nonunit direct-gcd rows.
- Product-residue rows require the unit/nonunit boundary: P070 checks a finite
  non-singleton public product-residue predicate, and P076 records that
  `gcd(N,M)>1` rows are direct gcd baselines rather than residue leakage.
- Lambda and phi/lambda rows require source labels and finite cofactor
  candidate boundaries: P074 checks supplied lambda/cofactor rows, while P088
  accepts only rows with explicit phi, lambda, and cofactor consistency.
- Discriminant rows stay at the candidate-discriminant level unless square,
  parity, and multiplication conditions are also supplied: P026 gives both a
  finite witness family and a Lean witness-form non-singleton theorem.
- Interval rows require the actual interval, its source, and an endpoint rule
  that turns the interval into checked candidates: P029 supplies reciprocal and
  quotient floor/product bounds, P031 supplies the square-root-free endpoint
  conversion, and P063 packages band/range composition kernels.
- Source labels are themselves checked artifacts: P027 classifies 40 source
  templates with zero mismatches and assigns the correct baseline or stop rule.

Representative copied artifacts:

- `resources/claim_artifacts/problem_62_modular_sqrt_lift_ambiguity_lean_gate/`
- `resources/claim_artifacts/problem_74_lambda_cofactor_divisor_set_formal_gate/`
- `resources/claim_artifacts/problem_88_phi_lambda_dual_source_consistency_gate/`
- `resources/claim_artifacts/problem_29_reciprocal_quotient_interval_exactness_theorem/`
- `resources/claim_artifacts/problem_31_quotient_square_root_endpoint_kernel/`
- `resources/claim_artifacts/problem_63_reciprocal_quotient_interval_composition_kernel/`
- `resources/claim_artifacts/problem_27_leakage_source_taxonomy_gate/`
