import Std

/-!
P034-W01 factor-pair Fermat offset transfer certificate.

This standalone Std-only file isolates the multiplier-specific statement used
by the CPU replay: Fermat on a supplied target `T = k*N` succeeds only at rows
whose square gap induces a same-parity factor pair of `T`.  For an explicit
same-parity factor pair encoded as `v = u + 2*B` and `A = u + B`, the Fermat
square row is exactly the midpoint row `A`, so the scan offset from a supplied
ceil-square-root start `s` is `A - s` when `s <= A`.

The "first success" theorem is stated with an explicit no-earlier-square
premise rather than a quantified minimum over all same-parity factor pairs.
-/

def IsCeilSqrtWitness (s T : Nat) : Prop :=
  (s = 0 ∨ (s - 1) * (s - 1) < T) ∧ T <= s * s

def SameParityFactorPairWithMidpoint
    (T u v A B : Nat) : Prop :=
  T = u * v ∧ u <= v ∧ v = u + 2 * B ∧ A = u + B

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

theorem first_success_from_no_earlier_square
    {T u v A B s : Nat}
    (hpair : SameParityFactorPairWithMidpoint T u v A B)
    (hsA : s <= A)
    (hno : NoEarlierFermatSquare T s A) :
    FirstFermatSuccessAtOffset T s (A - s) B := by
  constructor
  · exact supplied_pair_offset_square_gap hpair hsA
  · intro offset' hoffset hsq
    have hrow_ge : s <= s + offset' := by
      omega
    have hrow_lt : s + offset' < A := by
      omega
    exact hno (s + offset') hrow_ge hrow_lt hsq

theorem square_gap_induces_factor_pair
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

