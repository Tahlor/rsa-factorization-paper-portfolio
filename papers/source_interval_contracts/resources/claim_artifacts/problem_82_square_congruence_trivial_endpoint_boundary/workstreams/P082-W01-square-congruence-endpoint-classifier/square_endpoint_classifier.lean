/-!
Standalone endpoint classifier for P082-W01.

The kernel verifies supplied square-congruence endpoints only.  It separates
gcd endpoints equal to `1`, endpoints equal to `N`, and endpoints strictly
between `1` and `N`.  The nontrivial branch constructors reuse the small
P011-shaped `NontrivialFactor` endpoint theorem shape locally.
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
  deriving DecidableEq, Repr

def branchGcd (branch : Branch) (N x y : Nat) : Nat :=
  match branch with
  | Branch.minus => Nat.gcd (x - y) N
  | Branch.plus => Nat.gcd (x + y) N

inductive EndpointClass where
  | trivialOne
  | trivialN
  | nontrivial
  deriving DecidableEq, Repr

inductive SquareEndpointClass
    (N x y : Nat) (branch : Branch) : EndpointClass → Prop where
  | trivialOne :
      squareCongruence N x y →
      branchGcd branch N x y = 1 →
      SquareEndpointClass N x y branch EndpointClass.trivialOne
  | trivialN :
      squareCongruence N x y →
      branchGcd branch N x y = N →
      SquareEndpointClass N x y branch EndpointClass.trivialN
  | nontrivial :
      squareCongruence N x y →
      1 < branchGcd branch N x y →
      branchGcd branch N x y < N →
      SquareEndpointClass N x y branch EndpointClass.nontrivial

theorem squareEndpointMinusNontrivialFactor
    {N x y : Nat}
    (h :
      SquareEndpointClass N x y Branch.minus EndpointClass.nontrivial) :
    NontrivialFactor N (Nat.gcd (x - y) N) := by
  cases h with
  | nontrivial hcong hlo hhi =>
      exact squareCongruenceGcdMinusFactor hcong hlo hhi

theorem squareEndpointPlusNontrivialFactor
    {N x y : Nat}
    (h :
      SquareEndpointClass N x y Branch.plus EndpointClass.nontrivial) :
    NontrivialFactor N (Nat.gcd (x + y) N) := by
  cases h with
  | nontrivial hcong hlo hhi =>
      exact squareCongruenceGcdPlusFactor hcong hlo hhi

theorem toy_minus_nontrivial_endpoint :
    SquareEndpointClass 15 4 1 Branch.minus EndpointClass.nontrivial := by
  apply SquareEndpointClass.nontrivial
  · unfold squareCongruence
    decide
  · unfold branchGcd
    decide
  · unfold branchGcd
    decide

theorem toy_plus_nontrivial_endpoint :
    SquareEndpointClass 15 4 1 Branch.plus EndpointClass.nontrivial := by
  apply SquareEndpointClass.nontrivial
  · unfold squareCongruence
    decide
  · unfold branchGcd
    decide
  · unfold branchGcd
    decide

theorem toy_minus_trivial_N_endpoint :
    SquareEndpointClass 15 1 1 Branch.minus EndpointClass.trivialN := by
  apply SquareEndpointClass.trivialN
  · unfold squareCongruence
    decide
  · unfold branchGcd
    decide

theorem toy_plus_trivial_one_endpoint :
    SquareEndpointClass 15 1 1 Branch.plus EndpointClass.trivialOne := by
  apply SquareEndpointClass.trivialOne
  · unfold squareCongruence
    decide
  · unfold branchGcd
    decide

theorem toy_minus_nontrivial_factor :
    NontrivialFactor 15 (Nat.gcd (4 - 1) 15) := by
  exact squareEndpointMinusNontrivialFactor toy_minus_nontrivial_endpoint

theorem p073_p014_32_0_minus_nontrivial_endpoint :
    SquareEndpointClass 2386591561 781904 20160
      Branch.minus EndpointClass.nontrivial := by
  apply SquareEndpointClass.nontrivial
  · unfold squareCongruence
    native_decide
  · unfold branchGcd
    native_decide
  · unfold branchGcd
    native_decide

theorem p073_p014_32_0_plus_nontrivial_endpoint :
    SquareEndpointClass 2386591561 781904 20160
      Branch.plus EndpointClass.nontrivial := by
  apply SquareEndpointClass.nontrivial
  · unfold squareCongruence
    native_decide
  · unfold branchGcd
    native_decide
  · unfold branchGcd
    native_decide

theorem p073_p014_32_0_minus_nontrivial_factor :
    NontrivialFactor 2386591561 (Nat.gcd (781904 - 20160) 2386591561) := by
  exact squareEndpointMinusNontrivialFactor
    p073_p014_32_0_minus_nontrivial_endpoint

theorem p073_p018_32_0_uniform_minus_trivial_N_endpoint :
    SquareEndpointClass 3297186733 238837180 238837180
      Branch.minus EndpointClass.trivialN := by
  apply SquareEndpointClass.trivialN
  · unfold squareCongruence
    native_decide
  · unfold branchGcd
    native_decide

theorem p073_p018_32_0_uniform_plus_trivial_one_endpoint :
    SquareEndpointClass 3297186733 238837180 238837180
      Branch.plus EndpointClass.trivialOne := by
  apply SquareEndpointClass.trivialOne
  · unfold squareCongruence
    native_decide
  · unfold branchGcd
    native_decide
