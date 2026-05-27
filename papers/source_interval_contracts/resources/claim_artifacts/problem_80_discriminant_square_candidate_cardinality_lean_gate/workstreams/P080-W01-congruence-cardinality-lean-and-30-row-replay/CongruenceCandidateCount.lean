import Std

/-!
P080-W01 congruence-candidate count gate.

This standalone file checks the finite arithmetic-progression enumeration used
by the CPU replay when a first representative in the closed interval is supplied.
It deliberately does not claim that the P064 field is square-filtered.
-/

namespace P080

def countFromFirst (hi first M : Nat) : Nat :=
  ((hi - first) / M) + 1

def candidateAt (first M k : Nat) : Nat :=
  first + k * M

def candidatesFromFirst (hi first M : Nat) : List Nat :=
  (List.range (countFromFirst hi first M)).map (candidateAt first M)

theorem candidates_from_first_length (hi first M : Nat) :
    (candidatesFromFirst hi first M).length = countFromFirst hi first M := by
  simp [candidatesFromFirst]

theorem candidate_at_congruent (first M residue k : Nat)
    (hFirst : first % M = residue % M) :
    (candidateAt first M k) % M = residue % M := by
  rw [candidateAt, Nat.add_mul_mod_self_right, hFirst]

theorem candidate_at_in_closed_interval (lo hi first M k : Nat)
    (_hM : 0 < M)
    (hLo : lo <= first)
    (hFirstHi : first <= hi)
    (hk : k < countFromFirst hi first M) :
    lo <= candidateAt first M k ∧ candidateAt first M k <= hi := by
  have hkLe : k <= (hi - first) / M := Nat.le_of_lt_succ hk
  have hkMul : k * M <= ((hi - first) / M) * M :=
    Nat.mul_le_mul_right M hkLe
  have hDivMul : ((hi - first) / M) * M <= hi - first :=
    Nat.div_mul_le_self (hi - first) M
  have hStep : k * M <= hi - first := Nat.le_trans hkMul hDivMul
  have hUpper : first + k * M <= hi := by omega
  constructor
  · rw [candidateAt]
    exact Nat.le_trans hLo (Nat.le_add_right first (k * M))
  · rw [candidateAt]
    exact hUpper

theorem candidate_at_valid (lo hi first M residue k : Nat)
    (hM : 0 < M)
    (hLo : lo <= first)
    (hFirstHi : first <= hi)
    (hFirst : first % M = residue % M)
    (hk : k < countFromFirst hi first M) :
    lo <= candidateAt first M k ∧
      candidateAt first M k <= hi ∧
      (candidateAt first M k) % M = residue % M := by
  have hBounds := candidate_at_in_closed_interval lo hi first M k hM hLo hFirstHi hk
  exact ⟨hBounds.left, hBounds.right, candidate_at_congruent first M residue k hFirst⟩

theorem first_candidate_valid (lo hi first M residue : Nat)
    (hM : 0 < M)
    (hLo : lo <= first)
    (hFirstHi : first <= hi)
    (hFirst : first % M = residue % M) :
    lo <= candidateAt first M 0 ∧
      candidateAt first M 0 <= hi ∧
      (candidateAt first M 0) % M = residue % M := by
  have hCountPositive : 0 < countFromFirst hi first M := by
    simp [countFromFirst]
  exact candidate_at_valid lo hi first M residue 0 hM hLo hFirstHi hFirst hCountPositive

theorem no_candidate_count_when_first_past_hi (hi first M : Nat)
    (hPast : hi < first) :
    (if first <= hi then countFromFirst hi first M else 0) = 0 := by
  simp [Nat.not_le_of_gt hPast]

end P080
