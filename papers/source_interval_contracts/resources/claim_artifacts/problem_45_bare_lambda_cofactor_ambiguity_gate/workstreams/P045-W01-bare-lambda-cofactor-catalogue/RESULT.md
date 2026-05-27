# P045-W01 Result: Bare Lambda Cofactor Ambiguity Catalogue

## Artifact

This workstream adds a deterministic CPU-local catalogue/checker for supplied
`lambda(N)` records on small odd semiprimes.

- Script: `bare_lambda_cofactor_catalogue.py`
- Catalogue: `catalogue.json`
- P030 baseline inputs:
  - `problem_30_totient_carmichael_leak_certificate_boundary/workstreams/P030-W01-phi-lambda-bridge-certificate/fixtures.json`
  - `problem_30_totient_carmichael_leak_certificate_boundary/workstreams/P030-W01-phi-lambda-bridge-certificate/results.json`

## Commands

```bash
python3 problem_45_bare_lambda_cofactor_ambiguity_gate/workstreams/P045-W01-bare-lambda-cofactor-catalogue/bare_lambda_cofactor_catalogue.py --self-test
python3 -m json.tool problem_45_bare_lambda_cofactor_ambiguity_gate/workstreams/P045-W01-bare-lambda-cofactor-catalogue/catalogue.json >/dev/null
```

Observed self-test line:

```text
rows=604 generated_semiprimes=120 p030_replay_mismatches=0 arithmetic_mismatches=0 bare_lambda_promoted=0
```

## Catalogue Summary

The catalogue contains 604 rows:

- 4 P030 fixture replays, with zero replay mismatches against P030
  `results.json`.
- 120 generated toy odd-semiprime instances.
- 600 generated candidate rows across five source classes:
  `true_cofactor_certificate`, `small_divisor_candidate`,
  `nonsquare_discriminant_candidate`, `product_side_condition_failure`, and
  `bare_lambda_no_cofactor`.

Summary counts from `catalogue.json`:

| measure | value |
| --- | ---: |
| generated semiprimes | 120 |
| generated candidate rows | 600 |
| P030 replay rows | 4 |
| P030 replay mismatches | 0 |
| arithmetic mismatches | 0 |
| accepted certified-cofactor rows | 121 |
| accepted rows total | 122 |
| rejected rows total | 482 |
| non-P030 bare-lambda rows promoted | 0 |

Rejected reason-code totals:

| reason | count |
| --- | ---: |
| `bare_lambda_missing_cofactor` | 120 |
| `discriminant_not_square` | 241 |
| `factor_side_condition_mismatch` | 121 |

The accepted total includes the replayed P030 supplied-`phi` fixture. The
accepted certified-cofactor count includes 120 generated true-cofactor rows and
the replayed P030 `lambda_with_cofactor` fixture.

## Assumptions

- Generated rows use deterministic distinct odd-prime pairs from a compact
  bounded range and do not attempt large-`N` factoring.
- The P030 W01 validator semantics are treated as the baseline certificate
  boundary: supplied `phi(N)` is accepted when exact-D side conditions pass, and
  supplied `lambda(N)` is accepted only with a supplied cofactor `c` satisfying
  `phi = lambda*c`.
- Bare supplied `lambda(N)` rows are rejected at the certificate boundary
  because no cofactor field is supplied.

## Pass/Fail Criteria

Pass:

- The four P030 fixture rows replay with the same accepted/rejected outcomes
  and reason codes as P030 `results.json`.
- At least 100 generated toy odd-semiprime rows are covered.
- Generated rows have zero arithmetic mismatches.
- Every row has a bounded claim limit.
- No non-P030 bare-lambda row is accepted or otherwise promoted.

Fail:

- Any replayed P030 row disagrees with P030 `results.json`.
- Any generated row has an arithmetic mismatch.
- Any row lacks a bounded claim limit.
- Any output claims factor recovery from public `N` or bare `lambda(N)` alone.

## Claim Boundary

This artifact supports only a finite catalogue statement: for the generated toy
rows and replayed P030 fixtures, P030-style acceptance remains tied to supplied
`phi(N)` or supplied `lambda(N)` plus an explicit cofactor certificate. The
catalogue does not support factor recovery from public `N`, bare `lambda(N)`,
private-key recovery, practical RSA breaks, Coppersmith/lattice speed-ups, GNFS
claims, or large-`N` behavior.

## Paper Effect

This adds a compact table/note artifact for P045. It weakens any hoped-for
bare-`lambda(N)` recovery route by showing that the finite toy catalogue
promotes no bare-lambda row, while preserving P030 certified-cofactor acceptance
as the meaningful boundary. P045 should continue to one paper table/note pass if
the manager wants to integrate this boundary catalogue; it should not continue
as a new factor-recovery route.
