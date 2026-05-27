import Std

/-!
P013-W01 minimal-pair Fermat certificate.

This standalone file keeps the theorem finite and local.  It reuses the P009
Fermat scan target shape and adds a factor-pair layer: eligible odd factor
pairs carry an explicit midpoint/gap decomposition, each such pair gives a
Fermat square-gap witness, and a minimal eligible midpoint implies the P009
`AllFermatSquareGapsAtOrAfter` assumption under explicit finite side
conditions for the induced pair `(a - b, a + b)`.

The side conditions are intentionally visible.  They are the remaining finite
obligations needed to turn an arbitrary square-gap witness into an eligible odd
factor pair in this Std-only certificate.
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
