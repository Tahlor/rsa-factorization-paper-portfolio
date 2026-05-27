import Std

set_option linter.unusedVariables false

namespace P063

def inClosedInterval (lo hi x : Nat) : Prop :=
  lo <= x ∧ x <= hi

/--
A local integer square-root witness specification. `RootSpec r n` states the
two inequalities needed to use `r` as the exact natural square-root of `n`
without depending on a global square-root API.
-/
def RootSpec (r n : Nat) : Prop :=
  r * r <= n ∧ n < (r + 1) * (r + 1)

theorem lower_endpoint_exact
    (L p rlo : Nat)
    (hL : 0 < L)
    (hrlo : RootSpec rlo (L - 1)) :
    (L <= p * p) ↔ rlo + 1 <= p := by
  constructor
  · intro h
    by_cases hp : rlo + 1 <= p
    · exact hp
    have hp_le : p <= rlo := by omega
    have hsq_le : p * p <= rlo * rlo := Nat.mul_le_mul hp_le hp_le
    have hbad : L <= L - 1 := by
      exact Nat.le_trans h (Nat.le_trans hsq_le hrlo.1)
    omega
  · intro hp
    have hsq_le : (rlo + 1) * (rlo + 1) <= p * p := Nat.mul_le_mul hp hp
    have hpred_lt : L - 1 < p * p := Nat.lt_of_lt_of_le hrlo.2 hsq_le
    omega

theorem upper_endpoint_exact
    (H p rhi : Nat)
    (hrhi : RootSpec rhi H) :
    (p * p <= H) ↔ p <= rhi := by
  constructor
  · intro h
    by_cases hp : p <= rhi
    · exact hp
    have hp_ge : rhi + 1 <= p := by omega
    have hsq_le : (rhi + 1) * (rhi + 1) <= p * p := Nat.mul_le_mul hp_ge hp_ge
    have hbad : (rhi + 1) * (rhi + 1) <= H := Nat.le_trans hsq_le h
    exact False.elim ((Nat.not_le_of_gt hrhi.2) hbad)
  · intro hp
    have hsq_le : p * p <= rhi * rhi := Nat.mul_le_mul hp hp
    exact Nat.le_trans hsq_le hrhi.1

theorem square_product_interval_endpoint_exact
    (L H p rlo rhi : Nat)
    (hL : 0 < L)
    (hrlo : RootSpec rlo (L - 1))
    (hrhi : RootSpec rhi H) :
    (L <= p * p ∧ p * p <= H) ↔ inClosedInterval (rlo + 1) rhi p := by
  constructor
  · intro h
    exact ⟨(lower_endpoint_exact L p rlo hL hrlo).mp h.1,
      (upper_endpoint_exact H p rhi hrhi).mp h.2⟩
  · intro h
    exact ⟨(lower_endpoint_exact L p rlo hL hrlo).mpr h.1,
      (upper_endpoint_exact H p rhi hrhi).mpr h.2⟩

/--
P029's checked positive-`z_min` quotient-square product theorem shape, restated
locally so the P063 artifact is checked by one `lean` command.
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
P031's positive quotient witness endpoint shape, restated locally. It converts
the quotient product endpoints for `L = A/(z_max+1)+1` and `H = A/z_min` into
explicit root-witness endpoints.
-/
theorem quotient_square_floor_witness_endpoint_exact
    (A p z_min z_max rlo rhi : Nat)
    (hA : 0 < A)
    (hp : 0 < p)
    (hzmin : 0 < z_min)
    (hzorder : z_min <= z_max)
    (hrlo : RootSpec rlo ((A / (z_max + 1) + 1) - 1))
    (hrhi : RootSpec rhi (A / z_min)) :
    (z_min <= A / (p * p) ∧ A / (p * p) <= z_max) ↔
      inClosedInterval (rlo + 1) rhi p := by
  have hL : 0 < A / (z_max + 1) + 1 := Nat.succ_pos _
  exact (quotient_square_floor_product_interval_exact A p z_min z_max hA hp hzmin hzorder).trans
    (square_product_interval_endpoint_exact
      (A / (z_max + 1) + 1) (A / z_min) p rlo rhi hL hrlo hrhi)

