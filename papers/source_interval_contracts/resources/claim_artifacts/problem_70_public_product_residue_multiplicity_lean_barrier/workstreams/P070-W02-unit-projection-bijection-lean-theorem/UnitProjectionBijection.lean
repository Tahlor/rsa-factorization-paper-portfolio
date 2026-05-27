import Std

/-!
Reusable source-gate layer for public product-residue compatibility.

Residues are natural representatives below the modulus.  A unit residue is a
representative whose gcd with the modulus is one.  A compatible ordered pair is
a pair of unit residues whose product matches the public product residue.

The checked theorem below does not construct modular inverses from the gcd
condition alone.  Instead, it proves the projection-bijection layer from an
explicit unique compatible second-coordinate hypothesis, which is the local
unit-inverse fact needed to turn public product compatibility into an inverse
graph over the unit residue domain.
-/

def UnitResidue (M : Nat) : Type :=
  {a : Nat // a < M ∧ Nat.gcd a M = 1}

def compatibleSecond (M n : Nat) (a b : UnitResidue M) : Prop :=
  (a.1 * b.1) % M = n % M

def CompatibleUnitPairs (M n : Nat) : Type :=
  {p : UnitResidue M × UnitResidue M // compatibleSecond M n p.1 p.2}

def firstProjection {M n : Nat} (p : CompatibleUnitPairs M n) :
    UnitResidue M :=
  p.1.1

def Injective {α β : Type} (f : α -> β) : Prop :=
  ∀ x y, f x = f y -> x = y

def Surjective {α β : Type} (f : α -> β) : Prop :=
  ∀ y, ∃ x, f x = y

def Bijective {α β : Type} (f : α -> β) : Prop :=
  Injective f ∧ Surjective f

def HasUniqueCompatibleSecond (M n : Nat) : Prop :=
  ∀ a : UnitResidue M, ∃ b : UnitResidue M,
    compatibleSecond M n a b ∧
    ∀ c : UnitResidue M, compatibleSecond M n a c -> c = b

noncomputable def uniquePartner {M n : Nat}
    (hExistsUnique : HasUniqueCompatibleSecond M n)
    (a : UnitResidue M) : UnitResidue M :=
  Classical.choose (hExistsUnique a)

theorem uniquePartner_compatible {M n : Nat}
    (hExistsUnique : HasUniqueCompatibleSecond M n)
    (a : UnitResidue M) :
    compatibleSecond M n a (uniquePartner hExistsUnique a) := by
  exact (Classical.choose_spec (hExistsUnique a)).1

theorem uniquePartner_unique {M n : Nat}
    (hExistsUnique : HasUniqueCompatibleSecond M n)
    (a b : UnitResidue M)
    (hb : compatibleSecond M n a b) :
    b = uniquePartner hExistsUnique a := by
  exact (Classical.choose_spec (hExistsUnique a)).2 b hb

theorem publicProductUnit_firstProjection_bijective_of_unique_second
    (M n : Nat)
    (hPublicUnit : Nat.gcd n M = 1)
    (hExistsUnique : HasUniqueCompatibleSecond M n) :
    Nat.gcd n M = 1 ∧ Bijective (firstProjection (M := M) (n := n)) := by
  constructor
  · exact hPublicUnit
  · constructor
    · intro x y h
      cases x with
      | mk xp hxcompat =>
        cases y with
        | mk yp hycompat =>
          cases xp with
          | mk xa xb =>
            cases yp with
            | mk ya yb =>
              simp [firstProjection] at h
              cases h
              have hxb : xb = uniquePartner hExistsUnique xa :=
                uniquePartner_unique hExistsUnique xa xb hxcompat
              have hyb : yb = uniquePartner hExistsUnique xa :=
                uniquePartner_unique hExistsUnique xa yb hycompat
              cases hxb
              cases hyb
              rfl
    · intro a
      exact ⟨⟨(a, uniquePartner hExistsUnique a),
        uniquePartner_compatible hExistsUnique a⟩, rfl⟩
