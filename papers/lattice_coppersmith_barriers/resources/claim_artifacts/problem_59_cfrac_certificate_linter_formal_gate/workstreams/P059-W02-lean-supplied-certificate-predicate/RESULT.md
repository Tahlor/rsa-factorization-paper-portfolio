# P059-W02 Result: Lean Supplied-Certificate Predicate

## Summary

This workstream adds a standalone Lean predicate skeleton for accepted supplied
CFRAC square-congruence certificates over natural-number fields `N`, `x`, `y`,
branch, and declared `d`.

The checked predicate requires:

- square-congruence residue equality modulo `N`;
- P011-style branch gcd recomputation with natural subtraction for the minus
  branch and addition for the plus branch;
- equality between the recomputed branch gcd and declared `d`;
- strict nontriviality `1 < d < N`.

## Import/Copy Decision

The Lean file is standalone. It copies only the small P011 W01 endpoint pieces
needed locally: `NontrivialFactor`, `squareCongruence`, and the plus/minus
gcd-factor theorem endpoints. The P059-specific branch wrapper and accepted
predicate are local definitions.

## Commands

```bash
lean problem_59_cfrac_certificate_linter_formal_gate/workstreams/P059-W02-lean-supplied-certificate-predicate/supplied_certificate_predicate.lean
rg -n "s[o]rry|adm[i]t|ax[i]om|uns[a]fe" problem_59_cfrac_certificate_linter_formal_gate/workstreams/P059-W02-lean-supplied-certificate-predicate
python3 problem_59_cfrac_certificate_linter_formal_gate/workstreams/P059-W02-lean-supplied-certificate-predicate/emit_fixture_coverage.py --self-test
python3 -m json.tool problem_59_cfrac_certificate_linter_formal_gate/artifacts/manifest.json >/dev/null
```

## Pass/Fail Status

Pass. The Lean command completed locally. The placeholder-token scan returned
no matches. The fixture emitter self-test completed and wrote
`fixture_coverage.md`.

The emitter self-test reported:

```json
{
  "accepted_lean_ready_without_theorem": [],
  "accepted_rows": 6,
  "fixture_rows": 16,
  "lean_theorem_rows": 11,
  "missing_required_rows": []
}
```

## Checked Lean Theorem Names

Accepted supplied-certificate examples:

- `w04_compact_repair_32_0_sample_0_accepts`
- `w04_compact_repair_32_0_sample_2_accepts`
- `w04_corrected_certificate_0_32_0_accepts`
- `w04_corrected_certificate_16334_40_0_accepts`
- `w04_corrected_certificate_19051_48_0_accepts`
- `w04_corrected_certificate_19570_56_0_accepts`

Representative rejected examples:

- `w03_original_malformed_32_0_sample_0_square_mismatch`
- `w03_original_malformed_32_0_sample_0_not_accepted`
- `w03_original_malformed_32_1_sample_0_square_mismatch`
- `w03_original_malformed_32_1_sample_0_not_accepted`
- `w04_compact_trivial_32_0_sample_1_strict_bounds_reject`
- `w04_compact_trivial_32_0_sample_1_not_accepted`
- `deliberate_declared_gcd_mismatch_reject`
- `deliberate_declared_gcd_mismatch_not_accepted`
- `deliberate_failed_strict_bounds_reject`
- `deliberate_failed_strict_bounds_not_accepted`

Bridge endpoints from the accepted predicate to copied P011-style factor
objects:

- `acceptedMinusFactor`
- `acceptedPlusFactor`

## Fixture Coverage

`fixture_coverage.md` maps all 16 W01 fixture rows. All six W01 accepted
Lean-ready rows have checked Lean theorem mappings. The representative reject
coverage includes at least one square-congruence mismatch row, one strict-bounds
row, and one declared-gcd mismatch row. The W01 missing-field and bad-branch
rows remain schema-boundary rows rather than Lean theorem rows because the
compact Lean predicate is typed over present natural-number fields and the
two-branch `Branch` type.

## Claim Boundary

This workstream verifies only finite supplied-certificate predicate examples
for named toy RSA-style semiprime rows from the P059-W01 fixture table. It does
not certify relation generation, dependency discovery, CFRAC speed, asymptotic
behavior, GNFS behavior, practical RSA breakage, or any row outside the named
finite fixtures.

## Paper Impact and Route Status

The result reduces reviewer risk for P059 by giving a locally checked theorem
skeleton for the finite supplied-certificate acceptance boundary and by showing
representative reject boundaries. The route is now strong enough for a manager
to consider closing P059 as a bounded formal gate, subject to paper-state review.
