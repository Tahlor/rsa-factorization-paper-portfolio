/-!
Standalone kN-to-N square-congruence transfer certificate for P028-W01.

This file copies the small P011 certificate kernel instead of importing it:
the surrounding repository has no Lake package or stable Lean module path for
P011, and the work order requires direct replay with `lean <file>`.
-/

structure NontrivialFactor (N d : Nat) : Prop where
  dvd_N : d ∣ N
  one_lt : 1 < d
  lt_N : d < N

def squareCongruence (N x y : Nat) : Prop :=
  (x * x) % N = (y * y) % N

theorem squareCongruenceGcdMinusFactor
    {N x y : Nat}
    (_hcong : squareCongruence N x y)
    (hlo : 1 < Nat.gcd (x - y) N)
    (hhi : Nat.gcd (x - y) N < N) :
    NontrivialFactor N (Nat.gcd (x - y) N) := by
  exact ⟨Nat.gcd_dvd_right (x - y) N, hlo, hhi⟩

theorem squareCongruenceGcdPlusFactor
    {N x y : Nat}
    (_hcong : squareCongruence N x y)
    (hlo : 1 < Nat.gcd (x + y) N)
    (hhi : Nat.gcd (x + y) N < N) :
    NontrivialFactor N (Nat.gcd (x + y) N) := by
  exact ⟨Nat.gcd_dvd_right (x + y) N, hlo, hhi⟩

theorem squareCongruenceGcdMinusExists
    {N x y : Nat}
    (hcong : squareCongruence N x y)
    (hlo : 1 < Nat.gcd (x - y) N)
    (hhi : Nat.gcd (x - y) N < N) :
    ∃ d : Nat, NontrivialFactor N d := by
  exact ⟨Nat.gcd (x - y) N, squareCongruenceGcdMinusFactor hcong hlo hhi⟩

theorem squareCongruenceGcdPlusExists
    {N x y : Nat}
    (hcong : squareCongruence N x y)
    (hlo : 1 < Nat.gcd (x + y) N)
    (hhi : Nat.gcd (x + y) N < N) :
    ∃ d : Nat, NontrivialFactor N d := by
  exact ⟨Nat.gcd (x + y) N, squareCongruenceGcdPlusFactor hcong hlo hhi⟩

theorem squareCongruenceMulLeftTransfer
    {k N x y : Nat}
    (hcong : squareCongruence (k * N) x y) :
    squareCongruence N x y := by
  unfold squareCongruence at hcong ⊢
  rw [← Nat.mod_mul_left_mod (x * x) k N, hcong, Nat.mod_mul_left_mod]

theorem kNTransferGcdMinusFactor
    {k N x y : Nat}
    (hcong : squareCongruence (k * N) x y)
    (hlo : 1 < Nat.gcd (x - y) N)
    (hhi : Nat.gcd (x - y) N < N) :
    NontrivialFactor N (Nat.gcd (x - y) N) := by
  exact squareCongruenceGcdMinusFactor (squareCongruenceMulLeftTransfer hcong) hlo hhi

theorem kNTransferGcdPlusFactor
    {k N x y : Nat}
    (hcong : squareCongruence (k * N) x y)
    (hlo : 1 < Nat.gcd (x + y) N)
    (hhi : Nat.gcd (x + y) N < N) :
    NontrivialFactor N (Nat.gcd (x + y) N) := by
  exact squareCongruenceGcdPlusFactor (squareCongruenceMulLeftTransfer hcong) hlo hhi

theorem kNTransferGcdMinusExists
    {k N x y : Nat}
    (hcong : squareCongruence (k * N) x y)
    (hlo : 1 < Nat.gcd (x - y) N)
    (hhi : Nat.gcd (x - y) N < N) :
    ∃ d : Nat, NontrivialFactor N d := by
  exact squareCongruenceGcdMinusExists (squareCongruenceMulLeftTransfer hcong) hlo hhi

theorem kNTransferGcdPlusExists
    {k N x y : Nat}
    (hcong : squareCongruence (k * N) x y)
    (hlo : 1 < Nat.gcd (x + y) N)
    (hhi : Nat.gcd (x + y) N < N) :
    ∃ d : Nat, NontrivialFactor N d := by
  exact squareCongruenceGcdPlusExists (squareCongruenceMulLeftTransfer hcong) hlo hhi

example : squareCongruence (2 * 15) 11 1 := by
  rfl

example : squareCongruence 15 11 1 := by
  exact squareCongruenceMulLeftTransfer (k := 2) (N := 15) (x := 11) (y := 1)
    (by rfl)

example : NontrivialFactor 15 (Nat.gcd (11 - 1) 15) := by
  exact kNTransferGcdMinusFactor (k := 2) (N := 15) (x := 11) (y := 1)
    (by rfl) (by decide) (by decide)

example : ∃ d : Nat, NontrivialFactor 15 d := by
  exact kNTransferGcdMinusExists (k := 2) (N := 15) (x := 11) (y := 1)
    (by rfl) (by decide) (by decide)
