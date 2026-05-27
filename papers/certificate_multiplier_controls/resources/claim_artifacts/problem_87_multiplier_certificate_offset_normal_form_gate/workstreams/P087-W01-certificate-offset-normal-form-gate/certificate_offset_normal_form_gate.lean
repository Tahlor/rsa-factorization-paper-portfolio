import Std

/-!
P087-W01 supplied multiplier certificate offset normal-form gate.

This standalone Std-only file separates a generic square-congruence transfer
row from an exact Fermat difference-of-squares row.  A supplied certificate for
`T = k*N` enters offset accounting only after the exact row condition
`x*x = T + y*y` is available.
-/

def IsCeilSqrtWitness (s T : Nat) : Prop :=
  (s = 0 ∨ (s - 1) * (s - 1) < T) ∧ T <= s * s

def SameParityFactorPairWithMidpoint
    (T u v A B : Nat) : Prop :=
  T = u * v ∧ u <= v ∧ v = u + 2 * B ∧ A = u + B

def MinimumSameParityMidpoint (T A0 : Nat) : Prop :=
  ∀ u v A B, SameParityFactorPairWithMidpoint T u v A B -> A0 <= A

def FirstFermatSuccessAtOffset (T s offset B : Nat) : Prop :=
  (s + offset) * (s + offset) = T + B * B ∧
  ∀ offset', offset' < offset -> ¬ ∃ b, (s + offset') * (s + offset') = T + b * b

def FermatOffsetRowAt (T s offset B : Nat) : Prop :=
  (s + offset) * (s + offset) = T + B * B

theorem exact_certificate_row_at_offset
    {k N T x y s : Nat}
    (_hT : T = k * N)
    (_hs : IsCeilSqrtWitness s T)
    (hsx : s <= x)
    (hrow : x * x = T + y * y) :
    FermatOffsetRowAt T s (x - s) y := by
  have hoff : s + (x - s) = x := by
    omega
  unfold FermatOffsetRowAt
  rw [hoff]
  exact hrow

theorem square_gap_induces_factor_pair_product
    {T a b : Nat}
    (hb : b <= a)
    (hgap : a * a = T + b * b) :
    (a - b) * (a + b) = T := by
  apply Int.ofNat.inj
  have hsub : ((a - b : Nat) : Int) = (a : Int) - (b : Int) := by
    omega
  have hcast : ((a : Int) * (a : Int)) = (T : Int) + (b : Int) * (b : Int) := by
    omega
  have hint : ((a : Int) - (b : Int)) * ((a : Int) + (b : Int)) = (T : Int) := by
    grind
  simpa [hsub] using hint

theorem square_row_half_gap_le_midpoint
    {T a b : Nat}
    (hTpos : 0 < T)
    (hgap : a * a = T + b * b) :
    b <= a := by
  by_cases hb : b <= a
  · exact hb
  · have hab : a < b := Nat.lt_of_not_ge hb
    have hsq_lt : a * a < b * b := Nat.mul_self_lt_mul_self hab
    omega

theorem exact_row_induces_same_parity_factor_pair
    {T x y : Nat}
    (hTpos : 0 < T)
    (hrow : x * x = T + y * y) :
    SameParityFactorPairWithMidpoint T (x - y) (x + y) x y := by
  have hyx : y <= x := square_row_half_gap_le_midpoint hTpos hrow
  constructor
  · exact (square_gap_induces_factor_pair_product hyx hrow).symm
  constructor
  · omega
  constructor
  · omega
  · omega

theorem no_earlier_square_from_minimum_same_parity_midpoint
    {T A0 s : Nat}
    (hTpos : 0 < T)
    (hmin : MinimumSameParityMidpoint T A0) :
    ∀ a, s <= a -> a < A0 -> ¬ ∃ b, a * a = T + b * b := by
  intro a _hsa haA hsq
  rcases hsq with ⟨b, hgap⟩
  have hpair :
      SameParityFactorPairWithMidpoint T (a - b) (a + b) a b :=
    exact_row_induces_same_parity_factor_pair hTpos hgap
  have hAle : A0 <= a := hmin (a - b) (a + b) a b hpair
  omega

theorem exact_certificate_first_success_from_minimum_midpoint
    {k N T x y s : Nat}
    (hTpos : 0 < T)
    (hT : T = k * N)
    (hs : IsCeilSqrtWitness s T)
    (hsx : s <= x)
    (hrow : x * x = T + y * y)
    (hmin : MinimumSameParityMidpoint T x) :
    FirstFermatSuccessAtOffset T s (x - s) y := by
  constructor
  · exact exact_certificate_row_at_offset hT hs hsx hrow
  · intro offset' hoffset hsq
    have hrow_ge : s <= s + offset' := by
      omega
    have hrow_lt : s + offset' < x := by
      omega
    exact
      (no_earlier_square_from_minimum_same_parity_midpoint hTpos hmin)
        (s + offset') hrow_ge hrow_lt hsq
