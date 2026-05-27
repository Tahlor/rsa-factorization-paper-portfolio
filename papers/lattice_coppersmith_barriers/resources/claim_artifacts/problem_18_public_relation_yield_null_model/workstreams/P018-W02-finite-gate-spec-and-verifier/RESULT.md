# P018-W02 Result

## Commands

- `python3 problem_18_public_relation_yield_null_model/workstreams/P018-W02-finite-gate-spec-and-verifier/finite_gate_checker.py --w01-json problem_18_public_relation_yield_null_model/workstreams/P018-W01-public-relation-yield-null-model/public_relation_yield_null_model_results.json --manifest problem_18_public_relation_yield_null_model/artifacts/manifest.json --spec problem_18_public_relation_yield_null_model/workstreams/P018-W02-finite-gate-spec-and-verifier/FINITE_GATE_SPEC.json`
- `python3 problem_18_public_relation_yield_null_model/workstreams/P018-W02-finite-gate-spec-and-verifier/finite_gate_checker.py --self-test`
- `python3 -m json.tool problem_18_public_relation_yield_null_model/workstreams/P018-W02-finite-gate-spec-and-verifier/FINITE_GATE_SPEC.json >/dev/null`

## Artifact

The workstream contains:

- `FINITE_GATE_SPEC.json`: compact machine-readable finite gate spec for the W01
  parameters, public candidate distributions, relation predicate, aggregate
  yields, and promotion rule.
- `finite_gate_checker.py`: independent CPU-local checker for W01 JSON
  parameters, row counts, recomputed aggregate yields, W01 manifest SHA256
  digests, public-field gcd certificates, and future-row gate arithmetic.
- `RESULT.md`: this summary.

## Checker Result

The checker passed against the current W01 result JSON and manifest. It checked
four W01 manifest artifacts by SHA256, recomputed and matched the W01 aggregate
relation yields, and independently checked 45 recorded public gcd certificates.
Eight rows record additional capped certificates; W01 stores only the first five
certificates per row, so W02 verifies every certificate present in the JSON and
does not claim to verify capped certificates whose public fields are absent.

Reported aggregate relation yields per 100k candidates:

| bits | rel/100k |
| ---: | ---: |
| 32 | 1324.166667 |
| 40 | 125.833333 |
| 48 | 125.000000 |
| 56 | 21.666667 |

## Gate Fixture

The `--self-test` mode demonstrates a 40-bit future-generator fixture that
passes the finite gate at `378.0` relations per 100k with one checked
nontrivial gcd certificate, and a matching fixture that fails below the `3x`
threshold and with no checked certificate.

## Claim Boundary

W02 supports a reusable finite promotion gate for the named W01 parameter set.
The gate requires matching bit size, candidate budget, factor-base bound, public
candidate rules, at least `3x` the matching W01 aggregate relation yield, and at
least one independently checked nontrivial gcd certificate. W02 does not add a
new relation generator, enlarge W01 budgets, verify capped certificates whose
public fields are not present, prove an asymptotic smoothness theorem, or claim
a practical RSA break.

## Paper Effect

This completes the narrow gate-packaging step requested by the manager review.
No checker/spec blocker remains. P018 can close as a completed reusable finite
gate after manager review, unless a separate future work order introduces a
distinct public relation generator to compare against this gate.
