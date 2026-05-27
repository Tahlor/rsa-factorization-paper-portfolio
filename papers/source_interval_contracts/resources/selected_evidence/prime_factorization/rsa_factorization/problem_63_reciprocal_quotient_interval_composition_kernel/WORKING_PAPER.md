# Working Paper

This draft is intentionally sparse. Claims here are limited to checked evidence
recorded in `CLAIMS.yaml`.

## Current Draft Boundary

P063 is a composition-kernel track over explicit RSA semiprime leakage rows. It
does not introduce a new source of leakage and does not claim an RSA break. The
first target is a reciprocal-only theorem/replay artifact:

- input semantics: supplied band for `floor(2^T / p)` plus declared balanced
  factor range;
- output semantics: exact candidate p-interval used by direct interval
  enumeration;
- evidence threshold: Lean-checked theorem plus zero-mismatch CPU replay over
  the selected P019 reciprocal rows.

## P063-W01 Reciprocal Composition Evidence

P063-W01 proves a standalone reciprocal composition boundary in Lean. The
checked theorem `P063.reciprocal_positive_band_range_intersection_exact` states
that for `0 < y_min`, membership in a supplied reciprocal leak band together
with a declared factor range is equivalent to membership in the intersection of
the reciprocal endpoint interval and that same declared range. The checked
theorem `P063.reciprocal_zero_band_range_intersection_exact` covers the
`y_min = 0` side case by replacing the unavailable reciprocal upper endpoint
with the declared `factor_hi` bound.

The accompanying exact CPU replay covers all 396 P019 rows with
`leak_model == "reciprocal_floor_2T_over_p"` and reports zero interval endpoint,
total-width, or expected-factor-containment mismatches.

This supports only explicit reciprocal fixture rows and exact endpoint
composition. It does not support ordinary RSA leakage, quotient composition,
practical breakage, or a speed-up claim.

## P063-W02 Quotient Composition Evidence

P063-W02 proves the quotient-side composition boundary in Lean. The checked
theorem `P063.quotient_positive_band_range_witness_intersection_exact` states
that for `0 < z_min`, membership in a supplied quotient leak band together with
a declared factor range is equivalent to membership in the intersection of the
root-witness endpoint interval `rlo + 1 <= p <= rhi` and that same declared
factor range. The checked theorem
`P063.quotient_zero_band_range_witness_intersection_exact` covers the
`z_min = 0` side case by using only the lower root witness and taking the upper
endpoint from the declared `factor_hi` bound.

The accompanying exact CPU replay covers all 396 P019 rows with
`leak_model == "quotient_floor_2U_times_q_over_p"` and reports zero interval
endpoint, total-width, expected-factor-containment, or root-witness validation
mismatches. The replay validates 396 lower `RootSpec rlo (L - 1)` witnesses and
330 positive-row upper `RootSpec rhi H` witnesses.

This supports only explicit quotient fixture rows and exact endpoint
composition under the declared factor range. It does not support ordinary RSA
leakage, practical breakage, or a speed-up claim. The quotient theorem is a
P063-local range-intersection wrapper over the P029/P031 endpoint shapes, not a
new quotient arithmetic endpoint fact.

## Current Paper Position

The reciprocal and quotient templates now both have checked P063-local
composition theorems and zero-mismatch CPU replays over the matching P019 row
families. The strongest supported paper shape is a bounded theorem table for
explicit leakage rows reducing to direct interval enumeration.

Manager review 2026-05-22T08:48:16Z closed P063 on that basis. No supported
claim extends to new leakage acquisition, public-N-only RSA leakage, practical
breakage, Coppersmith or lattice speed-up, remote compute, paid APIs, private
credentials, GPU work, or routine GNFS tuning.
