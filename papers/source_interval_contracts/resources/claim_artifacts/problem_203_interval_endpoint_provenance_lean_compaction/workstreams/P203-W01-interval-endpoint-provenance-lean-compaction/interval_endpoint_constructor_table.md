# P203 Interval Endpoint Constructor Table

| Predecessor | Label | P203 constructor | Count | Endpoint permission | Evidence requirement | Verdict |
| --- | --- | --- | ---: | --- | --- | --- |
| P163 | `joint_interval_intersection` | `positive_width_denied` | 1 | false | no endpoint permission; fail closed without accepted endpoint evidence | `endpoint_denied_positive_width` |
| P163 | `mixed_source_union` | `source_only_denied` | 1 | false | no endpoint permission; fail closed without accepted endpoint evidence | `endpoint_denied_source_only` |
| P163 | `positive_width_interval` | `positive_width_denied` | 1 | false | no endpoint permission; fail closed without accepted endpoint evidence | `endpoint_denied_positive_width` |
| P163 | `quotient_band` | `positive_width_denied` | 1 | false | no endpoint permission; fail closed without accepted endpoint evidence | `endpoint_denied_positive_width` |
| P163 | `reciprocal_band` | `positive_width_denied` | 1 | false | no endpoint permission; fail closed without accepted endpoint evidence | `endpoint_denied_positive_width` |
| P163 | `singleton_direct_divisibility` | `singleton_direct_divisibility` | 1 | true | retained singleton direct-divisibility evidence | `endpoint_allowed_singleton_direct_divisibility` |
| P163 | `unsupported_interval_endpoint` | `unsupported_interval_endpoint` | 1 | false | no endpoint permission; fail closed without accepted endpoint evidence | `endpoint_denied_unsupported` |
| P169 | `factor_interval_normal_form:accept_endpoint_permission` | `singleton_direct_divisibility` | 1 | true | retained singleton direct-divisibility evidence | `endpoint_allowed_singleton_direct_divisibility` |
| P169 | `factor_interval_normal_form:reject_interval_only_positive_width` | `positive_width_denied` | 5 | false | no endpoint permission; fail closed without accepted endpoint evidence | `endpoint_denied_positive_width` |
| P169 | `factor_interval_normal_form:reject_unsupported_or_ambiguous_endpoint` | `unsupported_interval_endpoint` | 1 | false | no endpoint permission; fail closed without accepted endpoint evidence | `endpoint_denied_unsupported` |
| P169 | `interval_catalogue_row:reject_interval_only_positive_width` | `positive_width_denied` | 90 | false | no endpoint permission; fail closed without accepted endpoint evidence | `endpoint_denied_positive_width` |
| P169 | `joint_intersection:reject_interval_only_positive_width` | `positive_width_denied` | 336 | false | no endpoint permission; fail closed without accepted endpoint evidence | `endpoint_denied_positive_width` |
| P169 | `joint_intersection:reject_interval_only_singleton_without_endpoint_provenance` | `source_only_denied` | 60 | false | no endpoint permission; fail closed without accepted endpoint evidence | `endpoint_denied_missing_payload` |
| P169 | `positive_width_no_endpoint:reject_endpoint_control_without_public_discovery_permission` | `positive_width_denied` | 96 | false | no endpoint permission; fail closed without accepted endpoint evidence | `endpoint_denied_positive_width` |
| P169 | `positive_width_no_endpoint:reject_interval_only_positive_width` | `positive_width_denied` | 1196 | false | no endpoint permission; fail closed without accepted endpoint evidence | `endpoint_denied_positive_width` |
| P169 | `quotient_band_composition:reject_interval_only_positive_width` | `positive_width_denied` | 672 | false | no endpoint permission; fail closed without accepted endpoint evidence | `endpoint_denied_positive_width` |
| P169 | `quotient_band_composition:reject_interval_only_singleton_without_endpoint_provenance` | `source_only_denied` | 60 | false | no endpoint permission; fail closed without accepted endpoint evidence | `endpoint_denied_missing_payload` |
| P169 | `reciprocal_band_composition:reject_interval_only_positive_width` | `positive_width_denied` | 337 | false | no endpoint permission; fail closed without accepted endpoint evidence | `endpoint_denied_positive_width` |
| P169 | `reciprocal_band_composition:reject_interval_only_singleton_without_endpoint_provenance` | `source_only_denied` | 59 | false | no endpoint permission; fail closed without accepted endpoint evidence | `endpoint_denied_missing_payload` |
| P169 | `singleton_endpoint_certificate:accept_endpoint_permission` | `singleton_direct_divisibility` | 335 | true | retained singleton direct-divisibility evidence | `endpoint_allowed_singleton_direct_divisibility` |
| P169 | `singleton_endpoint_certificate:accept_endpoint_permission` | `source_provenance_present` | 15 | true | retained predecessor endpoint provenance | `endpoint_allowed_source_provenance_present` |
| P169 | `unsupported_interval_factor_claim:reject_unsupported_or_ambiguous_endpoint` | `unsupported_interval_endpoint` | 18 | false | no endpoint permission; fail closed without accepted endpoint evidence | `endpoint_denied_unsupported` |
| P190 | `mixed_prime_bits:endpoint_denied_source_only` | `source_only_denied` | 13 | false | no endpoint permission; fail closed without accepted endpoint evidence | `endpoint_denied_source_only` |
| P190 | `mixed_radix_source:endpoint_denied_source_only` | `source_only_denied` | 2266 | false | no endpoint permission; fail closed without accepted endpoint evidence | `endpoint_denied_source_only` |
| P190 | `positive_width_interval:endpoint_denied_positive_width` | `positive_width_denied` | 184 | false | no endpoint permission; fail closed without accepted endpoint evidence | `endpoint_denied_positive_width` |
| P190 | `singleton_direct_divisibility:endpoint_allowed_singleton_direct_divisibility` | `singleton_direct_divisibility` | 90 | true | retained singleton direct-divisibility evidence | `endpoint_allowed_singleton_direct_divisibility` |
| P190 | `source_only_context:endpoint_denied_missing_payload` | `source_only_denied` | 34 | false | no endpoint permission; fail closed without accepted endpoint evidence | `endpoint_denied_missing_payload` |
| P190 | `supplied_high_bits:endpoint_denied_source_only` | `source_only_denied` | 14 | false | no endpoint permission; fail closed without accepted endpoint evidence | `endpoint_denied_source_only` |
| P190 | `supplied_low_bits:endpoint_denied_source_only` | `source_only_denied` | 34 | false | no endpoint permission; fail closed without accepted endpoint evidence | `endpoint_denied_source_only` |
| P190 | `unsupported_supplied_bit_endpoint:endpoint_denied_unsupported` | `unsupported_interval_endpoint` | 6 | false | no endpoint permission; fail closed without accepted endpoint evidence | `endpoint_denied_unsupported` |
| P190 | `P190 endpoint_payload_present zero-count vocabulary guard` | `endpoint_payload_present` | 0 | true | retained endpoint payload | `endpoint_allowed_endpoint_payload_present` |
| P190 | `P190 unjoined_fail_closed zero-count vocabulary guard` | `unjoined_fail_closed` | 0 | false | no endpoint permission; fail closed without accepted endpoint evidence | `endpoint_denied_unjoined` |
| P112 | `finiteCandidateIntersection zero-count vocabulary guard` | `finite_candidate_set` | 0 | false | no endpoint permission; fail closed without accepted endpoint evidence | `endpoint_denied_source_only` |
| P112/P134 | `supplied closed interval without endpoint payload` | `supplied_closed_interval` | 0 | false | no endpoint permission; fail closed without accepted endpoint evidence | `endpoint_denied_source_only` |
