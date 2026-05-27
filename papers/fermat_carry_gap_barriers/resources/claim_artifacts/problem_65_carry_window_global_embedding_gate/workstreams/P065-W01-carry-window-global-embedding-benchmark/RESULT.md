# P065-W01 Result

## Commands

- `python3 problem_65_carry_window_global_embedding_gate/workstreams/P065-W01-carry-window-global-embedding-benchmark/carry_window_global_embedding_benchmark.py --self-test`
- `python3 problem_65_carry_window_global_embedding_gate/workstreams/P065-W01-carry-window-global-embedding-benchmark/carry_window_global_embedding_benchmark.py --write-json`
- `python3 -m json.tool problem_65_carry_window_global_embedding_gate/workstreams/P065-W01-carry-window-global-embedding-benchmark/carry_window_global_embedding_report.json >/dev/null`
- `python3 -m json.tool problem_65_carry_window_global_embedding_gate/artifacts/manifest.json >/dev/null`

## Artifact

- `carry_window_global_embedding_benchmark.py`
- `carry_window_global_embedding_report.json`
- `SUMMARY.md`

The benchmark generated six balanced odd semiprime samples: two each at total
bit sizes 24, 32, and 40. For each sample it checked window starts 0 through 6,
local widths 3, 4, and 5, and the two P008 completions. This produced 252
variant rows, covering 126 unique prefix/window placements.

Traversal uses only public `N`, equal balanced factor bit-length bounds, odd
low bits, top-bit constraints, and the exact schoolbook carry recurrence.
Generated true factors are used only for sample construction and containment
audits; the report records `true_factor_pair_used_for_pruning: false` in every
row.

## Pass/Fail Criteria

- Minimum row coverage: passed, 252 rows.
- Arithmetic consistency mismatch count: passed, 0.
- Generated true factor containment in public outgoing states: passed, 0 lost
  rows.
- Fixed failure vocabulary: passed; every row uses one of the required reasons.
- Public-prefix versus duplicate-local separation: passed; survivor rows are
  explicitly labeled by `duplicate_lower_bit_p008_only` and
  `real_adjacent_prefix_check`.

## Aggregate Outcome

| metric | value |
|---|---:|
| rows | 252 |
| public P008-pattern rows | 30 |
| survivor rows | 4 |
| nonduplicate adjacent public survivor rows | 0 |
| duplicate lower-bit survivor rows | 4 |
| arithmetic consistency mismatches | 0 |
| true-factor outgoing containment losses | 0 |

| failure reason | rows |
|---|---:|
| `public_window_bits_mismatch` | 222 |
| `incoming_prefix_empty` | 0 |
| `left_boundary_carry_mismatch` | 20 |
| `window_equation_mismatch` | 6 |
| `right_boundary_carry_mismatch` | 0 |
| `top_bit_filter` | 0 |
| `factor_derived_only` | 0 |
| `survived_public_prefix` | 4 |

The four survivor rows are all window start 0, width 3, completion A/B rows for
`bits24_sample0` and `bits32_sample1`. They are exactly lower-bit P008-style
local witnesses and do not exercise an adjacent global prefix check.

## Claim Boundary

This artifact supports only a bounded statement about the named P065-W01
fixtures: in this deterministic 24/32/40-bit benchmark, no P008 completion
survived a real adjacent P021-style public prefix check. The only survivals are
duplicate lower-bit P008 rows at window start 0. The result does not claim a
general theorem, factor recovery, a practical RSA break, SAT/SMT behavior,
Coppersmith/lattice behavior, GNFS tuning, or any benchmark-leaderboard result.

## Paper Effect

P065-W01 does not add a finite positive bridge table beyond P008/P021/P060. It
supports closure or deprecation of this route as duplicate or non-embeddable
for the checked fixtures, subject to manager review.
