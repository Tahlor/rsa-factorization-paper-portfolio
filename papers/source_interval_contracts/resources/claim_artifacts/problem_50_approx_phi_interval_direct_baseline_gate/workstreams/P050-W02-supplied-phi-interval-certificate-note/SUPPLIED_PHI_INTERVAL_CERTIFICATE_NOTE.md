# Supplied Phi Interval Certificate Note

Work order: `P050-W02-supplied-phi-interval-certificate-note`

Evidence source for finite empirical statements:
`problem_50_approx_phi_interval_direct_baseline_gate/workstreams/P050-W01-approx-phi-interval-catalogue/approx_phi_interval_catalogue.json`.

## Scope

This note concerns RSA-style semiprimes `N = pq` with positive integer factors
`p` and `q`, and with an explicitly supplied closed interval `[L, U]` asserted
to contain `phi(N)`. It does not provide or assume any mechanism for obtaining
such an interval from a public modulus. The empirical table below is only the
finite P050-W01 generated catalogue subset recorded in the cited JSON artifact.

## Algebraic Interval Implication

For `N = pq`,

```text
phi(N) = (p - 1)(q - 1) = pq - p - q + 1 = N - (p + q) + 1.
```

Let `s = p + q`. Then

```text
s = N - phi(N) + 1.
```

If the supplied interval satisfies `phi(N) in [L, U]`, then subtracting the
larger endpoint gives the lower endpoint for `s`, and subtracting the smaller
endpoint gives the upper endpoint:

```text
N - U + 1 <= s <= N - L + 1.
```

Therefore all compatible integer values of `s = p + q` lie in the closed
interval

```text
[s_low, s_high] = [N - U + 1, N - L + 1].
```

This is an elementary implication from the supplied interval only. It does not
prove that a public modulus supplies such an interval.

## Discriminant-Square Certificate

For a candidate integer `s`, factors `p` and `q` of `N` with `p + q = s`
would be the two roots of

```text
x^2 - s x + N = 0.
```

The discriminant is

```text
D = s^2 - 4N.
```

The exact certificate condition for a candidate `s` is:

1. `D >= 0`.
2. `D` is a perfect square, say `D = r^2`.
3. `s` and `r` have compatible parity, so `(s - r) / 2` and `(s + r) / 2`
   are integers.
4. The recovered integers

   ```text
   p' = (s - r) / 2,    q' = (s + r) / 2
   ```

   satisfy `p' * q' = N`.

If these conditions hold, the candidate certifies a factorization of `N`.
If they fail for a candidate `s`, that candidate does not certify factors
under this discriminant-square test.

## Direct p-Enumeration Baseline

P050-W01 compares the supplied-interval `s` search with a direct factor-side
baseline induced by the same interval `[s_low, s_high]`.

The baseline counts integers

```text
2 <= p <= floor(sqrt(N))
```

such that `p + N/p` would lie in `[s_low, s_high]`. W01 evaluates this without
division by the exact integer inequality

```text
s_low * p <= p * p + N <= s_high * p.
```

Thus the baseline is not trial division success count. It is the number of
integer `p` candidates in the direct factor interval implied by the same
supplied phi interval.

## W01 10x-Cleared Rows

The following table contains exactly the generated W01 rows in
`ten_x_gate_rows`. Each row clears the finite metric

```text
direct_p_candidate_count >= 10 * s_candidate_count.
```

Ratios below are `direct_p_candidate_count / s_candidate_count`, rounded to
three decimal places for display.

| bit size | sample id | E | direct p-candidate count | s-candidate count | ratio |
|---:|:---|---:|---:|---:|---:|
| 32 | b32_s1 | 1 | 35 | 3 | 11.667 |
| 32 | b32_s1 | 2 | 70 | 5 | 14.000 |
| 32 | b32_s1 | 4 | 140 | 9 | 15.556 |
| 32 | b32_s1 | 8 | 282 | 17 | 16.588 |
| 32 | b32_s1 | 16 | 574 | 33 | 17.394 |
| 32 | b32_s1 | 64 | 2189 | 129 | 16.969 |
| 32 | b32_s2 | 8 | 173 | 17 | 10.176 |
| 32 | b32_s2 | 16 | 346 | 33 | 10.485 |
| 32 | b32_s2 | 64 | 1481 | 129 | 11.481 |
| 64 | b64_s1 | 1 | 37 | 3 | 12.333 |
| 64 | b64_s1 | 2 | 75 | 5 | 15.000 |
| 64 | b64_s1 | 4 | 151 | 9 | 16.778 |
| 64 | b64_s1 | 8 | 301 | 17 | 17.706 |
| 64 | b64_s1 | 16 | 601 | 33 | 18.212 |
| 64 | b64_s1 | 64 | 2401 | 129 | 18.612 |
| 64 | b64_s1 | 256 | 9601 | 513 | 18.715 |
| 96 | b96_s0 | 2 | 51 | 5 | 10.200 |
| 96 | b96_s0 | 4 | 101 | 9 | 11.222 |
| 96 | b96_s0 | 8 | 201 | 17 | 11.824 |
| 96 | b96_s0 | 16 | 403 | 33 | 12.212 |
| 96 | b96_s0 | 64 | 1613 | 129 | 12.504 |
| 96 | b96_s0 | 256 | 6453 | 513 | 12.579 |

These are finite catalogue observations. They support the statement that, for
these explicitly supplied intervals, the induced `s` certificate search has at
least 10x fewer candidates than the direct `p` interval baseline. They do not
generalize outside the named W01 rows.

## W01 Catalogue Verification

The local verification commands used for this note were:

```bash
python3 -m json.tool problem_50_approx_phi_interval_direct_baseline_gate/workstreams/P050-W01-approx-phi-interval-catalogue/approx_phi_interval_catalogue.json >/dev/null
jq '.summary' problem_50_approx_phi_interval_direct_baseline_gate/workstreams/P050-W01-approx-phi-interval-catalogue/approx_phi_interval_catalogue.json
jq '.ten_x_gate_rows | length' problem_50_approx_phi_interval_direct_baseline_gate/workstreams/P050-W01-approx-phi-interval-catalogue/approx_phi_interval_catalogue.json
jq -r '.ten_x_gate_rows[] | [.bit_size, .sample_id, .E, .direct_p_candidate_count, .s_candidate_count, ((((.direct_p_candidate_count / .s_candidate_count) * 1000) + 0.5 | floor) / 1000)] | @tsv' problem_50_approx_phi_interval_direct_baseline_gate/workstreams/P050-W01-approx-phi-interval-catalogue/approx_phi_interval_catalogue.json
```

The re-check found JSON syntax validity, summary values of 120 generated rows,
4 P030 sanity rows, 0 generated interval mismatches, 0 P030 disposition
mismatches, 0 direct-enumeration cap exceedances, and 22 generated rows in
`ten_x_gate_rows`.

## Paper Recommendation

Recommendation: continue to paper integration. This note supplies the narrow
proposition/certificate text for the working paper: a supplied interval for
`phi(N)` gives a closed interval for `s = p + q`, each candidate `s` is checked
by the discriminant-square certificate, and W01 records exactly 22 finite
generated rows where this `s` candidate set is at least 10x smaller than the
same-row direct `p` baseline.
