import Std

namespace P071
namespace W02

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

theorem P038_supplied_p_high_256_bits_fixture
    (pTop256 suffix768 : Nat)
    (hsuffix : suffix768 < Pow2 768) :
    suffix768 < Pow2 768 ∧
      HasHighBits 1024 256 pTop256
        (HighCandidate 1024 256 pTop256 suffix768) := by
  constructor
  · exact hsuffix
  ·
    apply highBits_from_suffix
    simpa using hsuffix

theorem P043_supplied_low_bits_p_univariate_fixture
    (pLow16 quotient : Nat) :
    HasLowBits 16 pLow16 (LowCandidate 16 pLow16 quotient) := by
  exact lowBits_from_quotient 16 pLow16 quotient

theorem P043_supplied_low_bits_p_univariate_direct_count :
    Pow2 16 = 65536 := by
  native_decide

theorem P038_supplied_p_high_256_low_256_mixed_bits_fixture
    (pTop256 pLow256 middle512 : Nat)
    (hmiddle : middle512 < Pow2 512)
    (hHigh :
      HasHighBits 1024 256 pTop256
        (MixedCandidate 1024 256 256 pTop256 middle512 pLow256))
    (hLow :
      HasLowBits 256 pLow256
        (MixedCandidate 1024 256 256 pTop256 middle512 pLow256)) :
    middle512 < Pow2 512 ∧
      HasMixedHighLowBits 1024 256 256 pTop256 pLow256
        (MixedCandidate 1024 256 256 pTop256 middle512 pLow256) := by
  exact And.intro hmiddle
    (mixedBits_intro 1024 256 256 pTop256 pLow256
      (MixedCandidate 1024 256 256 pTop256 middle512 pLow256)
      hHigh hLow)

end W02
end P071
