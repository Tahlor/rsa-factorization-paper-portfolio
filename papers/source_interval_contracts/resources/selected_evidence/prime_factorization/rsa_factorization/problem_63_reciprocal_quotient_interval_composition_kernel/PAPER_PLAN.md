# Paper Plan

## Target Shape

A theorem table showing explicit reciprocal/quotient leaks reduce to direct interval enumeration, with checked endpoint composition.

## Core Claim

Promoted for the reciprocal and quotient templates: explicitly supplied
reciprocal leak bands `floor(2^T/p) in [y_min, y_max]` and quotient leak bands
`floor(2^U*q/p) in [z_min, z_max]`, when intersected with the declared
balanced factor range, are exactly the factor candidate intervals used by the
P019 direct enumeration baseline. Evidence is
`P063.reciprocal_positive_band_range_intersection_exact`,
`P063.reciprocal_zero_band_range_intersection_exact`,
`P063.quotient_positive_band_range_witness_intersection_exact`,
`P063.quotient_zero_band_range_witness_intersection_exact`, and zero-mismatch
replays of all 396 matching P019 rows for each family.

## Baseline

- P019 direct interval catalogue for explicit reciprocal and quotient leakage.
- P029-W01 reciprocal floor endpoint theorem plus all-row reciprocal replay.
- P029-W02 quotient-square product endpoint theorem plus all-row quotient
  replay.
- P031-W01 sqrt-free endpoint kernel for quotient square-product intervals.

## Figure/Table/Theorem Plan

- Theorem 1: reciprocal leak-band plus declared factor-range composition to an
  exact p-interval. P063-W01 proves the positive `y_min` and zero-lower variants.
- Table 1: all 396 P019 reciprocal rows replayed by P063-W01, with zero
  endpoint, interval-width, and expected-factor-containment mismatches.
- Theorem 2: quotient leak-band composition using P029-W02 product endpoints
  and P031 root-witness endpoints, including the declared factor-range
  intersection used by the P019 quotient replay rows. P063-W02 proves the
  positive `z_min` and zero-lower variants.
- Table 2: all 396 P019 quotient rows replayed by P063-W02, with zero
  endpoint, interval-width, expected-factor-containment, and root-witness
  validation mismatches.

## Reviewer Risks

- The work may collapse into appendix packaging of P029 unless P063-W01 states
  a reusable theorem that includes the declared factor-range intersection and
  exact replay convention.
- No claim should imply ordinary public-N leakage, practical RSA breakage,
  Coppersmith/lattice speed-up, or broader side-channel acquisition.
- The quotient theorem is still a composition wrapper over P029/P031 endpoint
  shapes; the paper must not overstate it as a new arithmetic endpoint fact.

## Manager Disposition

Closed by manager review 2026-05-22T08:48:16Z as a bounded theorem-table
artifact. The reciprocal and quotient row families both have checked
P063-local declared-range composition theorems and zero-mismatch replays. No
additional solver work order is open.
