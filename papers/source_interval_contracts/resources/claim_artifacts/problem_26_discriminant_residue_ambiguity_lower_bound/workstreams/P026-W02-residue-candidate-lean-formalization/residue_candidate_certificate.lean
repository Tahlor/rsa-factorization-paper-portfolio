import Std

/-!
P026-W02 residue-candidate non-singleton certificate.

This standalone certificate proves the reusable natural-number theorem shape
from W01: two distinct witnesses in the same closed interval with the same
explicit residue modulo `M` make the interval/residue candidate set
non-singleton.  The statement is only about candidate discriminants under
explicit residue side information.
-/

def residueCandidatePredicate (L H M r d : Nat) : Prop :=
  L <= d ∧ d <= H ∧ d % M = r

def residueCandidates (L H M r : Nat) : Nat -> Prop :=
  fun d => residueCandidatePredicate L H M r d

def residueCandidatesNonSingleton (L H M r : Nat) : Prop :=
  ∃ a b : Nat,
    residueCandidates L H M r a ∧
      residueCandidates L H M r b ∧
      a ≠ b

theorem residueCandidates_nonSingleton_of_two_witnesses
    {L H M r d1 d2 : Nat}
    (_hM : 0 < M)
    (_hr : r < M)
    (hd1L : L <= d1) (hd1H : d1 <= H) (hd1r : d1 % M = r)
    (hd2L : L <= d2) (hd2H : d2 <= H) (hd2r : d2 % M = r)
    (hne : d1 ≠ d2) :
    residueCandidatesNonSingleton L H M r := by
  exact ⟨d1, d2, ⟨hd1L, hd1H, hd1r⟩, ⟨hd2L, hd2H, hd2r⟩, hne⟩

theorem p026_w01_compact_row_nonSingleton :
    residueCandidatesNonSingleton 0 16 16 0 := by
  exact residueCandidates_nonSingleton_of_two_witnesses
    (L := 0) (H := 16) (M := 16) (r := 0) (d1 := 0) (d2 := 16)
    (by decide) (by decide)
    (by decide) (by decide) (by decide)
    (by decide) (by decide) (by decide)
    (by decide)
