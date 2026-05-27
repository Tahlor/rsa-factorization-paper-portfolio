# P014-W04 CFRAC y-Construction Correction Result

## Scope

This work order replays the W02 deterministic CFRAC benchmark with only one
certificate-path correction: for a smooth continued-fraction relation
`p_k^2 - N q_k^2 = r_k`, dependency certificates use
`x = prod(p_k) mod N` and `y = sqrt(prod(r_k)) mod N`. The denominator product
`prod(q_k)` is not multiplied into `y`.

No benchmark parameters, factor base, convergent cap, sample grid, baselines, or
relation-yield gate were changed.

## Commands

```bash
python3 problem_14_continued_fraction_square_relation_barrier/workstreams/P014-W04-cfrac-y-construction-correction/cfrac_y_correction.py --self-test
python3 problem_14_continued_fraction_square_relation_barrier/workstreams/P014-W04-cfrac-y-construction-correction/cfrac_y_correction.py --input problem_14_continued_fraction_square_relation_barrier/workstreams/P014-W02-optimized-cfrac-benchmark/optimized_cfrac_results.json
python3 -m json.tool problem_14_continued_fraction_square_relation_barrier/workstreams/P014-W04-cfrac-y-construction-correction/cfrac_y_correction_result.json >/dev/null
```

## Pass/Fail Criteria

- Self-test must cover the continued-fraction recurrence
  `p_k^2 - N q_k^2 = r_k`, the corrected no-denominator `y` formula, square
  congruence verification, and nontrivial gcd verification.
- Replay must preserve the W03-certified W02 relation counts, dependency
  counts, smoothness rates, aggregate yields, and adjacent-bit 3x gate.
- Every promoted recovery certificate must satisfy `x^2 == y^2 (mod N)`,
  have a nontrivial gcd, and satisfy `factor * cofactor == N`.
- Any drift in W02/W03-certified relation-yield rows is a blocker.

## Result

The W04 replay passed. The output JSON reports `status=passed`,
`drift_mismatch_count=0`, and `corrected_certificate_count=19772`.

| bits | relations | dependencies | rel/100k | corrected nontrivial gcd certificates |
| --- | ---: | ---: | ---: | ---: |
| 32 | 32651 | 32629 | 16325.500 | 16334 |
| 40 | 5512 | 5491 | 2756.000 | 2717 |
| 48 | 1113 | 1090 | 556.500 | 519 |
| 56 | 469 | 446 | 234.500 | 202 |

The adjacent-bit 3x relation-yield gate remains met at 32-40, 40-48, and
48-56. The output certificates are stored in
`cfrac_y_correction_result.json`.

## W02 Compact Recovery Comparison

W03 correctly rejected all four W02 compact records as written because their
recorded `x_mod_N,y_mod_N` pairs fail `x^2 == y^2 (mod N)`.

Under the corrected no-denominator formula, the same replayed dependency is
found for all four compact records:

- `32-0:factor_recovery_sample[0]`: repairable with corrected
  `y_mod_N=1811955009`; corrected gcds are `47609` and `50129`.
- `32-0:factor_recovery_sample[1]`: excluded; corrected `y_mod_N=1864461850`
  gives only trivial gcds `N` and `1`.
- `32-0:factor_recovery_sample[2]`: repairable with corrected
  `y_mod_N=1535759490`; corrected gcds are `50129` and `47609`.
- `32-1:factor_recovery_sample[0]`: excluded; corrected `y_mod_N=753930672`
  gives only trivial gcds `N` and `1`.

Thus two of the four W02 compact records are repairable by replacing `y`; two
must remain excluded. W04 also emits additional corrected certificates from the
same deterministic toy-grid replay.

## Claim Boundary

W04 supports only corrected square-congruence factor-recovery certificates for
the deterministic W02 32-56 bit toy grid with seed `20260521`, two samples per
bit size, factor-base bound `97`, and `100000` convergents per sample. It does
not claim practical RSA breakage, asymptotic improvement, GNFS success, larger
sweeps, hidden factor-derived parameter selection, or Lean proof support.
