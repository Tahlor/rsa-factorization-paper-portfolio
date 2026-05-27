# P055-W01 Result

## Summary

Completed. The workstream adds a pure-Python deterministic checker/generator
and compact JSON report for the close-prime square-method Fermat gate.

The report covers five named close-prime toy family types with prime semiprime
rows:

| family | half-gap | Fermat offset | recurrence candidates | predictive x candidates | P025 lower bound |
| --- | ---: | ---: | ---: | ---: | ---: |
| constant_half_gap | 68 | 0 | 1 | 69 | 0 |
| logarithmic_half_gap | 197 | 0 | 1 | 198 | 0 |
| power_of_two_half_gap | 16433 | 8 | 9 | 16434 | 8 |
| square_root_scale_toy_half_gap | 24616 | 18 | 19 | 24617 | 18 |
| fixed_bit_window_half_gap | 32913 | 32 | 33 | 32914 | 32 |

All rows satisfy `A * A == N + h * h`, have deterministic prime factors, and
have finite candidate counts. The recurrence mode first succeeds at exactly
`k = A - ceil_sqrt(N)` on every row, so the tested recurrence is the inclusive
Fermat replay sequence. The predictive `x`-scan uses only predeclared public
family caps, scans from `x = 0`, and succeeds only when it reaches the true
half-gap; it is not a strict candidate-count reduction over Fermat on any row.

## Artifacts

- `close_prime_square_gate.py`: deterministic CPU-local generator/checker.
- `close_prime_square_gate_report.json`: compact report with row-level schema,
  candidate counts, certificates, decisions, evidence paths, and claim limits.

## Commands Run

```bash
python3 problem_55_close_prime_square_method_fermat_gate/workstreams/P055-W01-close-prime-square-method-fermat-gate/close_prime_square_gate.py --self-test
python3 problem_55_close_prime_square_method_fermat_gate/workstreams/P055-W01-close-prime-square-method-fermat-gate/close_prime_square_gate.py --update-manifest
python3 -m json.tool problem_55_close_prime_square_method_fermat_gate/workstreams/P055-W01-close-prime-square-method-fermat-gate/close_prime_square_gate_report.json >/dev/null
python3 -m json.tool problem_55_close_prime_square_method_fermat_gate/artifacts/manifest.json >/dev/null
```

## Pass/Fail Criteria

Passed:

- At least five named close-prime family types are covered.
- Every row is a deterministic prime semiprime row.
- Every square-gap certificate passed.
- Every recurrence decision is compared to the exact Fermat offset baseline.
- Every predictive x-scan range is finite, predeclared, and does not seed from
  `p`, `q`, `h`, a factor interval, or recovered factors.
- Zero strict reductions over inclusive Fermat replay were reported.

## Claim Boundary

The supported result is bounded to this deterministic toy-family artifact. It
does not support a practical RSA break, RSA-100/RSA-challenge factorization
claim, average-case RSA claim, prime-distribution theorem, hidden leakage claim,
GNFS tuning, Coppersmith/lattice speed-up, GPU claim, or remote-compute claim.

## Paper Effect

This weakens the motivating square-method route as an independent factoring
mechanism. W01 supports closing P055 as Fermat-equivalent/no-strict-reduction
for the tested recurrence and public predictive x-scan gate, unless a manager
requires a separate manuscript-packaging turn.
