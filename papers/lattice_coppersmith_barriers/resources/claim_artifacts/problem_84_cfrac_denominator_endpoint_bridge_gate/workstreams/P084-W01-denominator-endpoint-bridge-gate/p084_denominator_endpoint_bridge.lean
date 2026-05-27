/-!
P084-W01 finite denominator-free endpoint bridge.

This standalone fixture connects the supplied P072 denominator-free square
congruence endpoint to the P082-style nontrivial endpoint class. It does not
formalize relation generation or continued-fraction row construction.
-/

structure NontrivialFactor (N d : Nat) : Prop where
  dvd_N : d ∣ N
  one_lt : 1 < d
  lt_N : d < N

def squareCongruence (N x y : Nat) : Prop :=
  (x * x) % N = (y * y) % N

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
    (N x y : Nat) (branch : Branch) : EndpointClass -> Prop where
  | trivialOne :
      squareCongruence N x y ->
      branchGcd branch N x y = 1 ->
      SquareEndpointClass N x y branch EndpointClass.trivialOne
  | trivialN :
      squareCongruence N x y ->
      branchGcd branch N x y = N ->
      SquareEndpointClass N x y branch EndpointClass.trivialN
  | nontrivial :
      squareCongruence N x y ->
      1 < branchGcd branch N x y ->
      branchGcd branch N x y < N ->
      SquareEndpointClass N x y branch EndpointClass.nontrivial

theorem squareEndpointMinusNontrivialFactor
    {N x y : Nat}
    (h :
      SquareEndpointClass N x y Branch.minus EndpointClass.nontrivial) :
    NontrivialFactor N (Nat.gcd (x - y) N) := by
  cases h with
  | nontrivial hcong hlo hhi =>
      exact ⟨Nat.gcd_dvd_right (x - y) N, hlo, hhi⟩

def p084N : Nat := 2386591561
def p084DenominatorFreeX : Nat := 2162071595
def p084DenominatorFreeY : Nat := 1811955009

theorem p084_w01_denominator_free_square_congruence :
    squareCongruence p084N p084DenominatorFreeX p084DenominatorFreeY := by
  unfold squareCongruence p084N p084DenominatorFreeX p084DenominatorFreeY
  native_decide

theorem p084_w01_denominator_free_minus_nontrivial_endpoint :
    SquareEndpointClass p084N p084DenominatorFreeX p084DenominatorFreeY
      Branch.minus EndpointClass.nontrivial := by
  apply SquareEndpointClass.nontrivial
  · exact p084_w01_denominator_free_square_congruence
  · unfold branchGcd p084N p084DenominatorFreeX p084DenominatorFreeY
    native_decide
  · unfold branchGcd p084N p084DenominatorFreeX p084DenominatorFreeY
    native_decide

theorem p084_w01_denominator_free_minus_nontrivial_factor :
    NontrivialFactor p084N
      (Nat.gcd (p084DenominatorFreeX - p084DenominatorFreeY) p084N) := by
  exact squareEndpointMinusNontrivialFactor
    p084_w01_denominator_free_minus_nontrivial_endpoint
