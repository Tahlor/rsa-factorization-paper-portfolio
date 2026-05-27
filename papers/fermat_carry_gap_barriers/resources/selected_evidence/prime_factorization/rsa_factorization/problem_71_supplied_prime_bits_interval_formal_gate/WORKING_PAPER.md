# Working Paper

This draft is intentionally narrow and only states claims tied to
`CLAIMS.yaml`.

## Formal Gate

P071 is a formal appendix route for supplied-prime-bit intake. The boundary is
narrow: explicitly supplied high, low, or mixed high/low bits of a single prime
factor `p` reduce to direct interval/residue enumeration baselines before any
Coppersmith interpretation.

The first worker artifact, P071-W01, checks a compact Lean gate:
`P071.highBits_from_suffix` proves high-bit interval containment for a supplied
prefix and bounded suffix; `P071.lowBits_from_quotient` proves that a supplied
low-bit value plus a power-of-two multiple has the expected residue; and
`P071.mixedBits_intro` records the mixed high/low predicate as the intersection
of the high-bit and low-bit predicates.

The accompanying CPU replay selects P038 `supplied_p_high_256_bits`, P043
`supplied_low_bits_p_univariate`, and P038
`supplied_p_high_256_low_256_mixed_bits`. It reports zero direct-baseline
mismatches and zero missing-field blockers. For P038 rows, the replay checks
machine-readable unknown-width fields against recorded symbolic `2^k` formulas;
for the P043 low-bit row, it checks the exact count `65536` as well as
`count_bits = 16`.

These claims do not imply public-`N`-only leakage, Coppersmith recovery,
lattice success, root recovery, practical factorization, or asymptotic speed-up.

## Appendix Bridge Plan

The 2026-05-22 W02 bridge instantiates the W01 predicates at the selected row
widths and produces a compact appendix table. The checked W02 theorem names are
`P071.W02.P038_supplied_p_high_256_bits_fixture`,
`P071.W02.P043_supplied_low_bits_p_univariate_fixture`,
`P071.W02.P043_supplied_low_bits_p_univariate_direct_count`, and
`P071.W02.P038_supplied_p_high_256_low_256_mixed_bits_fixture`.

The appendix bridge table records P038 `supplied_p_high_256_bits` with total
width 1024, high width 256, suffix width 768, and symbolic count `2^768`; P043
`supplied_low_bits_p_univariate` with low width 16 and exact count `65536 =
2^16`; and P038 `supplied_p_high_256_low_256_mixed_bits` with total width 1024,
high width 256, low width 256, middle width 512, and symbolic count `2^512`.
The P038 rows remain symbolic over the supplied high/low values because the
source reports retain widths and formulas but not concrete supplied values.

This bridge closed P071 on 2026-05-22 as a bounded formal appendix gate. It
does not add any public-`N`-only leakage, Coppersmith recovery, lattice success,
root recovery, practical factorization, or asymptotic speed-up claim.
