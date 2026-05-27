# P064-W01 Result: Sum-Residue Discriminant Lower-Bound Table

## Scope

This workstream is a deterministic replay of the fixed P058 catalogue:
`problem_58_discriminant_sum_residue_transfer_gate/workstreams/P058-W01-sum-residue-discriminant-transfer-catalogue/sum_residue_discriminant_transfer_catalogue_results.json`.

It uses exact integer arithmetic only. It does not rerun P058 generation and
does not add new sample, modulus, leakage, lattice, GNFS, or factor-database
rows.

## Commands Run

```bash
python3 problem_64_sum_residue_discriminant_lower_bound_gate/workstreams/P064-W01-sum-residue-discriminant-lower-bound-table/sum_residue_discriminant_lower_bound_table.py --self-test
python3 -m py_compile problem_64_sum_residue_discriminant_lower_bound_gate/workstreams/P064-W01-sum-residue-discriminant-lower-bound-table/sum_residue_discriminant_lower_bound_table.py
python3 problem_64_sum_residue_discriminant_lower_bound_gate/workstreams/P064-W01-sum-residue-discriminant-lower-bound-table/sum_residue_discriminant_lower_bound_table.py --update-manifest
python3 -m json.tool problem_64_sum_residue_discriminant_lower_bound_gate/workstreams/P064-W01-sum-residue-discriminant-lower-bound-table/sum_residue_discriminant_lower_bound_report.json >/dev/null
python3 -m json.tool problem_64_sum_residue_discriminant_lower_bound_gate/artifacts/manifest.json >/dev/null
```

## Pass/Fail Criteria

- Required source rows: at least 100. Observed: 165 rows.
- Required current-source coverage: all 165 stored rows and all 11 stored moduli. Observed: 165 rows and 11 moduli.
- Required recomputation result: zero mismatches for induced `D mod M`, actual `D mod M`, discriminant candidate count, direct CRT unit roots, residue-class count, and direct p-candidate count. Observed: 0 mismatch rows and 0 mismatch fields.
- Required congruence result: actual `D mod M` equals `(s_mod_M^2 - 4N) mod M` in every stored row. Observed: 0 congruence mismatches.
- Required metric boundary: report positive rows by the P058 metric without promoting a new transfer search. Observed: 0 positive rows.

## Highlighted Moduli

| M | Rows | Distinct induced D classes | Discriminant candidates min/median/max | Direct CRT p candidates min/median/max | Capped discriminant audits | Positive rows |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 105 | 15 | 10 | 10225488/43920819182213530/188638482176817170699135971 | 1249/81808901/10722856255644 | 15 | 0 |
| 256 | 15 | 8 | 4194048/18014398492704768/77371252455335167669567488 | 512/67108864/8796093022208 | 15 | 0 |
| 1155 | 15 | 13 | 929590/3992801743837594/17148952925165197336285089 | 115/7437174/1949610228299 | 15 | 0 |

## Smaller Moduli Summary

The remaining moduli `3, 5, 7, 11, 13, 16, 17, 64` each have 15 rows, zero
congruence mismatches, zero recomputation mismatch rows, 15 capped
discriminant-audit rows, and zero positive rows by the P058 metric. Their
grouped counts are recorded in
`sum_residue_discriminant_lower_bound_table.md` and
`sum_residue_discriminant_lower_bound_report.json`.

## Claim Boundary

The artifact verifies a finite lower-bound table for the stored P058/P015
fixture rows under explicitly supplied `p+q mod M` side information. It shows
that, in those 165 rows over 11 moduli, induced discriminant congruences
recompute exactly and produce zero rows beating direct CRT by the P058 metric.

No ordinary-RSA leakage, public-`N` derivation of `p+q mod M`, large-modulus
theorem, Coppersmith handoff, GNFS relevance, or practical factorization claim
is supported.

## Paper Impact

This adds a paper-usable negative table rather than a positive transfer route:
it strengthens the barrier framing for explicit sum residues by converting the
P058 row catalogue into grouped lower-bound evidence with row-level
recomputation checks.
