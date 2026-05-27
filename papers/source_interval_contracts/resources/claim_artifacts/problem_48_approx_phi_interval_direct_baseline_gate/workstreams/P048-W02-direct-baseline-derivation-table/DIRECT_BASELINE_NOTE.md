# P048-W02 Direct Baseline Note

## Evidence Paths

- W01 source catalogue:
  `problem_48_approx_phi_interval_direct_baseline_gate/workstreams/P048-W01-approx-phi-interval-catalogue/approx_phi_interval_catalogue.json`
- W02 replay script:
  `problem_48_approx_phi_interval_direct_baseline_gate/workstreams/P048-W02-direct-baseline-derivation-table/replay_direct_baseline_table.py`
- W02 compact table:
  `problem_48_approx_phi_interval_direct_baseline_gate/workstreams/P048-W02-direct-baseline-derivation-table/direct_baseline_10x_table.json`

## Interval Derivation

For an RSA-style semiprime `N = pq`, with `p <= q`, the supplied side
information row gives an approximate totient interval

```text
phi_low <= phi(N) <= phi_high
```

where W01 records `phi_low = phi_hat - E` and
`phi_high = phi_hat + E`. Since

```text
phi(N) = (p - 1)(q - 1) = N - (p + q) + 1,
```

the corresponding interval for `s = p + q` is

```text
s_low  = N - phi_high + 1,
s_high = N - phi_low + 1.
```

For any fixed candidate sum `s`, candidate factors are roots of

```text
x^2 - sx + N = 0.
```

The direct baseline enumerates integer candidate smaller factors
`1 <= x <= floor(sqrt(N))` that can lie in this root interval for some
`s` in `[s_low, s_high]`. W02 recomputes the exact interval by integer
inequalities:

```text
lower = first x in [1, floor(sqrt(N))]
        with x^2 - s_high*x + N <= 0

upper = floor(sqrt(N))                  if s_low^2 <= 4N
        last x in [1, floor(sqrt(N))]
        with x^2 - s_low*x + N >= 0     otherwise
```

If `s_high^2 < 4N`, or if the integer inequalities produce no valid
endpoint, the direct interval is empty. Otherwise the direct candidate-space
size is

```text
upper - lower + 1.
```

This is the direct factor-interval baseline used by W01. It is not a
discriminant-square count; it is the number of direct candidate `p` values
induced by the same supplied approximate-`phi(N)` interval.

## Replay Result

The W02 replay recomputed the direct interval, direct candidate-space size,
and `beats_direct_10x` verdict for all 122 W01 rows from W01 row fields.
It found zero mismatches.

The compact W02 table contains exactly 25 W01 rows with
`beats_direct_10x = true`. The row families are:

| family | rows | error radii | direct/s ratio range | direct-cap rows |
| --- | ---: | --- | ---: | ---: |
| `generated_b32_s1` | 7 | 1, 2, 4, 8, 16, 32, 64 | 11.666666666666666 to 19.723076923076924 | 0 |
| `generated_b32_s2` | 4 | 8, 16, 32, 64 | 10.176470588235293 to 11.48062015503876 | 0 |
| `generated_b64_s1` | 7 | 1, 2, 4, 8, 16, 32, 64 | 100.33333333333333 to 148.93023255813952 | 1 |
| `generated_b64_s2` | 7 | 1, 2, 4, 8, 16, 32, 64 | 12.333333333333334 to 18.612403100775193 | 0 |

## Claim Boundary

W02 promotes only a replayed finite-table statement: W01's direct baseline
fields and 10x verdicts are reproducible from the stored row fields for the
122 explicitly supplied approximate-`phi(N)` interval records, and the 25
true 10x rows are the finite generated toy rows listed in the compact table.

This remains supplied-side-information evidence only. It does not show
ordinary public-`N` leakage, side-channel acquisition, Coppersmith or lattice
speed-up, GNFS relevance, GPU or remote-compute evidence, private credential
use, private-key recovery, or a practical RSA break.
