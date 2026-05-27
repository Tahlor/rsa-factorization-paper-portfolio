# P116-W01 Result: Multiplier-Fermat Source-Policy Join Linter

Completed: 2026-05-22T22:25:46Z

## Status

Pass. The workstream contains a deterministic CPU-local pure-Python linter, a
compact JSON report, and a CSV source-policy matrix. The linter validates the
P105 multiplier report and P111 endpoint report before emitting the P116 join.

## Commands

- `python3 problem_116_multiplier_fermat_offset_source_policy_join_gate/workstreams/P116-W01-multiplier-fermat-source-policy-join-linter/multiplier_fermat_source_policy_join_linter.py --self-test`
- `python3 problem_116_multiplier_fermat_offset_source_policy_join_gate/workstreams/P116-W01-multiplier-fermat-source-policy-join-linter/multiplier_fermat_source_policy_join_linter.py --write-json`
- `python3 problem_116_multiplier_fermat_offset_source_policy_join_gate/workstreams/P116-W01-multiplier-fermat-source-policy-join-linter/multiplier_fermat_source_policy_join_linter.py --write-json --update-manifest`
- `python3 -m json.tool problem_116_multiplier_fermat_offset_source_policy_join_gate/workstreams/P116-W01-multiplier-fermat-source-policy-join-linter/multiplier_fermat_source_policy_join_report.json >/dev/null`
- `python3 -m json.tool problem_116_multiplier_fermat_offset_source_policy_join_gate/artifacts/manifest.json >/dev/null`

## Source Coverage

The report validates P105 before joining:

| P105 source quantity | Count |
| --- | ---: |
| P033 fixture rows | 12 |
| P033 emitted precondition rows | 5 |
| P034/P069 aggregate joined rows | 240 |
| selected square-found retained rows | 51 |

P105 inherited expected-outcome drift counts are all zero, and the
transfer-only exact-label violation count is zero.

The report validates P111 before joining:

| P111 source quantity | Count |
| --- | ---: |
| P092 policy specs | 45 |
| generated endpoint variants | 405 |
| endpoint-source mismatches | 0 |
| public strict-reduction flags | 0 |
| supplied-window strict reductions | 36 |
| factor-seeded rejections | 90 |

## Joined Verdict Counts

The matrix is a source-class join only. No row-level key exists between P105
multiplier rows and P111 endpoint variants, so every matrix row records the
blocker note `row_level_join_not_available`.

| Joined verdict | Matrix rows |
| --- | ---: |
| `exact_offset_fixture` | 1 |
| `public_inclusive_baseline` | 1 |
| `transfer_only_not_fermat_endpoint` | 2 |
| `parity_obstruction` | 2 |
| `scan_cap_exhausted` | 2 |
| `supplied_window_endpoint` | 5 |
| `factor_seeded_endpoint` | 5 |
| `row_level_join_not_available` | 2 |
| `unsupported_public_strict_reduction` | 0 |

Public-accounting-eligible source-class rows: 2. Public strict-reduction
allowed rows: 0. Supplied-window rejection rows: 5. Factor-seeded rejection
rows: 5. Fail-closed guard violations: 0.

## Manifest Status

`artifacts/manifest.json` records the script, JSON report, CSV matrix, result
note, command lines, source input paths, parameters, source-class counts, guard
totals, and SHA256 digests.

## Claim Boundary

The checked claim is limited to a finite source-class matrix over retained
P105 multiplier payload classes and P111 Fermat endpoint source-policy labels
for toy RSA-style semiprimes. The artifact does not provide a row-level join,
new multiplier scan, endpoint benchmark, public strict Fermat reduction,
asymptotic speed-up, public-N factoring method, or practical RSA break.

## Paper Effect And Recommendation

This reduces reviewer risk by making the source-policy boundary explicit:
transfer-only multiplier evidence, supplied-window endpoint evidence,
factor-seeded endpoint evidence, parity obstructions, and scan-cap-exhausted
rows are not promoted into public strict Fermat reductions.

Recommendation: close after manager review as a bounded source-policy table.
The only recorded gap is that row-level provenance is not present in the P105
and P111 artifacts; W01 records that as `row_level_join_not_available` rather
than inventing keys.
