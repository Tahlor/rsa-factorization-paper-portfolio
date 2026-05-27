# Working Paper

This draft is intentionally sparse until `CLAIMS.yaml` contains checked
evidence. Do not promote claims here unless they are tied to evidence or marked
as conjectural/work-in-progress.

## W01 Catalogue Evidence

The first checked evidence is
`workstreams/P048-W01-approx-phi-interval-catalogue/approx_phi_interval_catalogue.json`.
It is a deterministic CPU-local catalogue for explicitly supplied intervals
`phi_hat +/- E`. For each row, the catalogue records the induced `s=p+q`
interval, square-discriminant candidates, accepted factor pairs, direct
factor-interval enumeration counts, cap status, runtime, and a predeclared 10x
verdict.

The catalogue contains 122 rows: 120 generated balanced RSA-style semiprime
rows over bit sizes 32, 48, 64, 80, and 96, plus two valid P030 exact supplied
`phi` seed rows. It records zero generated interval-arithmetic mismatches, zero
exact-row recovery failures, and no missing direct baselines. Under the W01
finite accounting metric, 25 generated toy rows clear the 10x direct-baseline
candidate-space comparison.

This is supplied-side-information evidence only. It does not claim that public
RSA moduli leak `phi(N)`, and it does not claim a side-channel, practical RSA
break, Coppersmith/lattice speed-up, GNFS result, GPU result, or remote-compute
result.

## W02 Direct-Baseline Replay

The second checked evidence is
`workstreams/P048-W02-direct-baseline-derivation-table/direct_baseline_10x_table.json`
with derivation note
`workstreams/P048-W02-direct-baseline-derivation-table/DIRECT_BASELINE_NOTE.md`.
The W02 replay recomputes W01's direct factor interval, direct candidate-space
size, and `beats_direct_10x` verdict from W01 row fields for all 122 rows and
reports zero mismatches.

The direct baseline is derived from the supplied interval
`phi_hat +/- E`. Since `phi(N) = N - (p + q) + 1`, W01's stored bounds give
`s_low = N - phi_high + 1` and `s_high = N - phi_low + 1`. The direct baseline
then counts integer candidate smaller factors `p <= floor(sqrt(N))` induced by
the root inequalities for `x^2 - sx + N = 0` over
`s in [s_low, s_high]`.

The compact W02 table contains exactly 25 rows, all in the finite generated toy
families `generated_b32_s1`, `generated_b32_s2`, `generated_b64_s1`, and
`generated_b64_s2`. This table is a replayed direct-baseline accounting result
only; it does not add a leakage source, private-key recovery method, practical
RSA break, Coppersmith/lattice speed-up, GNFS result, GPU result, or
remote-compute result.

## Closure Note

Manager review 2026-05-22T07:32:04Z closes the active route as complete. The
paper-relevant content is the finite W01/W02 supplied approximate-`phi(N)`
side-information table and its direct-baseline derivation. No further Problem
48 solver work is open.
