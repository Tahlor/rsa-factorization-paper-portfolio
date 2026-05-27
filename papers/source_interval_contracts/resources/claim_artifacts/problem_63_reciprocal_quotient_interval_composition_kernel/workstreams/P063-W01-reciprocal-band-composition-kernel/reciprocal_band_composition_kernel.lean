import Std

set_option linter.unusedVariables false

namespace P063

def inClosedInterval (lo hi x : Nat) : Prop :=
  lo <= x ∧ x <= hi

/--
Local copy of the reciprocal endpoint fact used by P063.  For positive
integers `S`, `f`, and `y_min`, the floor band is exactly the reciprocal
endpoint interval.
-/
theorem reciprocal_floor_interval_exact
    (S f y_min y_max : Nat)
    (hS : 0 < S)
    (hf : 0 < f)
    (hymin : 0 < y_min)
    (hyorder : y_min <= y_max) :
    (y_min <= S / f ∧ S / f <= y_max) ↔
      inClosedInterval (S / (y_max + 1) + 1) (S / y_min) f := by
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
    · have hlt : S / (y_max + 1) < f := Nat.lt_of_succ_le h.1
      have hltS : S < f * (y_max + 1) :=
        (Nat.div_lt_iff_lt_mul (Nat.succ_pos y_max)).mp hlt
      have hltS' : S < (y_max + 1) * f := by
        simpa [Nat.mul_comm] using hltS
      have hlt_div : S / f < y_max + 1 :=
        (Nat.div_lt_iff_lt_mul hf).mpr hltS'
      omega

/--
Composition theorem for the normal P019 reciprocal rows.  Membership in an
explicit reciprocal leak band together with a declared factor range is exactly
membership in the intersection of the reciprocal endpoint interval and that
declared range.
-/
theorem reciprocal_positive_band_range_intersection_exact
    (S p y_min y_max factor_lo factor_hi : Nat)
    (hS : 0 < S)
    (hp : 0 < p)
    (hymin : 0 < y_min)
    (hyorder : y_min <= y_max) :
    ((y_min <= S / p ∧ S / p <= y_max) ∧
        inClosedInterval factor_lo factor_hi p) ↔
      (inClosedInterval (S / (y_max + 1) + 1) (S / y_min) p ∧
        inClosedInterval factor_lo factor_hi p) := by
  constructor
  · intro h
    exact
      ⟨(reciprocal_floor_interval_exact S p y_min y_max hS hp hymin hyorder).mp h.1,
        h.2⟩
  · intro h
    exact
      ⟨(reciprocal_floor_interval_exact S p y_min y_max hS hp hymin hyorder).mpr h.1,
        h.2⟩

/--
When the lower leak value is zero, the reciprocal upper endpoint `S / y_min`
is not formed.  The upper side of the composed interval is supplied by the
declared factor upper bound.
-/
theorem reciprocal_zero_band_range_intersection_exact
    (S p y_max factor_lo factor_hi : Nat)
    (hS : 0 < S)
    (hp : 0 < p) :
    ((0 <= S / p ∧ S / p <= y_max) ∧
        inClosedInterval factor_lo factor_hi p) ↔
      (inClosedInterval (S / (y_max + 1) + 1) factor_hi p ∧
        inClosedInterval factor_lo factor_hi p) := by
  constructor
  · intro h
    constructor
    · constructor
      · have hlt_div : S / p < y_max + 1 := by omega
        have hltS : S < (y_max + 1) * p :=
          (Nat.div_lt_iff_lt_mul hp).mp hlt_div
        have hltS' : S < p * (y_max + 1) := by
          simpa [Nat.mul_comm] using hltS
        have hlt : S / (y_max + 1) < p :=
          (Nat.div_lt_iff_lt_mul (Nat.succ_pos y_max)).mpr hltS'
        omega
      · exact h.2.2
    · exact h.2
  · intro h
    constructor
    · constructor
      · exact Nat.zero_le _
      · have hlt : S / (y_max + 1) < p := Nat.lt_of_succ_le h.1.1
        have hltS : S < p * (y_max + 1) :=
          (Nat.div_lt_iff_lt_mul (Nat.succ_pos y_max)).mp hlt
        have hltS' : S < (y_max + 1) * p := by
          simpa [Nat.mul_comm] using hltS
        have hlt_div : S / p < y_max + 1 :=
          (Nat.div_lt_iff_lt_mul hp).mpr hltS'
        omega
    · exact h.2

end P063
