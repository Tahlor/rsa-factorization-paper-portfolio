# P014-W03 Result: CFRAC Certificate Check

## Summary

`cfrac_certificate_check.py` is an independent pure-Python verifier for the
recorded P014-W02 optimized CFRAC artifact. It verifies the declared W02
parameters, regenerated deterministic semiprime moduli, continued-fraction
recurrence, smooth signed residual counts, GF(2) dependency counts, aggregate
relation-yield rows, and the adjacent-bit 3x gate.

The certificate does not pass completely. It reproduces all row and aggregate
relation-yield/dependency fields, but all four recorded compact
`factor_recovery_sample` entries fail the required square-congruence check
`x^2 == y^2 (mod N)`. The reported factors still multiply with their reported
cofactors to the row modulus and the named gcd side recomputes to the reported
factor, but these records are not valid square-congruence factor-recovery
certificates.

## Commands

```bash
python3 problem_14_continued_fraction_square_relation_barrier/workstreams/P014-W03-cfrac-certificate-check/cfrac_certificate_check.py --self-test
python3 problem_14_continued_fraction_square_relation_barrier/workstreams/P014-W03-cfrac-certificate-check/cfrac_certificate_check.py --input problem_14_continued_fraction_square_relation_barrier/workstreams/P014-W02-optimized-cfrac-benchmark/optimized_cfrac_results.json
python3 -m json.tool problem_14_continued_fraction_square_relation_barrier/workstreams/P014-W03-cfrac-certificate-check/cfrac_certificate_result.json >/dev/null
```

The full verifier command exits with status `1` because mismatch count is
nonzero. This is intentional fail-closed behavior.

## Verified Fields

- W02 declared parameters match the work order: seed `20260521`, bits
  `32,40,48,56`, two samples per bit size, factor-base bound `97`, and
  `100000` convergents per sample.
- Regenerated deterministic public moduli match every recorded row.
- Recomputed relation counts match W02: `32651`, `5512`, `1113`, and `469`
  aggregate relations at 32, 40, 48, and 56 bits.
- Recomputed aggregate yields match W02: `16325.500`, `2756.000`,
  `556.500`, and `234.500` relations per 100k convergents.
- Recomputed dependency counts match W02: `32629`, `5491`, `1090`, and `446`
  aggregate dependencies.
- Recomputed aggregate adjacent-bit 3x gate matches W02 with passing pairs
  `32-40`, `40-48`, and `48-56`.

## Mismatches

| Row | Field | Expected | Observed | Claim impact |
| --- | --- | ---: | ---: | --- |
| `32-0:factor_recovery_sample[0]` | `square_congruence` | `489482672` | `2375084726` | recorded factor-recovery congruence mismatch |
| `32-0:factor_recovery_sample[1]` | `square_congruence` | `2320256067` | `428702888` | recorded factor-recovery congruence mismatch |
| `32-0:factor_recovery_sample[2]` | `square_congruence` | `875052066` | `2154115460` | recorded factor-recovery congruence mismatch |
| `32-1:factor_recovery_sample[0]` | `square_congruence` | `207734835` | `431496919` | recorded factor-recovery congruence mismatch |

The compact JSON certificate is
`workstreams/P014-W03-cfrac-certificate-check/cfrac_certificate_result.json`.

## Claim Boundary

This verifier supports only the W02 deterministic toy-grid relation-yield,
smoothness, dependency-count, and gate records. It does not certify W02's
compact factor-recovery samples as valid square congruences and does not
support a practical RSA break, asymptotic improvement, GNFS success,
hidden-factor-derived parameter selection, or any larger sweep claim.

## Paper Impact

W03 strengthens the bounded relation-yield evidence by independently replaying
the row and aggregate counts, but it weakens the factor-recovery claim. The
paper should cite W03 for the checked relation-yield/gate certificate and
remove or explicitly mark the W02 compact factor-recovery records as failed
square-congruence certificates until a corrected dependency-to-`y` construction
is produced.
