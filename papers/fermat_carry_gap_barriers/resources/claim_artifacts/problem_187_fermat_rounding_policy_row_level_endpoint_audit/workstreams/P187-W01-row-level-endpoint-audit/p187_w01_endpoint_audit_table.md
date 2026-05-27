# P187 W01 Endpoint Audit Table

## Coverage

| source | rows | aggregate_only_units | multiplicity_note |
| --- | ---: | ---: | --- |
| P111 variants | 405 | 0 | one normalized row per stable variant_id |
| P174 retained rows | 33 | 1 | P111 aggregate cross-check multiplicity 405 |
| P179 retained rows/units | 2534 | 11 | aggregate-only units retained, not row-expanded |

## Endpoint Labels

| endpoint_label | count |
| --- | ---: |
| aggregate_cross_check | 1 |
| balance_only | 660 |
| exact_first_success_endpoint | 65 |
| exact_square_witness_endpoint | 73 |
| public_window_only | 95 |
| residue_density_only | 7 |
| retained_factor_payload_endpoint | 90 |
| rounding_policy_only | 135 |
| source_only | 1842 |
| unjoined_fail_closed | 3 |
| unsupported_fermat_endpoint | 1 |

## Verdict Counts

| verdict | count |
| --- | ---: |
| endpoint_rows | 228 |
| nonendpoint_rows | 2741 |
| fail_closed_rows | 3 |

## Guard Counters

| guard | value |
| --- | ---: |
| p111_variants_silently_dropped | 0 |
| p174_rows_silently_dropped | 0 |
| p179_rows_silently_dropped | 0 |
| aggregate_units_row_expanded_by_guess | 0 |
| public_window_only_rows_promoted | 0 |
| rounding_policy_only_rows_promoted | 0 |
| balance_only_rows_promoted | 0 |
| source_only_rows_promoted | 0 |
| residue_density_only_rows_promoted | 0 |
| unsupported_fermat_endpoint_rows_promoted | 0 |
| inherited_drift | 0 |
