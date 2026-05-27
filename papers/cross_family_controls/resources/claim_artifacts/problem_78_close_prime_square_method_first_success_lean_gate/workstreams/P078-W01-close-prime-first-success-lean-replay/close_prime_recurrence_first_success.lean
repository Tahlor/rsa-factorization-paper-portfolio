import Std

/-!
P078-W01 close-prime recurrence first-success bridge.

This standalone file states the square-method recurrence used by P055,
`D_k = (s + k)^2 - N`, and proves that under explicit Fermat square-gap
minimality hypotheses it first succeeds at the Fermat offset `A - s`.
-/

def IsCeilSqrtWitness (s N : Nat) : Prop :=
  (s = 0 ∨ (s - 1) * (s - 1) < N) ∧ N <= s * s

def recurrenceD (N s k : Nat) : Nat :=
  (s + k) * (s + k) - N

def IsSquare (n : Nat) : Prop :=
  ∃ b, n = b * b

theorem square_mono_of_le {a b : Nat} (hab : a <= b) :
    a * a <= b * b :=
  Nat.mul_le_mul hab hab

theorem recurrenceD_eq_square_gap
    {N s k b : Nat}
    (hs : IsCeilSqrtWitness s N)
    (hD : recurrenceD N s k = b * b) :
    (s + k) * (s + k) = N + b * b := by
  unfold recurrenceD at hD
  have hsk : s <= s + k := Nat.le_add_right s k
  have hNsk : N <= (s + k) * (s + k) :=
    Nat.le_trans hs.2 (square_mono_of_le hsk)
  omega

theorem p078_recurrence_first_success_from_fermat_first_success
    {N s A B : Nat}
    (hs : IsCeilSqrtWitness s N)
    (hA : A * A = N + B * B)
    (hsA : s <= A)
    (hminimal :
      ∀ a, s <= a -> a < A -> ¬ ∃ b, a * a = N + b * b) :
    recurrenceD N s (A - s) = B * B ∧
      ∀ k, k < A - s -> ¬ IsSquare (recurrenceD N s k) := by
  constructor
  · unfold recurrenceD
    have hsum : s + (A - s) = A := by omega
    rw [hsum]
    omega
  · intro k hk hsq
    rcases hsq with ⟨b, hb⟩
    have hgap : (s + k) * (s + k) = N + b * b :=
      recurrenceD_eq_square_gap hs hb
    have hle : s <= s + k := Nat.le_add_right s k
    have hlt : s + k < A := by omega
    exact hminimal (s + k) hle hlt ⟨b, hgap⟩

def FermatFirstSuccessHypotheses (N s A : Nat) : Prop :=
  IsCeilSqrtWitness s N ∧
    s <= A ∧
    (∃ B, A * A = N + B * B) ∧
    (∀ a, s <= a -> a < A -> ¬ ∃ b, a * a = N + b * b)

theorem p078_recurrence_first_success_from_p013_shape
    {N s A : Nat}
    (h : FermatFirstSuccessHypotheses N s A) :
    ∃ B,
      recurrenceD N s (A - s) = B * B ∧
        ∀ k, k < A - s -> ¬ IsSquare (recurrenceD N s k) := by
  rcases h with ⟨hs, hsA, ⟨B, hA⟩, hminimal⟩
  exact ⟨B,
    p078_recurrence_first_success_from_fermat_first_success
      hs hA hsA hminimal⟩
