# P059-W02 Fixture Coverage

W01 fixture SHA256: `2f3792486f3f48cff24dfdf4214daca1face8c07ca1bf67b57e72333207b4fa0`

| row id | class | expected | branch | N | x | y | declared d | W02 mapping |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | --- |
| w03_original_malformed_32-0_factor_recovery_sample_0 | w03_original_malformed_compact | reject/SQUARE_CONGRUENCE_MISMATCH | Branch.plus | 2386591561 | 2162071595 | 2097791289 | 47609 | Lean theorem: `w03_original_malformed_32_0_sample_0_square_mismatch`, `w03_original_malformed_32_0_sample_0_not_accepted` |
| w03_original_malformed_32-0_factor_recovery_sample_1 | w03_original_malformed_compact | reject/SQUARE_CONGRUENCE_MISMATCH | Branch.plus | 2386591561 | 1864461850 | 114263408 | 47609 | covered by W01 replay: not selected for W02 theorem table |
| w03_original_malformed_32-0_factor_recovery_sample_2 | w03_original_malformed_compact | reject/SQUARE_CONGRUENCE_MISMATCH | Branch.plus | 2386591561 | 384597134 | 972402193 | 47609 | covered by W01 replay: not selected for W02 theorem table |
| w03_original_malformed_32-1_factor_recovery_sample_0 | w03_original_malformed_compact | reject/SQUARE_CONGRUENCE_MISMATCH | Branch.minus | 2954349899 | 753930672 | 1263258949 | 47287 | Lean theorem: `w03_original_malformed_32_1_sample_0_square_mismatch`, `w03_original_malformed_32_1_sample_0_not_accepted` |
| w04_compact_repair_32-0_factor_recovery_sample_0 | w04_repairable_corrected_compact | accept/ACCEPT | Branch.minus | 2386591561 | 2162071595 | 1811955009 | 47609 | Lean theorem: `w04_compact_repair_32_0_sample_0_accepts` |
| w04_compact_trivial_32-0_factor_recovery_sample_1 | w04_corrected_but_trivial_compact | reject/STRICT_NONTRIVIAL_BOUNDS | Branch.minus | 2386591561 | 1864461850 | 1864461850 | 2386591561 | Lean theorem: `w04_compact_trivial_32_0_sample_1_strict_bounds_reject`, `w04_compact_trivial_32_0_sample_1_not_accepted` |
| w04_compact_repair_32-0_factor_recovery_sample_2 | w04_repairable_corrected_compact | accept/ACCEPT | Branch.plus | 2386591561 | 384597134 | 1535759490 | 47609 | Lean theorem: `w04_compact_repair_32_0_sample_2_accepts` |
| w04_compact_trivial_32-1_factor_recovery_sample_0 | w04_corrected_but_trivial_compact | reject/STRICT_NONTRIVIAL_BOUNDS | Branch.minus | 2954349899 | 753930672 | 753930672 | 2954349899 | covered by W01 replay: not selected for W02 theorem table |
| w04_corrected_certificate_0_32-0 | w04_corrected_certificate_sample | accept/ACCEPT | Branch.minus | 2386591561 | 781904 | 20160 | 47609 | Lean theorem: `w04_corrected_certificate_0_32_0_accepts` |
| w04_corrected_certificate_16334_40-0 | w04_corrected_certificate_sample | accept/ACCEPT | Branch.minus | 777661721203 | 715440006574 | 837 | 772691 | Lean theorem: `w04_corrected_certificate_16334_40_0_accepts` |
| w04_corrected_certificate_19051_48-0 | w04_corrected_certificate_sample | accept/ACCEPT | Branch.minus | 201823560963383 | 181788444309751 | 4067 | 15955553 | Lean theorem: `w04_corrected_certificate_19051_48_0_accepts` |
| w04_corrected_certificate_19570_56-0 | w04_corrected_certificate_sample | accept/ACCEPT | Branch.minus | 36969417508919171 | 26597978856362228 | 59769173750 | 259598453 | Lean theorem: `w04_corrected_certificate_19570_56_0_accepts` |
| deliberate_missing_y_field | deliberate_malformed_dependency | reject/MISSING_FIELD | Branch.minus | 2386591561 | 781904 | 20160 | 47609 | schema boundary only: missing field or branch outside the Lean branch type |
| deliberate_wrong_branch | deliberate_malformed_dependency | reject/BAD_BRANCH | not encoded | 2386591561 | 781904 | 20160 | 47609 | schema boundary only: missing field or branch outside the Lean branch type |
| deliberate_mismatched_declared_gcd | deliberate_malformed_dependency | reject/DECLARED_GCD_MISMATCH | Branch.minus | 2386591561 | 781904 | 20160 | 47610 | Lean theorem: `deliberate_declared_gcd_mismatch_reject`, `deliberate_declared_gcd_mismatch_not_accepted` |
| deliberate_failed_strict_nontrivial_bounds | deliberate_malformed_dependency | reject/STRICT_NONTRIVIAL_BOUNDS | Branch.minus | 2386591561 | 20160 | 20160 | 2386591561 | Lean theorem: `deliberate_failed_strict_bounds_reject`, `deliberate_failed_strict_bounds_not_accepted` |
