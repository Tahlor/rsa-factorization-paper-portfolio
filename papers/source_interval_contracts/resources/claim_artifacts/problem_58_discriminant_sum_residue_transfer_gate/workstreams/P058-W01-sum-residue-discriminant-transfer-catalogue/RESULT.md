# P058-W01 Result: Sum-Residue Discriminant Transfer Catalogue

## Scope

This workstream tests only explicitly supplied `s = p + q mod M` side
information. It does not treat `p+q mod M` as derivable from ordinary RSA `N`.

The catalogue uses the 15 P015 fixture samples from
`problem_15_discriminant_residue_ambiguity_barrier/workstreams/P015-W01-discriminant-residue-catalogue/discriminant_residue_catalogue_results.json`.
No fallback toy samples were needed.

## Commands Run

```bash
python3 problem_58_discriminant_sum_residue_transfer_gate/workstreams/P058-W01-sum-residue-discriminant-transfer-catalogue/sum_residue_discriminant_transfer_catalogue.py --self-test
python3 -m py_compile problem_58_discriminant_sum_residue_transfer_gate/workstreams/P058-W01-sum-residue-discriminant-transfer-catalogue/sum_residue_discriminant_transfer_catalogue.py
python3 problem_58_discriminant_sum_residue_transfer_gate/workstreams/P058-W01-sum-residue-discriminant-transfer-catalogue/sum_residue_discriminant_transfer_catalogue.py
python3 -m json.tool problem_58_discriminant_sum_residue_transfer_gate/workstreams/P058-W01-sum-residue-discriminant-transfer-catalogue/sum_residue_discriminant_transfer_catalogue_results.json >/dev/null
```

## Pass/Fail Criteria

- Required rows: at least 100. Observed: 165 rows.
- Required moduli: at least 10. Observed: 11 moduli, namely `3, 5, 7, 11, 13, 16, 17, 64, 105, 256, 1155`.
- Required congruence check: actual `D = (p-q)^2` must satisfy induced `D = s^2 - 4N mod M`. Observed mismatches: 0.
- Required baseline: every row records direct CRT unit roots of `r^2 - s_mod_M*r + N = 0 mod M`, residue-class count, and p-interval candidate count.
- Required 10x metric: a row beats direct CRT only if it gives exhaustive exact factor recovery or a discriminant candidate count at least 10x smaller than direct CRT p-interval enumeration under the same explicit side information. Observed positive rows: 0.

## Catalogue Summary

| Measure | Value |
| --- | ---: |
| P015 fixture samples | 15 |
| Moduli | 11 |
| Catalogue rows | 165 |
| Congruence mismatches | 0 |
| Rows with 10x candidate reduction | 0 |
| Rows with exhaustive exact transfer recovery | 0 |
| Rows beating direct CRT by predeclared metric | 0 |
| Min induced discriminant candidate count | 929590 |
| Max induced discriminant candidate count | 6602346876188600974469758977 |
| Min direct CRT residue-class count | 1 |
| Max direct CRT residue-class count | 16 |
| Min direct CRT p-interval candidate count | 115 |
| Max direct CRT p-interval candidate count | 93824992236885 |

By modulus, every one of the 11 modulus groups has 15 rows, 0 congruence
mismatches, and 0 positive rows by the predeclared metric. Direct CRT
residue-class counts range from 1 to 16 across the tested composite,
odd-prime, and power-of-two moduli.

## Factor-Recovery Audit

The script audits factor recovery on both the induced discriminant side and the
direct CRT p-residue side with a cap of 200000 candidates. A capped row is not
promoted to a positive claim.

All 165 induced discriminant rows are non-exhaustive under this cap. The
smallest induced discriminant candidate count is 929590, so no row supplies
exhaustive exact factor recovery from the induced discriminant catalogue.

Every recovered factor recorded by either audit is checked by multiplication
against `N`. No invalid recovered-factor record appears in the generated JSON.

## Claim Boundary

The artifact verifies that, for these 15 P015 fixture samples and the 11 tested
moduli, explicit `s = p+q mod M` side information induces the expected
`D = s^2 - 4N mod M` congruence with zero mismatches, but does not beat direct
CRT enumeration by the predeclared 10x metric. This is finite evidence for a
direct-enumeration equivalence/barrier in the tested catalogue only.

No ordinary-RSA leakage, public-`N` recovery route, Coppersmith handoff, GNFS
relevance, large-modulus result, or practical RSA break is claimed.

## Manager-Ready Recommendation

Close this route as a direct enumeration equivalence/barrier for the tested
finite catalogue unless a later theorem task is desired to formalize the finite
equivalence between roots of `x^2 - sx + N mod M` and induced
`D = s^2 - 4N mod M` residues. Do not open a positive-row family from this
artifact: it contains zero positive rows by the predeclared metric.
