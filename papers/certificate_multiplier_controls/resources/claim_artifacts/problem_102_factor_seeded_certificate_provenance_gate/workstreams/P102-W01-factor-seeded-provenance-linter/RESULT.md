# P102-W01 Result: Factor-Seeded Certificate Provenance Linter

## Summary

Completed. The workstream adds a deterministic CPU-local Python linter, a fixed
provenance label/reason-code specification, and a compact JSON report for the
named finite P090/P091/P011/P030 source rows.

The artifact classifies retained factor-bearing rows as verification-only
supplied factors, independent relation endpoints, or explicit side-information
certificates. It records zero public-search evidence rows in this source set.

## Commands Run

```bash
python3 problem_102_factor_seeded_certificate_provenance_gate/workstreams/P102-W01-factor-seeded-provenance-linter/factor_seeded_provenance_linter.py --self-test
python3 -m py_compile problem_102_factor_seeded_certificate_provenance_gate/workstreams/P102-W01-factor-seeded-provenance-linter/factor_seeded_provenance_linter.py
python3 -m json.tool problem_102_factor_seeded_certificate_provenance_gate/workstreams/P102-W01-factor-seeded-provenance-linter/provenance_linter_report.json >/dev/null
python3 problem_102_factor_seeded_certificate_provenance_gate/workstreams/P102-W01-factor-seeded-provenance-linter/factor_seeded_provenance_linter.py --self-test --update-manifest
python3 -m json.tool problem_102_factor_seeded_certificate_provenance_gate/artifacts/manifest.json >/dev/null
```

The self-test wrote
`workstreams/P102-W01-factor-seeded-provenance-linter/provenance_linter_report.json`
and reported `status=passed`, `row_count=23`, `mismatch_total=0`, and
`unsupported_public_factor_rows=0`.

## Coverage

| source slice | rows |
| --- | ---: |
| P090 factor-seeded controls | 5 |
| P091 payload fixtures | 10 |
| P011 accepted fixtures plus rejected direct product | 4 |
| P030 fixtures | 4 |
| total | 23 |

## Provenance Label Counts

| label | rows |
| --- | ---: |
| `verification_only_supplied_factor` | 10 |
| `independent_relation_endpoint` | 7 |
| `explicit_side_information_certificate` | 6 |
| `public_search_evidence` | 0 |

## Reason-Code Counts

Counts include secondary reason codes when a row retains more than one relevant
field class.

| reason code | rows |
| --- | ---: |
| `direct_product_witness` | 4 |
| `exact_d_lambda_cofactor_endpoint` | 1 |
| `exact_d_phi_endpoint` | 5 |
| `factor_seeded_window_policy_inputs` | 5 |
| `square_congruence_gcd_endpoint` | 7 |
| `supplied_factor_cofactor_fields` | 8 |
| `supplied_p_q_endpoints` | 11 |
| `upstream_rejected` | 13 |
| `public_no_retained_factor_fields` | 0 |

`public_no_retained_factor_fields` is declared by the specification but unused
because the W01 source set contains no retained public-search rows without
factor-bearing fields.

## Pass/Fail Status

Passed.

- Upstream expected/observed outcome drift: 0.
- P102 expected/observed provenance mismatches: 0.
- Rows with retained factor-bearing fields: 23.
- Rows permitted as discovery evidence: 0.
- Factor-bearing rows labelled `public_search_evidence`: 0.
- Accepted/discovery-labelled factor-bearing public-search violations: 0.

## Manifest Status

The P102 artifact manifest was refreshed with W01 output paths, input paths,
command lines, row counts, mismatch totals, unsupported-claim guard totals, and
SHA256 digests using:

```bash
python3 problem_102_factor_seeded_certificate_provenance_gate/workstreams/P102-W01-factor-seeded-provenance-linter/factor_seeded_provenance_linter.py --self-test --update-manifest
```

## Claim Boundary

The supported claim is finite provenance accounting only: the linter classifies
23 named retained source rows from P090, P091, P011, and P030 with zero
upstream expected-outcome drift and zero public-search labels on factor-bearing
rows. It does not discover factors, generate relations, detect hidden leakage,
improve asymptotic or practical factorization, tune GNFS/Coppersmith/lattice
methods, or support a practical RSA break.

## Paper Effect

This reduces reviewer risk for P102 by creating the first machine-readable gate
that separates supplied-factor verification and supplied side-information
certificates from public factor-discovery evidence.

## Recommendation

Continue. A next bounded step could package the finite table into the working
paper or add another source-family fixture only if it preserves the same
fail-closed provenance boundary.
