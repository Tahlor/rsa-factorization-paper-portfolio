# P094 W02 Publication Retained-Field Gate

This table package is derived only from checked P094-W01 artifacts:
- `problem_94_relation_source_field_completeness_gate/workstreams/P094-W01-source-field-completeness-linter/source_field_completeness_report.json`
- `problem_94_relation_source_field_completeness_gate/workstreams/P094-W01-source-field-completeness-linter/required_field_table.json`
- `problem_94_relation_source_field_completeness_gate/workstreams/P094-W01-source-field-completeness-linter/required_field_table.md`
- `problem_94_relation_source_field_completeness_gate/workstreams/P094-W01-source-field-completeness-linter/RESULT.md`

Retained-field classification only. The packaged tables do not assert relation generation, smoothness-yield improvement, dependency-discovery speed-up, GNFS/lattice performance, asymptotic factoring, or practical RSA breakage.

## Required Retained Fields

| claim class | required retained fields | sufficient for | not sufficient for |
| --- | --- | --- | --- |
| `aggregate_only_relation_yield` | N<br>bit_size<br>sample_id or equivalent row label<br>candidate_budget<br>candidates_tested<br>factor_base_bound<br>factor_base_size or factor-base metadata<br>relation_count<br>dependency_count<br>nontrivial_gcd_count<br>relation_yield_per_100k or equivalent aggregate yield | Aggregate relation-yield/count statements for retained rows. | Named-row rank replay, strict recorded-row rank replay, dependency minimality, or certificate replay from relation rows. |
| `named_row_rank_threshold_replay` | source_id and sample_or_row_id<br>source_budget and source_budget_type<br>relations_scanned<br>final_rank<br>parity_dimension<br>factor_base_bound or equivalent factor-base metadata<br>first_dependency_index when a threshold crossing is claimed<br>first_dependency_source_index when a threshold crossing is claimed<br>first_dependency_relation_indices when a dependency is claimed<br>dependency_size when a dependency is claimed<br>square_congruence_valid and threshold/certificate status fields | Finite named-row rank-threshold replay summaries whose source rows are named and whose dependency endpoints are recorded. | All-recorded row-stream replay unless every relation row and parity vector is also retained. |
| `strict_recorded_row_rank_replay` | ordered relation stream with stable row order<br>per-relation source label or source index<br>per-relation x endpoint<br>per-relation residual or equivalent y/residual endpoint<br>per-relation exponent vector or GF(2) parity vector<br>explicit sign convention for negative residuals<br>ordered factor-base metadata including sign bit if used<br>dependency masks or relation-index lists<br>first_dependency_index when claimed<br>first_dependency_source_index when claimed<br>rank or row-reduction convention sufficient to replay thresholds | Strict replay of recorded relation rows and first-dependency rank thresholds without rerunning relation generation. | A factor certificate unless aggregate square-root and gcd endpoint fields are also retained. |
| `supplied_finite_list_dependency_endpoint` | finite supplied relation list<br>per-row x endpoint<br>per-row y/residual endpoint<br>per-row relation predicate proof or check<br>aggregate x product or supplied aggregate x<br>aggregate y product and supplied square root data<br>dependency-square witness<br>gcd branch endpoint hypotheses when a factor endpoint is claimed<br>N for every endpoint | Finite supplied-list square-congruence and gcd-endpoint handoff. | Relation generation, dependency discovery, mask minimality, or source-stream completeness. |
| `supplied_dependency_mask_minimality` | named row or fixture label<br>source label<br>dependency mask or relation-index list<br>parity vectors or GF(2) parity encoding for selected rows<br>validity predicate result<br>minimality predicate result<br>proper-submask witness when rejected<br>earlier-prefix/source-index witness when rejected or claimed absent<br>first_dependency_index/source indices when imported from replay rows | Supplied finite-mask validity/minimality side conditions over named rows. | Dependency discovery, relation generation, or gcd factor endpoints without separate square-congruence and gcd certificate fields. |
| `strict_square_congruence_gcd_certificate` | N<br>factor and cofactor when a nontrivial factor certificate is claimed<br>factor*cofactor == N check or equivalent certificate field<br>aggregate x and aggregate y/square-root endpoints<br>x^2 mod N and y^2 mod N or square-congruence check<br>gcd-minus and gcd-plus endpoints<br>selected gcd branch<br>dependency mask or relation indices producing the aggregate<br>retained relation rows with x/residual endpoints<br>retained exponent/parity vectors with sign convention<br>factor-base metadata needed to replay the selected aggregate | Strict recorded-row square-congruence/gcd certificate replay. | Claims about relation yield, smoothness improvement, dependency discovery speed, GNFS/lattice performance, or practical RSA breaks. |

