import Std

/-!
P092-W01 endpoint-policy normal-form lemma.

The lemma is intentionally local: an interval that is exactly the inclusive
Fermat prefix from candidate 0 through the first square has the same candidate
count as inclusive Fermat accounting, so it is not a strict reduction.
-/

def WindowCount (start stop : Nat) : Nat :=
  if start <= stop then stop + 1 - start else 0

def InclusiveFermatCount (firstSquareOffset : Nat) : Nat :=
  firstSquareOffset + 1

def IsInclusiveFermatPrefix (start stop firstSquareOffset : Nat) : Prop :=
  start = 0 ∧ stop = firstSquareOffset

def IsStrictReduction (start stop firstSquareOffset : Nat) : Prop :=
  WindowCount start stop < InclusiveFermatCount firstSquareOffset

theorem inclusive_fermat_prefix_not_strict_reduction
    {start stop firstSquareOffset : Nat}
    (h : IsInclusiveFermatPrefix start stop firstSquareOffset) :
    ¬ IsStrictReduction start stop firstSquareOffset := by
  rcases h with ⟨rfl, rfl⟩
  unfold IsStrictReduction WindowCount InclusiveFermatCount
  simp

