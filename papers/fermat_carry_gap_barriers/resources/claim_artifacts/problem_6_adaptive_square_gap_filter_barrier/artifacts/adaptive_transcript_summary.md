# Adaptive Transcript Benchmark Summary

Generated at: 2026-05-21T17:56:03Z

## Bounded Outcome

No tested zero-false-negative adaptive selector beats the fixed P002 modulus-product baseline by 10x. Every tested transcript rule verified periodicity over the same residue period after transcript warmup, so this artifact supports a periodic-transcript barrier follow-up for this bounded family.

## Aggregate Checks

- Rows: 504
- Period audits: 504
- All periodicity audits verified: True
- Total false negatives across all policies: 216
- Veto-policy false negatives: 216
- Selector adaptive/fixed survivor ratio min: 1.000000
- Selector adaptive/fixed survivor ratio mean: 2.025534
- Observed/adaptive-period expected ratio min: 0.000000
- Observed/adaptive-period expected ratio mean: 0.985782
- Observed/adaptive-period expected ratio max: 1.144833

## Policy/Modulus Table

| Policy | M | Rows | False negatives | Mean adaptive/fixed survivors | Mean observed/period expected on scans >100 |
|---|---:|---:|---:|---:|---:|
| adaptive_selector_t1 | 105 | 24 | 0 | 2.073693 | 0.998978 |
| adaptive_selector_t1 | 1155 | 24 | 0 | 1.934285 | 1.002562 |
| adaptive_selector_t1 | 15015 | 24 | 0 | 2.075286 | 0.997602 |
| adaptive_selector_t2 | 105 | 24 | 0 | 1.961460 | 0.999371 |
| adaptive_selector_t2 | 1155 | 24 | 0 | 2.089667 | 1.002617 |
| adaptive_selector_t2 | 15015 | 24 | 0 | 2.041115 | 0.986271 |
| adaptive_selector_t4 | 105 | 24 | 0 | 1.905630 | 1.001065 |
| adaptive_selector_t4 | 1155 | 24 | 0 | 2.093227 | 1.001104 |
| adaptive_selector_t4 | 15015 | 24 | 0 | 2.055444 | 0.988850 |
| fixed_qr_t0 | 105 | 24 | 0 | 1.000000 | 0.997876 |
| fixed_qr_t0 | 1155 | 24 | 0 | 1.000000 | 0.990541 |
| fixed_qr_t0 | 15015 | 24 | 0 | 1.000000 | 1.019134 |
| veto_prev_all_t1 | 105 | 24 | 24 | 0.017816 | 0.990729 |
| veto_prev_all_t1 | 1155 | 24 | 24 | 0.006251 | 0.800030 |
| veto_prev_all_t1 | 15015 | 24 | 24 | 0.002726 | 0.790790 |
| veto_prev_all_t2 | 105 | 24 | 24 | 0.000000 | n/a |
| veto_prev_all_t2 | 1155 | 24 | 24 | 0.000000 | n/a |
| veto_prev_all_t2 | 15015 | 24 | 24 | 0.000000 | n/a |
| veto_prev_all_t4 | 105 | 24 | 24 | 0.000000 | n/a |
| veto_prev_all_t4 | 1155 | 24 | 24 | 0.000000 | n/a |
| veto_prev_all_t4 | 15015 | 24 | 24 | 0.000000 | n/a |

## Claim Boundary

This benchmark covers only the named deterministic transcript policies,
modulus products at most 15015, transcript lengths at most 4, and the
generated close and balanced-random semiprime samples. It is not an
RSA break, an asymptotic speed-up claim, or a theorem about all
adaptive filters.
