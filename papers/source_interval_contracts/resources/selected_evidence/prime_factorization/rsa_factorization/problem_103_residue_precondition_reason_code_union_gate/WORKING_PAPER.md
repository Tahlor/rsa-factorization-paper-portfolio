# Working Paper

This draft is intentionally sparse until `CLAIMS.yaml` contains checked
evidence. Do not promote claims here unless they are tied to evidence or marked
as conjectural/work-in-progress.

## W01 Evidence Summary

The W01 retained-field linter joins the named P076, P083 W01, P083 W02, and
P086 JSON reports into a finite normalized reason-code table. The generated
report covers 286 source rows: 26 P076 rows, 216 P083 counted rows, and 44 P086
rows; P083 W02 is used for aggregate and manuscript-table cross-checks.

The checked normalized reason-code counts are 10
`unit_public_product_ambiguity`, 36 `nonunit_direct_gcd`, 24
`coprime_crt_sqrt_branch_ambiguity`, and 216
`lcm_overlap_no_double_counting`. The report records zero inherited mismatch
drift, zero source-field blockers, and zero classification-exclusivity
failures.

This is finite retained-artifact evidence only. It supports a source-contract
claim that these named rows are not mixed into a residue leakage claim; it does
not show a public residue factoring method or a practical RSA break.

## Compact Paper Table

The W02 table package mechanically groups the W01 normalized rows by source
problem and normalized reason code. It is derived from the W01 JSON report only;
it does not reload predecessor reports or infer source fields from predecessor
scripts.

| Source | Normalized reason code | Rows | Drift | Source blockers | Exclusivity failures | Interpretation |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| P076 | `nonunit_direct_gcd` | 16 | 0 | 0 | 0 | Nonunit public-modulus rows are direct gcd/precondition baselines; the factor source is `gcd(N, M)`, not a residue filter. |
| P076 | `unit_public_product_ambiguity` | 10 | 0 | 0 | 0 | Unit public-modulus rows retain the P022/P070 product-residue ambiguity baseline. |
| P083 | `lcm_overlap_no_double_counting` | 216 | 0 | 0 | 0 | Counted rows preserve lcm-overlap accounting rather than independent leakage. |
| P086 | `coprime_crt_sqrt_branch_ambiguity` | 24 | 0 | 0 | 0 | Coprime modular-square-root rows retain CRT branch ambiguity. |
| P086 | `nonunit_direct_gcd` | 20 | 0 | 0 | 0 | Nonunit public-modulus rows are direct gcd/precondition baselines; the factor source is `gcd(N, M)`, not a residue filter. |

Aggregated by reason code, the table preserves P103-C01: 10
`unit_public_product_ambiguity` rows, 36 `nonunit_direct_gcd` rows, 24
`coprime_crt_sqrt_branch_ambiguity` rows, and 216
`lcm_overlap_no_double_counting` rows. Across the retained W01 rows, inherited
mismatch drift, source-field blockers, and classification-exclusivity failures
are all zero.

## Limitations

This result is finite retained-artifact evidence over the named P076/P083/P086
source rows in W01. It supports a source-contract boundary for those rows; it
does not prove a theorem over all residue proposals, introduce a new residue
search, provide a hidden leakage detector, hand off to Coppersmith or lattice
methods, tune GNFS, or claim a practical RSA break.