## Finite Classification Summary

The W01 report records `expected_vs_observed_mismatch_count = 0`.

| source artifact | expected label | observed label | mismatch | strict replay fields still missing |
| --- | --- | --- | ---: | --- |
| `P018_W01_results` | `aggregate_only_relation_yield` | `aggregate_only_relation_yield` | 0 | rank replay: dependency masks or full relation-index lists for recorded stream<br>ordered relation stream<br>per-relation exponent vector or GF(2) parity vector<br>per-relation residual/y endpoint<br>per-relation source index/label<br>per-relation x endpoint<br>sign convention tied to retained parity vectors<br>gcd certificate: dependency mask or relation indices producing aggregate<br>factor-base metadata sufficient for selected aggregate<br>retained exponent/parity vectors with sign convention<br>retained relation rows with x/residual endpoints |
| `P036_W01_report` | `named_row_rank_threshold_replay` | `named_row_rank_threshold_replay` | 0 | rank replay: ordered relation stream<br>per-relation exponent vector or GF(2) parity vector<br>per-relation residual/y endpoint<br>per-relation source index/label<br>per-relation x endpoint<br>sign convention tied to retained parity vectors<br>gcd certificate: factor-base metadata sufficient for selected aggregate<br>retained exponent/parity vectors with sign convention<br>retained relation rows with x/residual endpoints |
| `P061_W01_lean` | `supplied_finite_list_dependency_endpoint` | `supplied_finite_list_dependency_endpoint` | 0 | rank replay: dependency masks or full relation-index lists for recorded stream<br>ordered relation stream<br>per-relation exponent vector or GF(2) parity vector<br>per-relation residual/y endpoint<br>per-relation source index/label<br>per-relation x endpoint<br>sign convention tied to retained parity vectors<br>gcd certificate: dependency mask or relation indices producing aggregate<br>factor-base metadata sufficient for selected aggregate<br>factor/cofactor certificate fields<br>retained exponent/parity vectors with sign convention |
| `P073_W01_report` | `supplied_dependency_mask_minimality` | `supplied_dependency_mask_minimality` | 0 | rank replay: ordered relation stream<br>per-relation exponent vector or GF(2) parity vector<br>per-relation residual/y endpoint<br>per-relation source index/label<br>per-relation x endpoint<br>sign convention tied to retained parity vectors<br>gcd certificate: factor-base metadata sufficient for selected aggregate<br>factor/cofactor certificate fields<br>retained exponent/parity vectors with sign convention<br>retained relation rows with x/residual endpoints |
| `P073_W02_bridge_note` | `supplied_dependency_mask_minimality` | `supplied_dependency_mask_minimality` | 0 | rank replay: dependency masks or full relation-index lists for recorded stream<br>ordered relation stream<br>per-relation exponent vector or GF(2) parity vector<br>per-relation residual/y endpoint<br>per-relation source index/label<br>per-relation x endpoint<br>sign convention tied to retained parity vectors<br>gcd certificate: aggregate x/y square-root endpoints<br>dependency mask or relation indices producing aggregate<br>factor-base metadata sufficient for selected aggregate<br>factor/cofactor certificate fields<br>gcd plus/minus endpoints<br>retained exponent/parity vectors with sign convention<br>retained relation rows with x/residual endpoints |

## P018/P046 Strict-Replay Boundary

P018 W01 retained aggregate rows and capped certificate summaries, not the relation stream and parity/dependency data needed for P046 strict all-recorded replay.

For strict recorded-row rank replay, P018 W01 is missing:

- dependency masks or full relation-index lists for recorded stream
- ordered relation stream
- per-relation exponent vector or GF(2) parity vector
- per-relation residual/y endpoint
- per-relation source index/label
- per-relation x endpoint
- sign convention tied to retained parity vectors

For strict square-congruence gcd certificate replay, P018 W01 is missing:

- dependency mask or relation indices producing aggregate
- factor-base metadata sufficient for selected aggregate
- retained exponent/parity vectors with sign convention
- retained relation rows with x/residual endpoints

This preserves the W01 claim boundary: the artifact is a retained-field gate over named local sources, not evidence of new relations, faster dependency discovery, improved smoothness yield, GNFS/lattice performance, or practical RSA breakage.
