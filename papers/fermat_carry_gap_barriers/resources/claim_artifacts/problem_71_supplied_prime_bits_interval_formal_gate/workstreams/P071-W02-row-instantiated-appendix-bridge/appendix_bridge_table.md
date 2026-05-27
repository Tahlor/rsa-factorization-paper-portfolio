# P071-W02 Appendix Bridge Table

Source: W01 replay report
`problem_71_supplied_prime_bits_interval_formal_gate/workstreams/P071-W01-supplied-bit-interval-formal-gate/supplied_bit_replay_report.json`.

| Row | Source problem | Role | Retained width fields | Direct baseline count | Checked W02 fixture | Limitation |
|---|---:|---|---|---|---|---|
| `supplied_p_high_256_bits` | P038 | high bits of `p` | total width 1024; supplied `p_high_bits = 256`; suffix width 768 | symbolic `2^768`; source records formula text, not an exact integer count | `P071.W02.P038_supplied_p_high_256_bits_fixture` | Symbolic over supplied `p_top_256`; no public-`N`-only leakage, Coppersmith recovery, lattice success, factor recovery, or speed-up claim. |
| `supplied_low_bits_p_univariate` | P043 | low bits of `p` | supplied `p_low_bits = 16`; quotient enumeration width 16 | exact `65536`, symbolic `2^16` | `P071.W02.P043_supplied_low_bits_p_univariate_fixture`; `P071.W02.P043_supplied_low_bits_p_univariate_direct_count` | Symbolic over supplied `p_low_16`; no public-`N`-only leakage, Coppersmith recovery, lattice success, factor recovery, or speed-up claim. |
| `supplied_p_high_256_low_256_mixed_bits` | P038 | same-prime high/low bits of `p` | total width 1024; supplied `p_high_bits = 256`; supplied `p_low_bits = 256`; middle width 512 | symbolic `2^512`; source records formula text, not an exact integer count | `P071.W02.P038_supplied_p_high_256_low_256_mixed_bits_fixture` | Symbolic over supplied `p_top_256` and `p_low_256`; checked as a high/low intersection gate, not as root recovery or factorization. |

W01 replay status for these rows: zero direct-baseline mismatches and zero
missing-field blockers. The P038 rows retain width fields and formula text but
not concrete supplied bit values or exact integer baseline counts, so the W02
fixtures keep those supplied values symbolic.
