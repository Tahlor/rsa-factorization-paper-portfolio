import Std

/-!
P069-W01 same-parity minimum-offset Fermat gate certificate.

This standalone Std-only file refines the P034 explicit no-earlier-square
premise.  A supplied same-parity factor pair of `T` with midpoint `A0` is the
first Fermat square row from a ceil-square-root witness `s` when `A0` is no
larger than the midpoint of every same-parity factor pair of `T`.
-/

def IsCeilSqrtWitness (s T : Nat) : Prop :=
  (s = 0 ∨ (s - 1) * (s - 1) < T) ∧ T <= s * s

def SameParityFactorPairWithMidpoint
    (T u v A B : Nat) : Prop :=
  T = u * v ∧ u <= v ∧ v = u + 2 * B ∧ A = u + B

def MinimumSameParityMidpoint (T A0 : Nat) : Prop :=
  ∀ u v A B, SameParityFactorPairWithMidpoint T u v A B -> A0 <= A

def NoEarlierFermatSquare (T s A : Nat) : Prop :=
  ∀ a, s <= a -> a < A -> ¬ ∃ b, a * a = T + b * b

def FirstFermatSuccessAtOffset (T s offset B : Nat) : Prop :=
  (s + offset) * (s + offset) = T + B * B ∧
  ∀ offset', offset' < offset -> ¬ ∃ b, (s + offset') * (s + offset') = T + b * b

theorem square_gap_identity (u B : Nat) :
    (u + B) * (u + B) = u * (u + 2 * B) + B * B := by
  grind

theorem factor_pair_midpoint_square_gap
    {T u v A B : Nat}
    (hpair : SameParityFactorPairWithMidpoint T u v A B) :
    A * A = T + B * B := by
  rcases hpair with ⟨hT, _huv, hv, hA⟩
  subst A
  subst v
  rw [hT]
  exact square_gap_identity u B

theorem ceil_sqrt_le_of_sq_ge
    {s T x : Nat}
    (hs : IsCeilSqrtWitness s T)
    (hx : T <= x * x) :
    s <= x := by
  by_cases hle : s <= x
  · exact hle
  have hxs : x < s := Nat.lt_of_not_ge hle
  rcases hs with ⟨hprev, _hupper⟩
  rcases hprev with hs0 | hprev
  · subst s
    omega
  · have hxprev : x <= s - 1 := by
      omega
    have hsq : x * x <= (s - 1) * (s - 1) :=
      Nat.mul_le_mul hxprev hxprev
    omega

theorem supplied_pair_midpoint_after_ceil_sqrt
    {T u v A B s : Nat}
    (hpair : SameParityFactorPairWithMidpoint T u v A B)
    (hs : IsCeilSqrtWitness s T) :
    s <= A := by
  have hgap : A * A = T + B * B :=
    factor_pair_midpoint_square_gap hpair
  have hsq : T <= A * A := by
    omega
  exact ceil_sqrt_le_of_sq_ge hs hsq

theorem supplied_pair_offset_square_gap
    {T u v A B s : Nat}
    (hpair : SameParityFactorPairWithMidpoint T u v A B)
    (hsA : s <= A) :
    (s + (A - s)) * (s + (A - s)) = T + B * B := by
  have hgap : A * A = T + B * B :=
    factor_pair_midpoint_square_gap hpair
  have hoff : s + (A - s) = A := by
    omega
  rw [hoff]
  exact hgap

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

theorem square_gap_row_same_parity_factor_pair
    {T a b : Nat}
    (hTpos : 0 < T)
    (hgap : a * a = T + b * b) :
    SameParityFactorPairWithMidpoint T (a - b) (a + b) a b := by
  have hb : b <= a := square_row_half_gap_le_midpoint hTpos hgap
  constructor
  · exact (square_gap_induces_factor_pair_product hb hgap).symm
  constructor
  · omega
  constructor
  · omega
  · omega

theorem no_earlier_square_from_minimum_same_parity_midpoint
    {T u0 v0 A0 B0 s : Nat}
    (hTpos : 0 < T)
    (_hpair0 : SameParityFactorPairWithMidpoint T u0 v0 A0 B0)
    (hmin : MinimumSameParityMidpoint T A0) :
    NoEarlierFermatSquare T s A0 := by
  intro a _hsa haA hsq
  rcases hsq with ⟨b, hgap⟩
  have hpair :
      SameParityFactorPairWithMidpoint T (a - b) (a + b) a b :=
    square_gap_row_same_parity_factor_pair hTpos hgap
  have hAle : A0 <= a := hmin (a - b) (a + b) a b hpair
  omega

theorem first_success_from_minimum_same_parity_midpoint
    {T u0 v0 A0 B0 s : Nat}
    (hTpos : 0 < T)
    (hpair0 : SameParityFactorPairWithMidpoint T u0 v0 A0 B0)
    (hs : IsCeilSqrtWitness s T)
    (hmin : MinimumSameParityMidpoint T A0) :
    FirstFermatSuccessAtOffset T s (A0 - s) B0 := by
  have hsA : s <= A0 :=
    supplied_pair_midpoint_after_ceil_sqrt hpair0 hs
  constructor
  · exact supplied_pair_offset_square_gap hpair0 hsA
  · intro offset' hoffset hsq
    have hno : NoEarlierFermatSquare T s A0 :=
      no_earlier_square_from_minimum_same_parity_midpoint hTpos hpair0 hmin
    have hrow_ge : s <= s + offset' := by
      omega
    have hrow_lt : s + offset' < A0 := by
      omega
    exact hno (s + offset') hrow_ge hrow_lt hsq
