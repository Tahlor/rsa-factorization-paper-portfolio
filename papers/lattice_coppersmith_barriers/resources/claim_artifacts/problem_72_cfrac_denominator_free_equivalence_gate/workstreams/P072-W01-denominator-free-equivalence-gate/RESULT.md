# P072-W01 Denominator-Free Equivalence Gate Result

## Scope

This workstream checks one compact accepted corrected row and one compact-invalid
rejected row for the same P014 source dependency:

- accepted: `w04_compact_repair_32-0_factor_recovery_sample_0`
- rejected: `w03_original_malformed_32-0_factor_recovery_sample_0`

The checked row is over the toy RSA-style semiprime `N=2386591561`. The result
does not claim relation generation, dependency discovery, CFRAC speed,
asymptotic improvement, larger semiprime behavior, or practical RSA breakage.

## Commands

```bash
python3 problem_72_cfrac_denominator_free_equivalence_gate/workstreams/P072-W01-denominator-free-equivalence-gate/p072_denominator_free_gate.py --self-test
python3 problem_72_cfrac_denominator_free_equivalence_gate/workstreams/P072-W01-denominator-free-equivalence-gate/p072_denominator_free_gate.py
lean problem_72_cfrac_denominator_free_equivalence_gate/workstreams/P072-W01-denominator-free-equivalence-gate/denominator_free_aggregate.lean
rg -n "s[o]rry|adm[i]t|ax[i]om|uns[a]fe" problem_72_cfrac_denominator_free_equivalence_gate/workstreams/P072-W01-denominator-free-equivalence-gate
python3 -m json.tool problem_72_cfrac_denominator_free_equivalence_gate/workstreams/P072-W01-denominator-free-equivalence-gate/p072_denominator_free_gate_result.json >/dev/null
python3 -m json.tool problem_72_cfrac_denominator_free_equivalence_gate/artifacts/manifest.json >/dev/null
```

`rg` exits with code 1 because it finds zero placeholder-token matches.

## Result

Pass. The local replay has zero expected-vs-observed linter mismatches:

| fixture id | expected | observed |
| --- | --- | --- |
| `w04_compact_repair_32-0_factor_recovery_sample_0` | `ACCEPT` | `ACCEPT` |
| `w03_original_malformed_32-0_factor_recovery_sample_0` | `SQUARE_CONGRUENCE_MISMATCH` | `SQUARE_CONGRUENCE_MISMATCH` |

The extractor reconstructs the selected dependency as an 8-row multiset with
convergent indices `[7, 18, 20, 22, 25, 25, 44, 39673]`. The row at index 25
appears twice as a multiset member. For every reconstructed row,
`p_k^2 == r_k (mod N)` holds.

The denominator-free endpoint matches the corrected accepted fixture:

- `x = prod(p_k) mod N = 2162071595`
- `y = sqrt(prod(r_k)) mod N = 1811955009`
- `x^2 mod N = y^2 mod N = 489482672`

The original compact-invalid row uses `y=2097791289`, giving
`y^2 mod N = 2375084726`, so it remains rejected as
`SQUARE_CONGRUENCE_MISMATCH`.

## Lean Check

`denominator_free_aggregate.lean` checks these theorem targets locally:

- `p072_w01_relation_rows_modular`
- `p072_w01_fixture_x_product`
- `p072_w01_residual_product_is_square`
- `p072_w01_denominator_free_aggregate_congruence`

No placeholder tokens are present in the workstream.

## Source-Data Boundary

P014-W04 retains dependency size, first/last convergent indices, `x`, corrected
`y`, and gcd data, but not full integer convergent `p_k` and `q_k` values for
the selected row up to `k=39673`. This W01 artifact therefore verifies the
reconstructed modular relation rows and the denominator-free aggregate endpoint.
It does not promote a Lean proof over the full exact source identities
`p_k^2 - N q_k^2 = r_k`.

## Paper Impact

W01 strengthens the finite proof-gate claim for one named toy fixture: the
corrected compact accepted row reaches the supplied square-congruence
certificate without multiplying any denominator product into `y`. P072 should
continue only if a manager wants a narrow generalization from this finite
fixture to a reusable theorem statement; otherwise this is a bounded finite
appendix result, not a paper-complete route by itself.
