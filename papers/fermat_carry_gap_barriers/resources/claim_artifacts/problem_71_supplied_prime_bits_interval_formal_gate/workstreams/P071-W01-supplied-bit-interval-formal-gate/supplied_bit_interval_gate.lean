import Std

namespace P071

def Pow2 (bits : Nat) : Nat := 2 ^ bits

def HasHighBits (totalBits knownHighBits highValue p : Nat) : Prop :=
  highValue * Pow2 (totalBits - knownHighBits) ≤ p ∧
    p < (highValue + 1) * Pow2 (totalBits - knownHighBits)

def HighCandidate (totalBits knownHighBits highValue suffix : Nat) : Nat :=
  highValue * Pow2 (totalBits - knownHighBits) + suffix

theorem highBits_from_suffix
    (totalBits knownHighBits highValue suffix : Nat)
    (hsuffix : suffix < Pow2 (totalBits - knownHighBits)) :
    HasHighBits totalBits knownHighBits highValue
      (HighCandidate totalBits knownHighBits highValue suffix) := by
  unfold HasHighBits HighCandidate Pow2
  constructor
  · exact Nat.le_add_right (highValue * 2 ^ (totalBits - knownHighBits)) suffix
  ·
    have hstep :=
      Nat.add_lt_add_left hsuffix
        (highValue * 2 ^ (totalBits - knownHighBits))
    have hrewrite :
        highValue * 2 ^ (totalBits - knownHighBits) +
            2 ^ (totalBits - knownHighBits) =
          (highValue + 1) * 2 ^ (totalBits - knownHighBits) := by
      rw [Nat.add_mul, Nat.one_mul]
    exact hrewrite ▸ hstep

def HasLowBits (knownLowBits lowValue p : Nat) : Prop :=
  p % Pow2 knownLowBits = lowValue % Pow2 knownLowBits

def LowCandidate (knownLowBits lowValue quotient : Nat) : Nat :=
  lowValue + Pow2 knownLowBits * quotient

theorem lowBits_from_quotient
    (knownLowBits lowValue quotient : Nat) :
    HasLowBits knownLowBits lowValue
      (LowCandidate knownLowBits lowValue quotient) := by
  unfold HasLowBits LowCandidate Pow2
  exact Nat.add_mul_mod_self_left lowValue (2 ^ knownLowBits) quotient

def HasMixedHighLowBits
    (totalBits knownHighBits knownLowBits highValue lowValue p : Nat) : Prop :=
  HasHighBits totalBits knownHighBits highValue p ∧
    HasLowBits knownLowBits lowValue p

def MixedCandidate
    (totalBits knownHighBits knownLowBits highValue middleValue lowValue : Nat) :
    Nat :=
  highValue * Pow2 (totalBits - knownHighBits) +
    middleValue * Pow2 knownLowBits + lowValue

theorem mixedBits_intro
    (totalBits knownHighBits knownLowBits highValue lowValue p : Nat)
    (hHigh : HasHighBits totalBits knownHighBits highValue p)
    (hLow : HasLowBits knownLowBits lowValue p) :
    HasMixedHighLowBits totalBits knownHighBits knownLowBits highValue lowValue p := by
  exact And.intro hHigh hLow

end P071
