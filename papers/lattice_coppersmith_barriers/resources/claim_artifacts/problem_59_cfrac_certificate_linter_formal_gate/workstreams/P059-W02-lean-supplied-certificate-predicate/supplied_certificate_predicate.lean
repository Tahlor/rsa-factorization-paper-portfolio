/-!
Standalone Lean predicate skeleton for P059 supplied CFRAC square-congruence
certificates.

The endpoint definitions below are copied from the small P011 W01 kernel where
needed, with one local branch wrapper for the P059 fixture rows.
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

inductive Branch where
  | minus
  | plus
  deriving DecidableEq

def branchGcd (branch : Branch) (N x y : Nat) : Nat :=
  match branch with
  | Branch.minus => Nat.gcd (x - y) N
  | Branch.plus => Nat.gcd (x + y) N

def AcceptedSuppliedCertificate
    (N x y : Nat) (branch : Branch) (declaredD : Nat) : Prop :=
  squareCongruence N x y ∧
  branchGcd branch N x y = declaredD ∧
  1 < declaredD ∧
  declaredD < N

def SquareCongruenceMismatch (N x y : Nat) : Prop :=
  ¬ squareCongruence N x y

def DeclaredGcdMismatch
    (N x y : Nat) (branch : Branch) (declaredD : Nat) : Prop :=
  branchGcd branch N x y ≠ declaredD

def StrictBoundsReject (N declaredD : Nat) : Prop :=
  ¬ (1 < declaredD ∧ declaredD < N)

theorem acceptedMinusFactor
    {N x y d : Nat}
    (h : AcceptedSuppliedCertificate N x y Branch.minus d) :
    NontrivialFactor N d := by
  rw [← h.2.1]
  exact squareCongruenceGcdMinusFactor (N := N) (x := x) (y := y)
    h.1
    (by simpa [branchGcd, h.2.1.symm] using h.2.2.1)
    (by simpa [branchGcd, h.2.1.symm] using h.2.2.2)

theorem acceptedPlusFactor
    {N x y d : Nat}
    (h : AcceptedSuppliedCertificate N x y Branch.plus d) :
    NontrivialFactor N d := by
  rw [← h.2.1]
  exact squareCongruenceGcdPlusFactor (N := N) (x := x) (y := y)
    h.1
    (by simpa [branchGcd, h.2.1.symm] using h.2.2.1)
    (by simpa [branchGcd, h.2.1.symm] using h.2.2.2)

theorem w04_compact_repair_32_0_sample_0_accepts :
    AcceptedSuppliedCertificate
      2386591561 2162071595 1811955009 Branch.minus 47609 := by
  unfold AcceptedSuppliedCertificate squareCongruence branchGcd
  native_decide

theorem w04_compact_repair_32_0_sample_2_accepts :
    AcceptedSuppliedCertificate
      2386591561 384597134 1535759490 Branch.plus 47609 := by
  unfold AcceptedSuppliedCertificate squareCongruence branchGcd
  native_decide

theorem w04_corrected_certificate_0_32_0_accepts :
    AcceptedSuppliedCertificate 2386591561 781904 20160 Branch.minus 47609 := by
  unfold AcceptedSuppliedCertificate squareCongruence branchGcd
  native_decide

theorem w04_corrected_certificate_16334_40_0_accepts :
    AcceptedSuppliedCertificate
      777661721203 715440006574 837 Branch.minus 772691 := by
  unfold AcceptedSuppliedCertificate squareCongruence branchGcd
  native_decide

theorem w04_corrected_certificate_19051_48_0_accepts :
    AcceptedSuppliedCertificate
      201823560963383 181788444309751 4067 Branch.minus 15955553 := by
  unfold AcceptedSuppliedCertificate squareCongruence branchGcd
  native_decide

theorem w04_corrected_certificate_19570_56_0_accepts :
    AcceptedSuppliedCertificate
      36969417508919171 26597978856362228 59769173750 Branch.minus
      259598453 := by
  unfold AcceptedSuppliedCertificate squareCongruence branchGcd
  native_decide

theorem w03_original_malformed_32_0_sample_0_square_mismatch :
    SquareCongruenceMismatch 2386591561 2162071595 2097791289 := by
  unfold SquareCongruenceMismatch squareCongruence
  native_decide

theorem w03_original_malformed_32_0_sample_0_not_accepted :
    ¬ AcceptedSuppliedCertificate
      2386591561 2162071595 2097791289 Branch.plus 47609 := by
  unfold AcceptedSuppliedCertificate squareCongruence branchGcd
  native_decide

theorem w03_original_malformed_32_1_sample_0_square_mismatch :
    SquareCongruenceMismatch 2954349899 753930672 1263258949 := by
  unfold SquareCongruenceMismatch squareCongruence
  native_decide

theorem w03_original_malformed_32_1_sample_0_not_accepted :
    ¬ AcceptedSuppliedCertificate
      2954349899 753930672 1263258949 Branch.minus 47287 := by
  unfold AcceptedSuppliedCertificate squareCongruence branchGcd
  native_decide

theorem w04_compact_trivial_32_0_sample_1_strict_bounds_reject :
    StrictBoundsReject 2386591561 2386591561 := by
  unfold StrictBoundsReject
  native_decide

theorem w04_compact_trivial_32_0_sample_1_not_accepted :
    ¬ AcceptedSuppliedCertificate
      2386591561 1864461850 1864461850 Branch.minus 2386591561 := by
  unfold AcceptedSuppliedCertificate squareCongruence branchGcd
  native_decide

theorem deliberate_declared_gcd_mismatch_reject :
    DeclaredGcdMismatch 2386591561 781904 20160 Branch.minus 47610 := by
  unfold DeclaredGcdMismatch branchGcd
  native_decide

theorem deliberate_declared_gcd_mismatch_not_accepted :
    ¬ AcceptedSuppliedCertificate 2386591561 781904 20160 Branch.minus 47610 := by
  unfold AcceptedSuppliedCertificate squareCongruence branchGcd
  native_decide

theorem deliberate_failed_strict_bounds_reject :
    StrictBoundsReject 2386591561 2386591561 := by
  unfold StrictBoundsReject
  native_decide

theorem deliberate_failed_strict_bounds_not_accepted :
    ¬ AcceptedSuppliedCertificate 2386591561 20160 20160 Branch.minus
      2386591561 := by
  unfold AcceptedSuppliedCertificate squareCongruence branchGcd
  native_decide
