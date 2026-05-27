# P048-W01 Approximate Phi Interval Catalogue Result

## Artifact

This workstream adds a deterministic pure-Python harness and compact JSON
catalogue for explicitly supplied intervals `phi_hat +/- E`.

- Harness: `approx_phi_interval_catalogue.py`
- Catalogue: `approx_phi_interval_catalogue.json`
- Work order: `P048-W01-approx-phi-interval-catalogue`

The harness uses exact integer arithmetic only.  For each row it computes
`phi_low = phi_hat - E`, `phi_high = phi_hat + E`, the induced
`s = p + q` interval `[N - phi_high + 1, N - phi_low + 1]`, enumerates
square discriminants `D = s^2 - 4N`, and compares that finite search with
direct factor-interval enumeration over the same `s` interval.

## Parameters

- Seed: `20260522`
- Generated bit sizes: `32, 48, 64, 80, 96`
- Generated samples per bit size: `3`
- Error radii per generated sample: `0, 1, 2, 4, 8, 16, 32, 64`
- Direct enumeration cap: `10000`
- 10x metric: a row is marked `beats_direct_10x` only when the
  discriminant-square path recovers a factor pair and
  `direct_candidate_space_size >= 10 * s_values_tested`.

## Commands

```bash
python3 problem_48_approx_phi_interval_direct_baseline_gate/workstreams/P048-W01-approx-phi-interval-catalogue/approx_phi_interval_catalogue.py --self-test
python3 problem_48_approx_phi_interval_direct_baseline_gate/workstreams/P048-W01-approx-phi-interval-catalogue/approx_phi_interval_catalogue.py
python3 -m json.tool problem_48_approx_phi_interval_direct_baseline_gate/workstreams/P048-W01-approx-phi-interval-catalogue/approx_phi_interval_catalogue.json >/dev/null
```

All three commands passed on this CPU-only host.

## Catalogue Summary

The generated catalogue reports:

| field | value |
| --- | ---: |
| total rows | 122 |
| generated rows | 120 |
| valid P030 seed rows | 2 |
| P030 negative controls recorded separately | 2 |
| generated interval-arithmetic mismatches | 0 |
| exact-row recovery failures | 0 |
| missing direct baselines | 0 |
| direct-cap-exceeded rows | 1 |
| rows beating direct by the 10x metric | 25 |

Valid P030 seed rows are `valid_phi_33` and
`valid_lambda_cofactor_65`, both included as exact `E=0` supplied-phi rows.
The invalid P030 fixtures are not used as seed rows; they are recorded under
`negative_controls`.

Rows clearing the 10x accounting metric occur only in finite generated toy
families:

| bit size | rows | 10x rows | direct-cap rows | max direct/s ratio |
| ---: | ---: | ---: | ---: | ---: |
| 32 | 24 | 11 | 0 | 19.723 |
| 48 | 24 | 0 | 0 | 8.876 |
| 64 | 24 | 14 | 1 | 148.930 |
| 80 | 24 | 0 | 0 | 2.767 |
| 96 | 24 | 0 | 0 | 2.721 |

The named 10x families are generated sample families
`generated_b32_s1`, `generated_b32_s2`, `generated_b64_s1`, and
`generated_b64_s2` at the radii recorded in the JSON catalogue.  The single
direct-cap row is `generated_b64_s1_E64`; its exact direct candidate-space size
is still recorded, while direct divisibility testing is capped as declared.

## Claim Boundary

This artifact supports only a finite catalogue claim about explicitly supplied
approximate `phi(N)` interval records and their exact direct factor-interval
baseline.  It does not show that ordinary RSA moduli leak `phi(N)`, does not
collect side-channel information, and does not claim a Coppersmith/lattice
speed-up, GNFS relevance, GPU result, remote-compute result, private-key
recovery, or practical RSA break.

## Paper Effect

The result adds the first W01 table/baseline artifact for Problem 48.  It
reduces the reviewer risk that discriminant-square candidates are being counted
against a different search space, because every row carries the induced
direct-factor interval, direct candidate count, cap status, and 10x verdict.
