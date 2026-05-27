# P018-W01 Result

## Commands

- `python3 problem_18_public_relation_yield_null_model/workstreams/P018-W01-public-relation-yield-null-model/public_relation_yield_null_model.py --self-test`
- `python3 problem_18_public_relation_yield_null_model/workstreams/P018-W01-public-relation-yield-null-model/public_relation_yield_null_model.py --samples-per-bits 2 --update-manifest`
- `python3 -m json.tool problem_18_public_relation_yield_null_model/workstreams/P018-W01-public-relation-yield-null-model/public_relation_yield_null_model_results.json >/dev/null`
- `python3 -m json.tool problem_18_public_relation_yield_null_model/artifacts/manifest.json >/dev/null`

## Artifact

The workstream contains:

- `public_relation_yield_null_model.py`: pure-Python deterministic benchmark and self-test.
- `public_relation_yield_null_model_results.json`: compact per-row and aggregate results.
- `NULL_MODEL_PROOF_NOTE.md`: finite proof-note skeleton and certificate boundary.
- `RESULT.md`: this summary.

## Parameters

- Bit sizes: `32, 40, 48, 56`
- Samples per bit size: `2`
- Candidate distributions: `uniform_residue_blake2b`, `fermat_midpoint_offsets`, `public_lcg_residue`
- Candidate budget: `20,000` per sample/distribution row
- Factor-base bound: `257`
- Seed: `1801`

Private factors are used only for deterministic semiprime construction and final
audit that a reported nontrivial gcd divides `N`. Candidate distributions and
smoothness predicates use only public `N`, fixed seeds, fixed bounds, and
declared deterministic rules.

## Aggregate Relation Yield

| bits | rows | candidates | relations | rel/100k | dependencies | nontrivial gcds |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 32 | 6 | 120000 | 1589 | 1324.166667 | 1317 | 642 |
| 40 | 6 | 120000 | 151 | 125.833333 | 8 | 5 |
| 48 | 6 | 120000 | 150 | 125.000000 | 83 | 45 |
| 56 | 6 | 120000 | 26 | 21.666667 | 0 | 0 |

## Distribution-Level Notes

At 56 bits, the two hash/LCG public-residue distributions produced zero smooth
relations under the default finite parameters, while Fermat-midpoint offsets
produced 26 smooth relations but no dependency or nontrivial gcd certificate.
This supports only a finite null-model table, not a general smoothness claim.

## P003/P004 Comparison

P003-W02 reported relation-yield collapse for its prime-product multiplier proxy:
`9.670`, `1.128`, `0.174`, and `0.000` rel/100k at `32`, `40`, `48`, and
`56` bits. P004-W01 did not clear the 3x P003-W02 target at 40 or 48 bits, had
zero 56-bit relations, and recovered nontrivial factors only at 32 bits.

The W01 null-model uses a different declared finite parameter set, so it should
serve as a reusable gate in its own parameter language rather than as a direct
asymptotic comparison. A future generator should be promoted only after matching
the same bit size, factor-base bound, semiprime sample rule or declared sample
set, and candidate budget, then obtaining at least `3x` the corresponding W01
null-model relation yield plus at least one independently verified nontrivial
gcd certificate.

## Pass/Fail Criteria

Passed:

- The self-test covers deterministic semiprime generation, public distributions,
  residual computation, B-smooth factoring, parity dependency bookkeeping, and
  nontrivial gcd certificate checking on `N = 77`.
- The default run covers all required bit sizes, two samples per bit size, three
  named public distributions, fixed public parameters, and compact JSON output.
- Every recorded nontrivial gcd certificate is checked by square-congruence
  equality, nontrivial gcd bounds, `factor * cofactor == N`, and generated-factor
  audit.

## Claim Boundary

W01 supports a bounded, reproducible finite null model for the named public
candidate distributions and parameters. It does not support a practical RSA
break, an asymptotic smoothness theorem, a GNFS claim, or a hidden-leakage
relation generator.

## Paper Effect

This adds a table/proof-note/certificate-boundary artifact and reduces reviewer
risk around future public relation-generation claims. P018 should continue only
if the next order narrows the proof formalization or applies this gate to a
distinct future public generator; routine budget enlargement would not add a
stronger paper claim.
