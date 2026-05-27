import Std

/-!
P013-W02 positive-odd closure for Fermat square-gap side conditions.

This standalone file copies the P013-W01 finite definitions and lemmas needed
to close the visible side-condition hypothesis.  It proves that `0 < N` and
`N % 2 = 1` force every Fermat square-gap witness `a * a = N + b * b` to induce
the odd factor pair `(a - b, a + b)`, then uses that closure to derive the
P013-W01 first-success theorem without an explicit `hside` parameter.
-/

def fermatA (p q : Nat) : Nat :=
  (p + q) / 2

def IsCeilSqrtWitness (s N : Nat) : Prop :=
  (s = 0 ∨ (s - 1) * (s - 1) < N) ∧ N <= s * s

def AllFermatSquareGapsAtOrAfter (N A : Nat) : Prop :=
  ∀ a b, a * a = N + b * b -> A <= a

def FermatFirstSuccessTarget (p q N A s : Nat) : Prop :=
  p <= q ∧
  N = p * q ∧
  A = fermatA p q ∧
  IsCeilSqrtWitness s N ∧
  (∃ B, A * A = N + B * B) ∧
  (∀ a, s <= a -> a < A -> ¬ ∃ b, a * a = N + b * b)

def OddFactorPair (N x y : Nat) : Prop :=
  x * y = N ∧ x <= y ∧ 0 < x ∧ x % 2 = 1 ∧ y % 2 = 1

def OddFactorPairWithMidpoint (N x y A B : Nat) : Prop :=
  OddFactorPair N x y ∧ y = x + 2 * B ∧ A = x + B

def MinimalMidpointOddFactorPair (N A : Nat) : Prop :=
  ∃ x y B,
    OddFactorPairWithMidpoint N x y A B ∧
    ∀ x' y' A' B',
      OddFactorPairWithMidpoint N x' y' A' B' -> A <= A'

def SquareGapInducedOddPairSideConditions (a b : Nat) : Prop :=
  b <= a ∧ 0 < a - b ∧ (a - b) % 2 = 1 ∧ (a + b) % 2 = 1

theorem square_gap_identity (x B : Nat) :
    (x + B) * (x + B) = x * (x + 2 * B) + B * B := by
  grind

theorem factor_pair_gives_fermat_square_gap
    {N x y A B : Nat}
    (hpair : OddFactorPairWithMidpoint N x y A B) :
    A * A = N + B * B := by
  rcases hpair with ⟨hodd, hy, hA⟩
  rcases hodd with ⟨hN, _hxy, _hxpos, _hxodd, _hyodd⟩
  subst A
  subst y
  rw [← hN]
  exact square_gap_identity x B

theorem square_gap_witness_factorization
    {N a b : Nat}
    (hb : b <= a)
    (hgap : a * a = N + b * b) :
    (a - b) * (a + b) = N := by
  apply Int.ofNat.inj
  have hsub : ((a - b : Nat) : Int) = (a : Int) - (b : Int) := by
    omega
  have hcast : ((a : Int) * (a : Int)) = (N : Int) + (b : Int) * (b : Int) := by
    omega
  have hint : ((a : Int) - (b : Int)) * ((a : Int) + (b : Int)) = (N : Int) := by
    grind
  simpa [hsub] using hint

theorem square_gap_witness_gives_odd_factor_pair
    {N a b : Nat}
    (hgap : a * a = N + b * b)
    (hside : SquareGapInducedOddPairSideConditions a b) :
    OddFactorPairWithMidpoint N (a - b) (a + b) a b := by
  rcases hside with ⟨hb, hpos, hodd_left, hodd_right⟩
  constructor
  · constructor
    · exact square_gap_witness_factorization hb hgap
    constructor
    · omega
    constructor
    · exact hpos
    constructor
    · exact hodd_left
    · exact hodd_right
  constructor
  · omega
  · omega

theorem minimal_midpoint_implies_all_gaps
    {N A : Nat}
    (hmin : MinimalMidpointOddFactorPair N A)
    (hside :
      ∀ a b,
        a * a = N + b * b ->
        SquareGapInducedOddPairSideConditions a b) :
    AllFermatSquareGapsAtOrAfter N A := by
  rcases hmin with ⟨_x, _y, _B, _hpair, hminimal⟩
  intro a b hgap
  have hinduced :
      OddFactorPairWithMidpoint N (a - b) (a + b) a b :=
    square_gap_witness_gives_odd_factor_pair hgap (hside a b hgap)
  exact hminimal (a - b) (a + b) a b hinduced

