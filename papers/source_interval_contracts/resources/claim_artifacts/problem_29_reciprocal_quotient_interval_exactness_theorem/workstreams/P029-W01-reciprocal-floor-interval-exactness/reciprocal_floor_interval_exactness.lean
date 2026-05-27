import Std

set_option linter.unusedVariables false

namespace P029

/--
For positive integers `S`, `f`, and `y_min`, the closed band
`y_min <= S / f <= y_max` is exactly the reciprocal endpoint interval
`S / (y_max + 1) + 1 <= f <= S / y_min`.

The hypotheses include the declared order side condition from the work order.
It is not needed by the arithmetic proof because the left side is already
inconsistent when the band is empty.
-/
theorem reciprocal_floor_interval_exact
    (S f y_min y_max : Nat)
    (hS : 0 < S)
    (hf : 0 < f)
    (hymin : 0 < y_min)
    (hyorder : y_min <= y_max) :
    (y_min <= S / f ∧ S / f <= y_max) ↔
      (S / (y_max + 1) + 1 <= f ∧ f <= S / y_min) := by
  constructor
  · intro h
    constructor
    · have hlt_div : S / f < y_max + 1 := by omega
      have hltS : S < (y_max + 1) * f :=
        (Nat.div_lt_iff_lt_mul hf).mp hlt_div
      have hltS' : S < f * (y_max + 1) := by
        simpa [Nat.mul_comm] using hltS
      have hlt : S / (y_max + 1) < f :=
        (Nat.div_lt_iff_lt_mul (Nat.succ_pos y_max)).mpr hltS'
      omega
    · have hmul : y_min * f <= S :=
        (Nat.le_div_iff_mul_le hf).mp h.1
      have hmul' : f * y_min <= S := by
        simpa [Nat.mul_comm] using hmul
      exact (Nat.le_div_iff_mul_le hymin).mpr hmul'
  · intro h
    constructor
    · have hmul : f * y_min <= S :=
        (Nat.le_div_iff_mul_le hymin).mp h.2
      have hmul' : y_min * f <= S := by
        simpa [Nat.mul_comm] using hmul
      exact (Nat.le_div_iff_mul_le hf).mpr hmul'
    · have hlt : S / (y_max + 1) < f := by omega
      have hltS : S < f * (y_max + 1) :=
        (Nat.div_lt_iff_lt_mul (Nat.succ_pos y_max)).mp hlt
      have hltS' : S < (y_max + 1) * f := by
        simpa [Nat.mul_comm] using hltS
      have hlt_div : S / f < y_max + 1 :=
        (Nat.div_lt_iff_lt_mul hf).mpr hltS'
      omega

/--
When `y_min = 0`, no reciprocal division upper endpoint `S / y_min` exists.
With a declared factor range, membership in the floor band and range is exactly
the reciprocal lower endpoint plus the declared range bounds.
-/
theorem reciprocal_floor_zero_lower_range_exact
    (S f y_max factor_lo factor_hi : Nat)
    (hS : 0 < S)
    (hf : 0 < f) :
    (0 <= S / f ∧ S / f <= y_max ∧ factor_lo <= f ∧ f <= factor_hi) ↔
      (S / (y_max + 1) + 1 <= f ∧ factor_lo <= f ∧ f <= factor_hi) := by
  constructor
  · intro h
    constructor
    · have hlt_div : S / f < y_max + 1 := by omega
      have hltS : S < (y_max + 1) * f :=
        (Nat.div_lt_iff_lt_mul hf).mp hlt_div
      have hltS' : S < f * (y_max + 1) := by
        simpa [Nat.mul_comm] using hltS
      have hlt : S / (y_max + 1) < f :=
        (Nat.div_lt_iff_lt_mul (Nat.succ_pos y_max)).mpr hltS'
      omega
    · exact h.2.2
  · intro h
    constructor
    · exact Nat.zero_le _
    · constructor
      · have hlt : S / (y_max + 1) < f := by omega
        have hltS : S < f * (y_max + 1) :=
          (Nat.div_lt_iff_lt_mul (Nat.succ_pos y_max)).mp hlt
        have hltS' : S < (y_max + 1) * f := by
          simpa [Nat.mul_comm] using hltS
        have hlt_div : S / f < y_max + 1 :=
          (Nat.div_lt_iff_lt_mul hf).mpr hltS'
        omega
      · exact h.2

end P029
