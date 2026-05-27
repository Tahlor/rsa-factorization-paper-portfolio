/-!
Generated P011-W03 Lean fixture file.

Source fixture set: problem_11_proof_carrying_factor_certificate_kernel/workstreams/P011-W02-certificate-format-spec/valid_certificates.json
Prepended kernel: /home/ubuntu/Projects/prime_factorization/rsa_factorization/problem_11_proof_carrying_factor_certificate_kernel/workstreams/P011-W01-factor-certificate-kernel/factor_certificate_kernel.lean
The Python emitter and JSON validator are precheck tools only; the
examples below are checked by Lean against the W01 theorem boundary.
-/

/-!
Standalone proof-carrying factor certificate kernel for P011.

The kernel verifies supplied certificates only.  It proves that explicit gcd
bounds from a square-congruence certificate, or an explicit divisor-product
witness, imply a nontrivial divisor of `N`.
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

theorem directProductFactor
    {N d e : Nat}
    (hprod : d * e = N)
    (hlo : 1 < d)
    (hhi : d < N) :
    NontrivialFactor N d := by
  exact ⟨⟨e, hprod.symm⟩, hlo, hhi⟩

theorem directProductFactorExists
    {N d e : Nat}
    (hprod : d * e = N)
    (hlo : 1 < d)
    (hhi : d < N) :
    ∃ f : Nat, NontrivialFactor N f := by
  exact ⟨d, directProductFactor hprod hlo hhi⟩

example : squareCongruence 15 4 1 := by
  rfl

example : NontrivialFactor 15 (Nat.gcd (4 - 1) 15) := by
  exact squareCongruenceGcdMinusFactor (N := 15) (x := 4) (y := 1)
    (by rfl) (by decide) (by decide)

example : ∃ d : Nat, NontrivialFactor 15 d := by
  exact squareCongruenceGcdMinusExists (N := 15) (x := 4) (y := 1)
    (by rfl) (by decide) (by decide)

example : NontrivialFactor 21 3 := by
  exact directProductFactor (N := 21) (d := 3) (e := 7)
    (by decide) (by decide) (by decide)

example : ∃ d : Nat, NontrivialFactor 21 d := by
  exact directProductFactorExists (N := 21) (d := 3) (e := 7)
    (by decide) (by decide) (by decide)

/- Generated examples from accepted W02 fixture cases. -/

-- Fixture w01_square_minus_N15: square_congruence_gcd_minus
example : NontrivialFactor 15 3 := by
  simpa using
    (squareCongruenceGcdMinusFactor (N := 15) (x := 4) (y := 1)
      (by rfl) (by decide) (by decide))

-- Fixture square_plus_N15: square_congruence_gcd_plus
example : NontrivialFactor 15 5 := by
  simpa using
    (squareCongruenceGcdPlusFactor (N := 15) (x := 4) (y := 1)
      (by rfl) (by decide) (by decide))

-- Fixture w01_direct_product_N21: direct_product
example : NontrivialFactor 21 3 := by
  exact directProductFactor (N := 21) (d := 3) (e := 7)
    (by decide) (by decide) (by decide)