theorem no_earlier_square_from_gap_minimality
    {N A s : Nat}
    (hmin : AllFermatSquareGapsAtOrAfter N A) :
    ∀ a, s <= a -> a < A -> ¬ ∃ b, a * a = N + b * b := by
  intro a _hsa ha hgap
  rcases hgap with ⟨b, hb⟩
  have hAa : A <= a := hmin a b hb
  omega

theorem first_success_from_minimal_odd_factor_pair
    {p q N A s : Nat}
    (hpq : p <= q)
    (hN : N = p * q)
    (hA : A = fermatA p q)
    (hs : IsCeilSqrtWitness s N)
    (hmin : MinimalMidpointOddFactorPair N A)
    (hside :
      ∀ a b,
        a * a = N + b * b ->
        SquareGapInducedOddPairSideConditions a b) :
    FermatFirstSuccessTarget p q N A s := by
  constructor
  · exact hpq
  constructor
  · exact hN
  constructor
  · exact hA
  constructor
  · exact hs
  constructor
  · rcases hmin with ⟨_x, _y, B, hpair, _hminimal⟩
    exact ⟨B, factor_pair_gives_fermat_square_gap hpair⟩
  · exact no_earlier_square_from_gap_minimality
      (minimal_midpoint_implies_all_gaps hmin hside)

theorem positive_square_gap_forces_b_lt_a
    {N a b : Nat}
    (hNpos : 0 < N)
    (hgap : a * a = N + b * b) :
    b < a := by
  by_cases hlt : b < a
  · exact hlt
  · have hba : a <= b := Nat.le_of_not_gt hlt
    have hsq : a * a <= b * b := Nat.mul_le_mul hba hba
    have hgt : b * b < a * a := by
      rw [hgap]
      omega
    omega

theorem odd_product_factor_left
    {x y : Nat}
    (hodd : (x * y) % 2 = 1) :
    x % 2 = 1 := by
  have hx : x % 2 = 0 ∨ x % 2 = 1 := Nat.mod_two_eq_zero_or_one x
  rcases hx with hx | hx
  · have hprod : (x * y) % 2 = 0 := by
      rw [Nat.mul_mod, hx]
      simp
    omega
  · exact hx

theorem odd_product_factor_right
    {x y : Nat}
    (hodd : (x * y) % 2 = 1) :
    y % 2 = 1 := by
  rw [Nat.mul_comm] at hodd
  exact odd_product_factor_left hodd

theorem square_gap_side_conditions_of_odd_positive_N
    {N a b : Nat}
    (hNpos : 0 < N)
    (hNodd : N % 2 = 1)
    (hgap : a * a = N + b * b) :
    SquareGapInducedOddPairSideConditions a b := by
  have hlt : b < a := positive_square_gap_forces_b_lt_a hNpos hgap
  have hb : b <= a := Nat.le_of_lt hlt
  have hfac : (a - b) * (a + b) = N :=
    square_gap_witness_factorization hb hgap
  have hprododd : ((a - b) * (a + b)) % 2 = 1 := by
    rw [hfac]
    exact hNodd
  constructor
  · exact hb
  constructor
  · exact Nat.sub_pos_of_lt hlt
  constructor
  · exact odd_product_factor_left hprododd
  · exact odd_product_factor_right hprododd

theorem first_success_from_minimal_odd_factor_pair_of_odd_positive_N
    {p q N A s : Nat}
    (hpq : p <= q)
    (hN : N = p * q)
    (hNpos : 0 < N)
    (hNodd : N % 2 = 1)
    (hA : A = fermatA p q)
    (hs : IsCeilSqrtWitness s N)
    (hmin : MinimalMidpointOddFactorPair N A) :
    FermatFirstSuccessTarget p q N A s :=
  first_success_from_minimal_odd_factor_pair hpq hN hA hs hmin
    (fun _ _ hgap =>
      square_gap_side_conditions_of_odd_positive_N hNpos hNodd hgap)