/--
P063-local positive-`z_min` composition. Quotient leak-band membership and the
declared balanced factor range are equivalent to membership in the intersection
of the witness endpoint interval `rlo+1 <= p <= rhi` and that same declared
factor range.
-/
theorem quotient_positive_band_range_witness_intersection_exact
    (A p z_min z_max factor_lo factor_hi rlo rhi : Nat)
    (hA : 0 < A)
    (hp : 0 < p)
    (hzmin : 0 < z_min)
    (hzorder : z_min <= z_max)
    (hrlo : RootSpec rlo ((A / (z_max + 1) + 1) - 1))
    (hrhi : RootSpec rhi (A / z_min)) :
    ((z_min <= A / (p * p) ∧ A / (p * p) <= z_max) ∧
        inClosedInterval factor_lo factor_hi p) ↔
      (inClosedInterval (rlo + 1) rhi p ∧
        inClosedInterval factor_lo factor_hi p) := by
  constructor
  · intro h
    exact
      ⟨(quotient_square_floor_witness_endpoint_exact
          A p z_min z_max rlo rhi hA hp hzmin hzorder hrlo hrhi).mp h.1,
        h.2⟩
  · intro h
    exact
      ⟨(quotient_square_floor_witness_endpoint_exact
          A p z_min z_max rlo rhi hA hp hzmin hzorder hrlo hrhi).mpr h.1,
        h.2⟩

/--
P029's checked `z_min = 0` product-side theorem shape, restated locally. The
upper endpoint remains the supplied declared factor upper bound.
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

theorem quotient_square_floor_zero_lower_range_witness_exact
    (A p z_max factor_lo factor_hi rlo : Nat)
    (hA : 0 < A)
    (hp : 0 < p)
    (hrlo : RootSpec rlo ((A / (z_max + 1) + 1) - 1)) :
    (0 <= A / (p * p) ∧ A / (p * p) <= z_max ∧ factor_lo <= p ∧ p <= factor_hi) ↔
      (rlo + 1 <= p ∧ factor_lo <= p ∧ p <= factor_hi) := by
  have hL : 0 < A / (z_max + 1) + 1 := Nat.succ_pos _
  constructor
  · intro h
    have hprod := (quotient_square_floor_zero_lower_range_product_exact
      A p z_max factor_lo factor_hi hA hp).mp h
    exact ⟨(lower_endpoint_exact (A / (z_max + 1) + 1) p rlo hL hrlo).mp hprod.1,
      hprod.2⟩
  · intro h
    apply (quotient_square_floor_zero_lower_range_product_exact
      A p z_max factor_lo factor_hi hA hp).mpr
    exact ⟨(lower_endpoint_exact (A / (z_max + 1) + 1) p rlo hL hrlo).mpr h.1,
      h.2⟩

/--
P063-local `z_min = 0` composition. Only the lower root witness is needed; the
upper endpoint of the emitted p-interval is the declared `factor_hi`.
-/
theorem quotient_zero_band_range_witness_intersection_exact
    (A p z_max factor_lo factor_hi rlo : Nat)
    (hA : 0 < A)
    (hp : 0 < p)
    (hrlo : RootSpec rlo ((A / (z_max + 1) + 1) - 1)) :
    ((0 <= A / (p * p) ∧ A / (p * p) <= z_max) ∧
        inClosedInterval factor_lo factor_hi p) ↔
      (inClosedInterval (rlo + 1) factor_hi p ∧
        inClosedInterval factor_lo factor_hi p) := by
  constructor
  · intro h
    have hflat :
        0 <= A / (p * p) ∧ A / (p * p) <= z_max ∧ factor_lo <= p ∧ p <= factor_hi := by
      exact ⟨h.1.1, h.1.2, h.2.1, h.2.2⟩
    have hw := (quotient_square_floor_zero_lower_range_witness_exact
      A p z_max factor_lo factor_hi rlo hA hp hrlo).mp hflat
    exact ⟨⟨hw.1, hw.2.2⟩, ⟨hw.2.1, hw.2.2⟩⟩
  · intro h
    have hflat :
        rlo + 1 <= p ∧ factor_lo <= p ∧ p <= factor_hi := by
      exact ⟨h.1.1, h.2.1, h.2.2⟩
    have hw := (quotient_square_floor_zero_lower_range_witness_exact
      A p z_max factor_lo factor_hi rlo hA hp hrlo).mpr hflat
    exact ⟨⟨hw.1, hw.2.1⟩, ⟨hw.2.2.1, hw.2.2.2⟩⟩

end P063
