# P008-W01 Result: Carry-Window Propagation Benchmark

## Command Summary

Run on CPU only, with no external SAT/SMT solver, GPU, paid API, or remote
accelerator.

- `python3 problem_8_carry_propagation_window_barrier/workstreams/P008-W01-carry-window-propagation-benchmark/carry_window_benchmark.py --self-test`
- `python3 problem_8_carry_propagation_window_barrier/workstreams/P008-W01-carry-window-propagation-benchmark/carry_window_benchmark.py --bits 16,17,18 --windows 1,2,3,4`
- `python3 -m json.tool problem_8_carry_propagation_window_barrier/workstreams/P008-W01-carry-window-propagation-benchmark/carry_window_results.json >/dev/null`
- `python3 -m json.tool problem_8_carry_propagation_window_barrier/artifacts/manifest.json >/dev/null`

## Assumptions

The benchmark uses generated balanced prime semiprimes with deterministic seed
`20260521`. Factors have equal bit length, are odd, and have top bit 1. The
propagation rule receives only public `N`, public `N` bits, odd-factor domains,
top-bit domains, and integer carry domains. Generated true factors are stored
only for validation of inferred singleton correctness.

Named rule: **WECP-w**, Windowed Exact Carry Projection. For each contiguous
multiplication-column window of width `w`, the script enumerates all
assignments to factor bits appearing in that window and compatible carry values
under the current domains, projects allowed values back to factor-bit and carry
domains, and repeats to a fixpoint.

## Summary Table

| N bits | sample | w | baseline inferred bits | window inferred bits | additional fraction | contradictions | entropy proxy | singleton agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 16 | 0 | 1 | 4 | 4 | 0.000 | 0 | 12.0 | true |
| 16 | 0 | 2 | 4 | 4 | 0.000 | 0 | 12.0 | true |
| 16 | 0 | 3 | 4 | 4 | 0.000 | 0 | 12.0 | true |
| 16 | 0 | 4 | 4 | 4 | 0.000 | 0 | 12.0 | true |
| 17 | 0 | 1 | 4 | 4 | 0.000 | 0 | 14.0 | true |
| 17 | 0 | 2 | 4 | 4 | 0.000 | 0 | 14.0 | true |
| 17 | 0 | 3 | 4 | 4 | 0.000 | 0 | 14.0 | true |
| 17 | 0 | 4 | 4 | 4 | 0.000 | 0 | 14.0 | true |
| 18 | 0 | 1 | 4 | 4 | 0.000 | 0 | 14.0 | true |
| 18 | 0 | 2 | 4 | 4 | 0.000 | 0 | 14.0 | true |
| 18 | 0 | 3 | 4 | 4 | 0.000 | 0 | 14.0 | true |
| 18 | 0 | 4 | 4 | 4 | 0.000 | 0 | 14.0 | true |

The complete row table, runtimes, samples, and ambiguity witnesses are in
`carry_window_results.json` and `carry_window_summary.csv`.

## Bounded Outcome

For the deterministic generated samples at total `N` bit sizes 16, 17, and 18,
WECP-w at fixed widths 2, 3, and 4 inferred zero additional factor bits over the
width-1 baseline. This is below the 25 percent additional-bit threshold. Every
inferred singleton matched the generated true factor orientation for these
rows, and no row recorded a contradiction.

The ambiguity audit in `carry_window_results.json` records representative local
windows with at least two compatible completions. These witnesses support the
next step being a finite-window ambiguity barrier note rather than a positive
side-information bridge.

## Claim Boundary

This artifact does not claim an RSA break, a SAT-solving result, a GNFS result,
a Coppersmith follow-up, or a theorem for all fixed windows. It only verifies
the small-instance WECP-w benchmark outcome recorded above.
