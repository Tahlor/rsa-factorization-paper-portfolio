/-!
P002-W02 square-gap residue-filter soundness certificate.

The fixed filter keeps a Fermat-search candidate `a` when `a^2 - N` is a
quadratic residue modulo `M`. This file proves only the exact soundness
boundary: if `a` is a true Fermat candidate with `a^2 - N = b^2`, then the
filter keeps `a` for every positive natural modulus `M`.
-/

def quadraticResidueMod (M : Nat) (x : Int) : Prop :=
  ∃ y : Int, x % (M : Int) = (y * y) % (M : Int)

def squareGapFilterKeeps (M : Nat) (N a : Int) : Prop :=
  quadraticResidueMod M (a * a - N)

theorem trueFermatCandidatePasses
    {M : Nat}
    {N a b : Int}
    (_hM : 0 < M)
    (h : a * a - N = b * b) :
    squareGapFilterKeeps M N a := by
  unfold squareGapFilterKeeps quadraticResidueMod
  exact ⟨b, congrArg (fun z => z % (M : Int)) h⟩
