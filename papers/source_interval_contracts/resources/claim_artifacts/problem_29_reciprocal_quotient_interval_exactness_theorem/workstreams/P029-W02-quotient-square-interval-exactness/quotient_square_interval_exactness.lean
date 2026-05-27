import Std

set_option linter.unusedVariables false

namespace P029

/--
For positive integers `A`, `p`, and `z_min`, the closed band
`z_min <= A / p^2 <= z_max` is exactly the product endpoint interval
`A / (z_max + 1) + 1 <= p^2 <= A / z_min`.

This is the floor-division part of the quotient-square endpoint theorem. The
local Lean `Std` environment used for this workstream does not provide a
standard natural-number square-root constant, so the final conversion from
`p^2` bounds to square-root endpoints is recorded in `RESULT.md` as the
remaining formalization blocker.
-/
theorem quotient_square_floor_product_interval_exact
    (A p z_min z_max : Nat)
    (hA : 0 < A)
    (hp : 0 < p)
    (hzmin : 0 < z_min)
    (hzorder : z_min <= z_max) :
    (z_min <= A / (p * p) ∧ A / (p * p) <= z_max) ↔
      (A / (z_max + 1) + 1 <= p * p ∧ p * p <= A / z_min) := by
  have hp2 : 0 < p * p := Nat.mul_pos hp hp
  constructor
  · intro h
    constructor
    · have hlt_div : A / (p * p) < z_max + 1 := by omega
      have hltA : A < (z_max + 1) * (p * p) :=
        (Nat.div_lt_iff_lt_mul hp2).mp hlt_div
      have hltA' : A < (p * p) * (z_max + 1) := by
        simpa [Nat.mul_comm] using hltA
      have hlt : A / (z_max + 1) < p * p :=
        (Nat.div_lt_iff_lt_mul (Nat.succ_pos z_max)).mpr hltA'
      omega
    · have hmul : z_min * (p * p) <= A :=
        (Nat.le_div_iff_mul_le hp2).mp h.1
      have hmul' : (p * p) * z_min <= A := by
        simpa [Nat.mul_comm] using hmul
      exact (Nat.le_div_iff_mul_le hzmin).mpr hmul'
  · intro h
    constructor
    · have hmul : (p * p) * z_min <= A :=
        (Nat.le_div_iff_mul_le hzmin).mp h.2
      have hmul' : z_min * (p * p) <= A := by
        simpa [Nat.mul_comm] using hmul
      exact (Nat.le_div_iff_mul_le hp2).mpr hmul'
    · have hlt : A / (z_max + 1) < p * p := by omega
      have hltA : A < (p * p) * (z_max + 1) :=
        (Nat.div_lt_iff_lt_mul (Nat.succ_pos z_max)).mp hlt
      have hltA' : A < (z_max + 1) * (p * p) := by
        simpa [Nat.mul_comm] using hltA
      have hlt_div : A / (p * p) < z_max + 1 :=
        (Nat.div_lt_iff_lt_mul hp2).mpr hltA'
      omega

/--
When `z_min = 0`, no division endpoint `A / z_min` exists. With a declared
factor range, membership in the quotient-square floor band and range is
equivalent to the lower product endpoint plus that declared range.
-/
theorem quotient_square_floor_zero_lower_range_product_exact
    (A p z_max factor_lo factor_hi : Nat)
    (hA : 0 < A)
    (hp : 0 < p) :
    (0 <= A / (p * p) ∧ A / (p * p) <= z_max ∧ factor_lo <= p ∧ p <= factor_hi) ↔
      (A / (z_max + 1) + 1 <= p * p ∧ factor_lo <= p ∧ p <= factor_hi) := by
  have hp2 : 0 < p * p := Nat.mul_pos hp hp
  constructor
  · intro h
    constructor
    · have hlt_div : A / (p * p) < z_max + 1 := by omega
      have hltA : A < (z_max + 1) * (p * p) :=
        (Nat.div_lt_iff_lt_mul hp2).mp hlt_div
      have hltA' : A < (p * p) * (z_max + 1) := by
        simpa [Nat.mul_comm] using hltA
      have hlt : A / (z_max + 1) < p * p :=
        (Nat.div_lt_iff_lt_mul (Nat.succ_pos z_max)).mpr hltA'
      omega
    · exact h.2.2
  · intro h
    constructor
    · exact Nat.zero_le _
    · constructor
      · have hlt : A / (z_max + 1) < p * p := by omega
        have hltA : A < (p * p) * (z_max + 1) :=
          (Nat.div_lt_iff_lt_mul (Nat.succ_pos z_max)).mp hlt
        have hltA' : A < (z_max + 1) * (p * p) := by
          simpa [Nat.mul_comm] using hltA
        have hlt_div : A / (p * p) < z_max + 1 :=
          (Nat.div_lt_iff_lt_mul hp2).mpr hltA'
        omega
      · exact h.2

end P029
