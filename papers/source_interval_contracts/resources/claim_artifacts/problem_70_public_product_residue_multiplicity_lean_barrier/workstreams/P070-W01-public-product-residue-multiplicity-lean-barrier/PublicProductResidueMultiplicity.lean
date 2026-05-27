import Std

/-!
Finite source-gate fixture for public product-residue compatibility.

The residue-domain convention is explicit: a residue is represented by a
natural number strictly below the modulus.  A compatible ordered pair must have
both coordinates in that finite domain, both coordinates must be units modulo
the modulus, and their product must match the public product residue.
-/

def compatibleUnitPair (M n a b : Nat) : Prop :=
  a < M ∧
  b < M ∧
  Nat.gcd a M = 1 ∧
  Nat.gcd b M = 1 ∧
  (a * b) % M = n % M

def ProductCompatiblePairs (M n : Nat) : Type :=
  {p : Nat × Nat // compatibleUnitPair M n p.1 p.2}

theorem M15_residue4_pair_1_4 :
    compatibleUnitPair 15 4 1 4 := by
  unfold compatibleUnitPair
  native_decide

theorem M15_residue4_pair_2_2 :
    compatibleUnitPair 15 4 2 2 := by
  unfold compatibleUnitPair
  native_decide

theorem M15_residue4_public_product_non_singleton :
    ∃ p q : ProductCompatiblePairs 15 4, p ≠ q := by
  refine
    ⟨⟨(1, 4), M15_residue4_pair_1_4⟩,
     ⟨(2, 2), M15_residue4_pair_2_2⟩,
     ?_⟩
  intro h
  cases h

