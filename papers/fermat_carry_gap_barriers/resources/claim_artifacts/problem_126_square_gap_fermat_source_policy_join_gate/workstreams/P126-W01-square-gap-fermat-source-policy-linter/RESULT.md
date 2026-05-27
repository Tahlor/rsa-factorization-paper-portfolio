# P126-W01 Source-Policy Linter Result

Status: pass.

## Commands Run

- `python3 problem_126_square_gap_fermat_source_policy_join_gate/workstreams/P126-W01-square-gap-fermat-source-policy-linter/source_policy_linter.py --self-test`
- `python3 problem_126_square_gap_fermat_source_policy_join_gate/workstreams/P126-W01-square-gap-fermat-source-policy-linter/source_policy_linter.py --self-test --update-manifest`
- `python3 -m json.tool problem_126_square_gap_fermat_source_policy_join_gate/workstreams/P126-W01-square-gap-fermat-source-policy-linter/source_policy_verdicts.json >/dev/null`
- `python3 -m json.tool problem_126_square_gap_fermat_source_policy_join_gate/artifacts/manifest.json >/dev/null`

## Inputs

- P002: `problem_2_square_gap_residue_filters/artifacts/square_gap_filter_results.json`
- P006: `problem_6_adaptive_square_gap_filter_barrier/artifacts/adaptive_transcript_results.json`
- P009: `problem_9_fermat_gap_interval_density_barrier/artifacts/fermat_step_gap_witnesses.json`
- P025: `problem_25_balanced_gap_fermat_offset_lower_bound/workstreams/P025-W01-balanced-gap-offset-lower-bound/balanced_gap_fixtures.json`
- P067: `problem_67_supplied_balance_ratio_fermat_lower_bound/workstreams/P067-W01-supplied-balance-ratio-fermat-table/supplied_balance_ratio_fermat_table.json`
- P078: `problem_78_close_prime_square_method_first_success_lean_gate/workstreams/P078-W01-close-prime-first-success-lean-replay/p055_replay_report.json`

## Outputs

- Linter: `source_policy_linter.py`
- JSON verdict table: `source_policy_verdicts.json`
- CSV verdict table: `source_policy_verdicts.csv`
- Markdown summary: `source_policy_summary.md`

## Source Coverage

| Source | Expected rows | Observed rows |
| --- | ---: | ---: |
| P002 | 108 | 108 |
| P006 | 504 | 504 |
| P009 | 5 | 5 |
| P025 | 8 | 8 |
| P067 | 90 | 90 |
| P078 | 5 | 5 |
| Total | 720 | 720 |

## Final Verdict Counts

| Final verdict | Rows |
| --- | ---: |
| `adaptive_transcript_no_public_gain` | 504 |
| `close_prime_first_success` | 5 |
| `fermat_gap_lower_bound_witness` | 5 |
| `public_fixed_predicate_barrier` | 108 |
| `supplied_balance_ratio_endpoint` | 98 |

## Drift And Guard Totals

- Finite-claim inherited drift: 0.
- Unsupported public-speedup rows: 0.
- Supplied-source rows promoted as public speedups: 0.
- Close-prime family rows promoted as public-N shortcuts: 0.
- P006 audit-only false-negative rows are retained as `adaptive_transcript_no_public_gain`.

## Manifest Status

manifest entry matches current inputs and outputs.

## Claim Boundary

The artifact verifies only a finite source-policy classification over named
retained P002, P006, P009, P025, P067, and P078 square-gap/Fermat rows. It does
not assert new Fermat search efficiency, close-prime detection, lattice or
Coppersmith progress, GNFS progress, an asymptotic speedup, or practical RSA
breakage.

## Paper Effect

This reduces reviewer risk by separating public fixed-predicate barriers from
adaptive no-gain rows, supplied balance/ratio endpoints, and close-prime family
first-success replay under one fail-closed table.

## Manager-Ready Recommendation

Continue to a section or appendix packaging step if the manager wants this
source-policy table in the working paper; otherwise close W01 as a finite
section-support artifact.
