/-!
Generated P011-W03 Lean fixture file.

Source fixture set: problem_618_multiplier_retained_direct_gcd_proof_carrying_bridge/workstreams/P618-W01-multiplier-retained-direct-gcd-proof-carrying-bridge/multiplier_p011_direct_product_fixtures.json
Prepended kernel: problem_11_proof_carrying_factor_certificate_kernel/workstreams/P011-W01-factor-certificate-kernel/factor_certificate_kernel.lean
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

-- Fixture p618_p465_row_0001_b00_direct_product: direct_product
example : NontrivialFactor 493 17 := by
  exact directProductFactor (N := 493) (d := 17) (e := 29)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0001_b01_direct_product: direct_product
example : NontrivialFactor 493 29 := by
  exact directProductFactor (N := 493) (d := 29) (e := 17)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0003_b00_direct_product: direct_product
example : NontrivialFactor 493 29 := by
  exact directProductFactor (N := 493) (d := 29) (e := 17)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0005_b04_direct_product: direct_product
example : NontrivialFactor 493 17 := by
  exact directProductFactor (N := 493) (d := 17) (e := 29)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0009_b02_direct_product: direct_product
example : NontrivialFactor 493 17 := by
  exact directProductFactor (N := 493) (d := 17) (e := 29)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0009_b03_direct_product: direct_product
example : NontrivialFactor 493 29 := by
  exact directProductFactor (N := 493) (d := 29) (e := 17)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0011_b01_direct_product: direct_product
example : NontrivialFactor 493 17 := by
  exact directProductFactor (N := 493) (d := 17) (e := 29)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0011_b02_direct_product: direct_product
example : NontrivialFactor 493 29 := by
  exact directProductFactor (N := 493) (d := 29) (e := 17)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0013_b00_direct_product: direct_product
example : NontrivialFactor 493 29 := by
  exact directProductFactor (N := 493) (d := 29) (e := 17)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0015_b04_direct_product: direct_product
example : NontrivialFactor 493 17 := by
  exact directProductFactor (N := 493) (d := 17) (e := 29)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0019_b02_direct_product: direct_product
example : NontrivialFactor 493 17 := by
  exact directProductFactor (N := 493) (d := 17) (e := 29)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0019_b03_direct_product: direct_product
example : NontrivialFactor 493 29 := by
  exact directProductFactor (N := 493) (d := 29) (e := 17)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0021_b01_direct_product: direct_product
example : NontrivialFactor 493 17 := by
  exact directProductFactor (N := 493) (d := 17) (e := 29)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0021_b02_direct_product: direct_product
example : NontrivialFactor 493 29 := by
  exact directProductFactor (N := 493) (d := 29) (e := 17)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0023_b00_direct_product: direct_product
example : NontrivialFactor 493 17 := by
  exact directProductFactor (N := 493) (d := 17) (e := 29)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0023_b01_direct_product: direct_product
example : NontrivialFactor 493 29 := by
  exact directProductFactor (N := 493) (d := 29) (e := 17)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0025_b04_direct_product: direct_product
example : NontrivialFactor 493 17 := by
  exact directProductFactor (N := 493) (d := 17) (e := 29)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0029_b02_direct_product: direct_product
example : NontrivialFactor 493 17 := by
  exact directProductFactor (N := 493) (d := 17) (e := 29)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0029_b03_direct_product: direct_product
example : NontrivialFactor 493 29 := by
  exact directProductFactor (N := 493) (d := 29) (e := 17)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0031_b01_direct_product: direct_product
example : NontrivialFactor 493 17 := by
  exact directProductFactor (N := 493) (d := 17) (e := 29)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0031_b02_direct_product: direct_product
example : NontrivialFactor 493 29 := by
  exact directProductFactor (N := 493) (d := 29) (e := 17)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0033_b00_direct_product: direct_product
example : NontrivialFactor 493 17 := by
  exact directProductFactor (N := 493) (d := 17) (e := 29)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0033_b01_direct_product: direct_product
example : NontrivialFactor 493 29 := by
  exact directProductFactor (N := 493) (d := 29) (e := 17)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0035_b00_direct_product: direct_product
example : NontrivialFactor 493 29 := by
  exact directProductFactor (N := 493) (d := 29) (e := 17)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0039_b02_direct_product: direct_product
example : NontrivialFactor 493 17 := by
  exact directProductFactor (N := 493) (d := 17) (e := 29)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0039_b03_direct_product: direct_product
example : NontrivialFactor 493 29 := by
  exact directProductFactor (N := 493) (d := 29) (e := 17)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0041_b01_direct_product: direct_product
example : NontrivialFactor 493 17 := by
  exact directProductFactor (N := 493) (d := 17) (e := 29)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0041_b02_direct_product: direct_product
example : NontrivialFactor 493 29 := by
  exact directProductFactor (N := 493) (d := 29) (e := 17)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0043_b00_direct_product: direct_product
example : NontrivialFactor 493 17 := by
  exact directProductFactor (N := 493) (d := 17) (e := 29)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0043_b01_direct_product: direct_product
example : NontrivialFactor 493 29 := by
  exact directProductFactor (N := 493) (d := 29) (e := 17)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0045_b00_direct_product: direct_product
example : NontrivialFactor 493 29 := by
  exact directProductFactor (N := 493) (d := 29) (e := 17)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0047_b04_direct_product: direct_product
example : NontrivialFactor 493 17 := by
  exact directProductFactor (N := 493) (d := 17) (e := 29)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0049_b02_direct_product: direct_product
example : NontrivialFactor 493 17 := by
  exact directProductFactor (N := 493) (d := 17) (e := 29)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0049_b03_direct_product: direct_product
example : NontrivialFactor 493 29 := by
  exact directProductFactor (N := 493) (d := 29) (e := 17)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0051_b01_direct_product: direct_product
example : NontrivialFactor 493 17 := by
  exact directProductFactor (N := 493) (d := 17) (e := 29)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0051_b02_direct_product: direct_product
example : NontrivialFactor 493 29 := by
  exact directProductFactor (N := 493) (d := 29) (e := 17)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0053_b00_direct_product: direct_product
example : NontrivialFactor 493 17 := by
  exact directProductFactor (N := 493) (d := 17) (e := 29)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0053_b01_direct_product: direct_product
example : NontrivialFactor 493 29 := by
  exact directProductFactor (N := 493) (d := 29) (e := 17)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0055_b00_direct_product: direct_product
example : NontrivialFactor 493 29 := by
  exact directProductFactor (N := 493) (d := 29) (e := 17)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0057_b04_direct_product: direct_product
example : NontrivialFactor 493 17 := by
  exact directProductFactor (N := 493) (d := 17) (e := 29)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0061_b01_direct_product: direct_product
example : NontrivialFactor 493 17 := by
  exact directProductFactor (N := 493) (d := 17) (e := 29)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0061_b02_direct_product: direct_product
example : NontrivialFactor 493 29 := by
  exact directProductFactor (N := 493) (d := 29) (e := 17)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0063_b00_direct_product: direct_product
example : NontrivialFactor 493 17 := by
  exact directProductFactor (N := 493) (d := 17) (e := 29)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0063_b01_direct_product: direct_product
example : NontrivialFactor 493 29 := by
  exact directProductFactor (N := 493) (d := 29) (e := 17)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0065_b00_direct_product: direct_product
example : NontrivialFactor 493 29 := by
  exact directProductFactor (N := 493) (d := 29) (e := 17)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0067_b04_direct_product: direct_product
example : NontrivialFactor 493 17 := by
  exact directProductFactor (N := 493) (d := 17) (e := 29)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0071_b02_direct_product: direct_product
example : NontrivialFactor 493 17 := by
  exact directProductFactor (N := 493) (d := 17) (e := 29)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0071_b03_direct_product: direct_product
example : NontrivialFactor 493 29 := by
  exact directProductFactor (N := 493) (d := 29) (e := 17)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0075_b03_direct_product: direct_product
example : NontrivialFactor 589 19 := by
  exact directProductFactor (N := 589) (d := 19) (e := 31)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0077_b02_direct_product: direct_product
example : NontrivialFactor 589 19 := by
  exact directProductFactor (N := 589) (d := 19) (e := 31)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0077_b03_direct_product: direct_product
example : NontrivialFactor 589 31 := by
  exact directProductFactor (N := 589) (d := 31) (e := 19)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0079_b01_direct_product: direct_product
example : NontrivialFactor 589 19 := by
  exact directProductFactor (N := 589) (d := 19) (e := 31)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0079_b02_direct_product: direct_product
example : NontrivialFactor 589 31 := by
  exact directProductFactor (N := 589) (d := 31) (e := 19)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0081_b00_direct_product: direct_product
example : NontrivialFactor 589 19 := by
  exact directProductFactor (N := 589) (d := 19) (e := 31)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0081_b01_direct_product: direct_product
example : NontrivialFactor 589 31 := by
  exact directProductFactor (N := 589) (d := 31) (e := 19)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0083_b00_direct_product: direct_product
example : NontrivialFactor 589 31 := by
  exact directProductFactor (N := 589) (d := 31) (e := 19)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0085_b03_direct_product: direct_product
example : NontrivialFactor 589 19 := by
  exact directProductFactor (N := 589) (d := 19) (e := 31)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0087_b02_direct_product: direct_product
example : NontrivialFactor 589 19 := by
  exact directProductFactor (N := 589) (d := 19) (e := 31)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0087_b03_direct_product: direct_product
example : NontrivialFactor 589 31 := by
  exact directProductFactor (N := 589) (d := 31) (e := 19)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0089_b01_direct_product: direct_product
example : NontrivialFactor 589 19 := by
  exact directProductFactor (N := 589) (d := 19) (e := 31)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0089_b02_direct_product: direct_product
example : NontrivialFactor 589 31 := by
  exact directProductFactor (N := 589) (d := 31) (e := 19)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0091_b00_direct_product: direct_product
example : NontrivialFactor 589 19 := by
  exact directProductFactor (N := 589) (d := 19) (e := 31)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0091_b01_direct_product: direct_product
example : NontrivialFactor 589 31 := by
  exact directProductFactor (N := 589) (d := 31) (e := 19)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0093_b00_direct_product: direct_product
example : NontrivialFactor 589 31 := by
  exact directProductFactor (N := 589) (d := 31) (e := 19)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0097_b02_direct_product: direct_product
example : NontrivialFactor 589 19 := by
  exact directProductFactor (N := 589) (d := 19) (e := 31)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0097_b03_direct_product: direct_product
example : NontrivialFactor 589 31 := by
  exact directProductFactor (N := 589) (d := 31) (e := 19)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0099_b01_direct_product: direct_product
example : NontrivialFactor 589 19 := by
  exact directProductFactor (N := 589) (d := 19) (e := 31)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0099_b02_direct_product: direct_product
example : NontrivialFactor 589 31 := by
  exact directProductFactor (N := 589) (d := 31) (e := 19)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0101_b00_direct_product: direct_product
example : NontrivialFactor 589 19 := by
  exact directProductFactor (N := 589) (d := 19) (e := 31)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0101_b01_direct_product: direct_product
example : NontrivialFactor 589 31 := by
  exact directProductFactor (N := 589) (d := 31) (e := 19)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0103_b00_direct_product: direct_product
example : NontrivialFactor 589 31 := by
  exact directProductFactor (N := 589) (d := 31) (e := 19)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0107_b03_direct_product: direct_product
example : NontrivialFactor 589 19 := by
  exact directProductFactor (N := 589) (d := 19) (e := 31)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0109_b01_direct_product: direct_product
example : NontrivialFactor 589 19 := by
  exact directProductFactor (N := 589) (d := 19) (e := 31)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0109_b02_direct_product: direct_product
example : NontrivialFactor 589 31 := by
  exact directProductFactor (N := 589) (d := 31) (e := 19)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0111_b00_direct_product: direct_product
example : NontrivialFactor 589 19 := by
  exact directProductFactor (N := 589) (d := 19) (e := 31)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0111_b01_direct_product: direct_product
example : NontrivialFactor 589 31 := by
  exact directProductFactor (N := 589) (d := 31) (e := 19)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0113_b00_direct_product: direct_product
example : NontrivialFactor 589 31 := by
  exact directProductFactor (N := 589) (d := 31) (e := 19)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0117_b03_direct_product: direct_product
example : NontrivialFactor 589 19 := by
  exact directProductFactor (N := 589) (d := 19) (e := 31)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0119_b02_direct_product: direct_product
example : NontrivialFactor 589 19 := by
  exact directProductFactor (N := 589) (d := 19) (e := 31)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0119_b03_direct_product: direct_product
example : NontrivialFactor 589 31 := by
  exact directProductFactor (N := 589) (d := 31) (e := 19)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0121_b00_direct_product: direct_product
example : NontrivialFactor 589 19 := by
  exact directProductFactor (N := 589) (d := 19) (e := 31)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0121_b01_direct_product: direct_product
example : NontrivialFactor 589 31 := by
  exact directProductFactor (N := 589) (d := 31) (e := 19)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0123_b00_direct_product: direct_product
example : NontrivialFactor 589 31 := by
  exact directProductFactor (N := 589) (d := 31) (e := 19)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0127_b03_direct_product: direct_product
example : NontrivialFactor 589 19 := by
  exact directProductFactor (N := 589) (d := 19) (e := 31)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0129_b02_direct_product: direct_product
example : NontrivialFactor 589 19 := by
  exact directProductFactor (N := 589) (d := 19) (e := 31)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0129_b03_direct_product: direct_product
example : NontrivialFactor 589 31 := by
  exact directProductFactor (N := 589) (d := 31) (e := 19)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0131_b01_direct_product: direct_product
example : NontrivialFactor 589 19 := by
  exact directProductFactor (N := 589) (d := 19) (e := 31)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0131_b02_direct_product: direct_product
example : NontrivialFactor 589 31 := by
  exact directProductFactor (N := 589) (d := 31) (e := 19)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0133_b00_direct_product: direct_product
example : NontrivialFactor 589 31 := by
  exact directProductFactor (N := 589) (d := 31) (e := 19)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0137_b03_direct_product: direct_product
example : NontrivialFactor 589 19 := by
  exact directProductFactor (N := 589) (d := 19) (e := 31)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0139_b02_direct_product: direct_product
example : NontrivialFactor 589 19 := by
  exact directProductFactor (N := 589) (d := 19) (e := 31)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0139_b03_direct_product: direct_product
example : NontrivialFactor 589 31 := by
  exact directProductFactor (N := 589) (d := 31) (e := 19)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0141_b01_direct_product: direct_product
example : NontrivialFactor 589 19 := by
  exact directProductFactor (N := 589) (d := 19) (e := 31)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0141_b02_direct_product: direct_product
example : NontrivialFactor 589 31 := by
  exact directProductFactor (N := 589) (d := 31) (e := 19)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0143_b00_direct_product: direct_product
example : NontrivialFactor 589 19 := by
  exact directProductFactor (N := 589) (d := 19) (e := 31)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0143_b01_direct_product: direct_product
example : NontrivialFactor 589 31 := by
  exact directProductFactor (N := 589) (d := 31) (e := 19)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0145_b02_direct_product: direct_product
example : NontrivialFactor 851 23 := by
  exact directProductFactor (N := 851) (d := 23) (e := 37)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0147_b01_direct_product: direct_product
example : NontrivialFactor 851 23 := by
  exact directProductFactor (N := 851) (d := 23) (e := 37)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0147_b02_direct_product: direct_product
example : NontrivialFactor 851 37 := by
  exact directProductFactor (N := 851) (d := 37) (e := 23)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0149_b00_direct_product: direct_product
example : NontrivialFactor 851 23 := by
  exact directProductFactor (N := 851) (d := 23) (e := 37)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0149_b01_direct_product: direct_product
example : NontrivialFactor 851 37 := by
  exact directProductFactor (N := 851) (d := 37) (e := 23)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0151_b00_direct_product: direct_product
example : NontrivialFactor 851 37 := by
  exact directProductFactor (N := 851) (d := 37) (e := 23)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0155_b03_direct_product: direct_product
example : NontrivialFactor 851 23 := by
  exact directProductFactor (N := 851) (d := 23) (e := 37)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0155_b04_direct_product: direct_product
example : NontrivialFactor 851 37 := by
  exact directProductFactor (N := 851) (d := 37) (e := 23)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0157_b01_direct_product: direct_product
example : NontrivialFactor 851 23 := by
  exact directProductFactor (N := 851) (d := 23) (e := 37)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0157_b02_direct_product: direct_product
example : NontrivialFactor 851 37 := by
  exact directProductFactor (N := 851) (d := 37) (e := 23)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0159_b00_direct_product: direct_product
example : NontrivialFactor 851 23 := by
  exact directProductFactor (N := 851) (d := 23) (e := 37)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0159_b01_direct_product: direct_product
example : NontrivialFactor 851 37 := by
  exact directProductFactor (N := 851) (d := 37) (e := 23)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0161_b00_direct_product: direct_product
example : NontrivialFactor 851 37 := by
  exact directProductFactor (N := 851) (d := 37) (e := 23)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0165_b03_direct_product: direct_product
example : NontrivialFactor 851 23 := by
  exact directProductFactor (N := 851) (d := 23) (e := 37)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0165_b04_direct_product: direct_product
example : NontrivialFactor 851 37 := by
  exact directProductFactor (N := 851) (d := 37) (e := 23)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0167_b02_direct_product: direct_product
example : NontrivialFactor 851 23 := by
  exact directProductFactor (N := 851) (d := 23) (e := 37)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0169_b00_direct_product: direct_product
example : NontrivialFactor 851 23 := by
  exact directProductFactor (N := 851) (d := 23) (e := 37)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0169_b01_direct_product: direct_product
example : NontrivialFactor 851 37 := by
  exact directProductFactor (N := 851) (d := 37) (e := 23)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0171_b00_direct_product: direct_product
example : NontrivialFactor 851 37 := by
  exact directProductFactor (N := 851) (d := 37) (e := 23)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0175_b03_direct_product: direct_product
example : NontrivialFactor 851 23 := by
  exact directProductFactor (N := 851) (d := 23) (e := 37)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0175_b04_direct_product: direct_product
example : NontrivialFactor 851 37 := by
  exact directProductFactor (N := 851) (d := 37) (e := 23)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0177_b02_direct_product: direct_product
example : NontrivialFactor 851 23 := by
  exact directProductFactor (N := 851) (d := 23) (e := 37)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0179_b01_direct_product: direct_product
example : NontrivialFactor 851 23 := by
  exact directProductFactor (N := 851) (d := 23) (e := 37)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0179_b02_direct_product: direct_product
example : NontrivialFactor 851 37 := by
  exact directProductFactor (N := 851) (d := 37) (e := 23)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0181_b00_direct_product: direct_product
example : NontrivialFactor 851 37 := by
  exact directProductFactor (N := 851) (d := 37) (e := 23)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0185_b03_direct_product: direct_product
example : NontrivialFactor 851 23 := by
  exact directProductFactor (N := 851) (d := 23) (e := 37)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0185_b04_direct_product: direct_product
example : NontrivialFactor 851 37 := by
  exact directProductFactor (N := 851) (d := 37) (e := 23)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0187_b02_direct_product: direct_product
example : NontrivialFactor 851 23 := by
  exact directProductFactor (N := 851) (d := 23) (e := 37)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0189_b01_direct_product: direct_product
example : NontrivialFactor 851 23 := by
  exact directProductFactor (N := 851) (d := 23) (e := 37)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0189_b02_direct_product: direct_product
example : NontrivialFactor 851 37 := by
  exact directProductFactor (N := 851) (d := 37) (e := 23)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0191_b00_direct_product: direct_product
example : NontrivialFactor 851 23 := by
  exact directProductFactor (N := 851) (d := 23) (e := 37)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0191_b01_direct_product: direct_product
example : NontrivialFactor 851 37 := by
  exact directProductFactor (N := 851) (d := 37) (e := 23)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0195_b03_direct_product: direct_product
example : NontrivialFactor 851 23 := by
  exact directProductFactor (N := 851) (d := 23) (e := 37)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0195_b04_direct_product: direct_product
example : NontrivialFactor 851 37 := by
  exact directProductFactor (N := 851) (d := 37) (e := 23)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0197_b02_direct_product: direct_product
example : NontrivialFactor 851 23 := by
  exact directProductFactor (N := 851) (d := 23) (e := 37)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0199_b01_direct_product: direct_product
example : NontrivialFactor 851 23 := by
  exact directProductFactor (N := 851) (d := 23) (e := 37)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0199_b02_direct_product: direct_product
example : NontrivialFactor 851 37 := by
  exact directProductFactor (N := 851) (d := 37) (e := 23)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0201_b00_direct_product: direct_product
example : NontrivialFactor 851 23 := by
  exact directProductFactor (N := 851) (d := 23) (e := 37)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0201_b01_direct_product: direct_product
example : NontrivialFactor 851 37 := by
  exact directProductFactor (N := 851) (d := 37) (e := 23)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0203_b00_direct_product: direct_product
example : NontrivialFactor 851 37 := by
  exact directProductFactor (N := 851) (d := 37) (e := 23)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0205_b03_direct_product: direct_product
example : NontrivialFactor 851 23 := by
  exact directProductFactor (N := 851) (d := 23) (e := 37)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0205_b04_direct_product: direct_product
example : NontrivialFactor 851 37 := by
  exact directProductFactor (N := 851) (d := 37) (e := 23)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0207_b02_direct_product: direct_product
example : NontrivialFactor 851 23 := by
  exact directProductFactor (N := 851) (d := 23) (e := 37)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0209_b01_direct_product: direct_product
example : NontrivialFactor 851 23 := by
  exact directProductFactor (N := 851) (d := 23) (e := 37)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0209_b02_direct_product: direct_product
example : NontrivialFactor 851 37 := by
  exact directProductFactor (N := 851) (d := 37) (e := 23)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0211_b00_direct_product: direct_product
example : NontrivialFactor 851 23 := by
  exact directProductFactor (N := 851) (d := 23) (e := 37)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0211_b01_direct_product: direct_product
example : NontrivialFactor 851 37 := by
  exact directProductFactor (N := 851) (d := 37) (e := 23)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0213_b00_direct_product: direct_product
example : NontrivialFactor 851 37 := by
  exact directProductFactor (N := 851) (d := 37) (e := 23)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0217_b00_direct_product: direct_product
example : NontrivialFactor 1189 29 := by
  exact directProductFactor (N := 1189) (d := 29) (e := 41)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0217_b01_direct_product: direct_product
example : NontrivialFactor 1189 41 := by
  exact directProductFactor (N := 1189) (d := 41) (e := 29)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0219_b00_direct_product: direct_product
example : NontrivialFactor 1189 41 := by
  exact directProductFactor (N := 1189) (d := 41) (e := 29)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0221_b04_direct_product: direct_product
example : NontrivialFactor 1189 29 := by
  exact directProductFactor (N := 1189) (d := 29) (e := 41)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0225_b02_direct_product: direct_product
example : NontrivialFactor 1189 29 := by
  exact directProductFactor (N := 1189) (d := 29) (e := 41)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0225_b03_direct_product: direct_product
example : NontrivialFactor 1189 41 := by
  exact directProductFactor (N := 1189) (d := 41) (e := 29)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0227_b01_direct_product: direct_product
example : NontrivialFactor 1189 29 := by
  exact directProductFactor (N := 1189) (d := 29) (e := 41)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0227_b02_direct_product: direct_product
example : NontrivialFactor 1189 41 := by
  exact directProductFactor (N := 1189) (d := 41) (e := 29)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0229_b00_direct_product: direct_product
example : NontrivialFactor 1189 41 := by
  exact directProductFactor (N := 1189) (d := 41) (e := 29)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0231_b04_direct_product: direct_product
example : NontrivialFactor 1189 29 := by
  exact directProductFactor (N := 1189) (d := 29) (e := 41)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0235_b02_direct_product: direct_product
example : NontrivialFactor 1189 29 := by
  exact directProductFactor (N := 1189) (d := 29) (e := 41)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0235_b03_direct_product: direct_product
example : NontrivialFactor 1189 41 := by
  exact directProductFactor (N := 1189) (d := 41) (e := 29)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0237_b01_direct_product: direct_product
example : NontrivialFactor 1189 29 := by
  exact directProductFactor (N := 1189) (d := 29) (e := 41)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0237_b02_direct_product: direct_product
example : NontrivialFactor 1189 41 := by
  exact directProductFactor (N := 1189) (d := 41) (e := 29)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0239_b00_direct_product: direct_product
example : NontrivialFactor 1189 29 := by
  exact directProductFactor (N := 1189) (d := 29) (e := 41)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0239_b01_direct_product: direct_product
example : NontrivialFactor 1189 41 := by
  exact directProductFactor (N := 1189) (d := 41) (e := 29)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0241_b04_direct_product: direct_product
example : NontrivialFactor 1189 29 := by
  exact directProductFactor (N := 1189) (d := 29) (e := 41)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0245_b02_direct_product: direct_product
example : NontrivialFactor 1189 29 := by
  exact directProductFactor (N := 1189) (d := 29) (e := 41)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0245_b03_direct_product: direct_product
example : NontrivialFactor 1189 41 := by
  exact directProductFactor (N := 1189) (d := 41) (e := 29)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0247_b01_direct_product: direct_product
example : NontrivialFactor 1189 29 := by
  exact directProductFactor (N := 1189) (d := 29) (e := 41)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0247_b02_direct_product: direct_product
example : NontrivialFactor 1189 41 := by
  exact directProductFactor (N := 1189) (d := 41) (e := 29)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0249_b00_direct_product: direct_product
example : NontrivialFactor 1189 29 := by
  exact directProductFactor (N := 1189) (d := 29) (e := 41)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0249_b01_direct_product: direct_product
example : NontrivialFactor 1189 41 := by
  exact directProductFactor (N := 1189) (d := 41) (e := 29)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0251_b00_direct_product: direct_product
example : NontrivialFactor 1189 41 := by
  exact directProductFactor (N := 1189) (d := 41) (e := 29)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0255_b02_direct_product: direct_product
example : NontrivialFactor 1189 29 := by
  exact directProductFactor (N := 1189) (d := 29) (e := 41)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0255_b03_direct_product: direct_product
example : NontrivialFactor 1189 41 := by
  exact directProductFactor (N := 1189) (d := 41) (e := 29)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0257_b01_direct_product: direct_product
example : NontrivialFactor 1189 29 := by
  exact directProductFactor (N := 1189) (d := 29) (e := 41)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0257_b02_direct_product: direct_product
example : NontrivialFactor 1189 41 := by
  exact directProductFactor (N := 1189) (d := 41) (e := 29)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0259_b00_direct_product: direct_product
example : NontrivialFactor 1189 29 := by
  exact directProductFactor (N := 1189) (d := 29) (e := 41)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0259_b01_direct_product: direct_product
example : NontrivialFactor 1189 41 := by
  exact directProductFactor (N := 1189) (d := 41) (e := 29)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0261_b00_direct_product: direct_product
example : NontrivialFactor 1189 41 := by
  exact directProductFactor (N := 1189) (d := 41) (e := 29)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0263_b04_direct_product: direct_product
example : NontrivialFactor 1189 29 := by
  exact directProductFactor (N := 1189) (d := 29) (e := 41)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0265_b02_direct_product: direct_product
example : NontrivialFactor 1189 29 := by
  exact directProductFactor (N := 1189) (d := 29) (e := 41)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0265_b03_direct_product: direct_product
example : NontrivialFactor 1189 41 := by
  exact directProductFactor (N := 1189) (d := 41) (e := 29)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0267_b01_direct_product: direct_product
example : NontrivialFactor 1189 29 := by
  exact directProductFactor (N := 1189) (d := 29) (e := 41)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0267_b02_direct_product: direct_product
example : NontrivialFactor 1189 41 := by
  exact directProductFactor (N := 1189) (d := 41) (e := 29)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0269_b00_direct_product: direct_product
example : NontrivialFactor 1189 29 := by
  exact directProductFactor (N := 1189) (d := 29) (e := 41)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0269_b01_direct_product: direct_product
example : NontrivialFactor 1189 41 := by
  exact directProductFactor (N := 1189) (d := 41) (e := 29)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0271_b00_direct_product: direct_product
example : NontrivialFactor 1189 41 := by
  exact directProductFactor (N := 1189) (d := 41) (e := 29)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0273_b04_direct_product: direct_product
example : NontrivialFactor 1189 29 := by
  exact directProductFactor (N := 1189) (d := 29) (e := 41)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0277_b01_direct_product: direct_product
example : NontrivialFactor 1189 29 := by
  exact directProductFactor (N := 1189) (d := 29) (e := 41)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0277_b02_direct_product: direct_product
example : NontrivialFactor 1189 41 := by
  exact directProductFactor (N := 1189) (d := 41) (e := 29)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0279_b00_direct_product: direct_product
example : NontrivialFactor 1189 29 := by
  exact directProductFactor (N := 1189) (d := 29) (e := 41)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0279_b01_direct_product: direct_product
example : NontrivialFactor 1189 41 := by
  exact directProductFactor (N := 1189) (d := 41) (e := 29)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0281_b00_direct_product: direct_product
example : NontrivialFactor 1189 41 := by
  exact directProductFactor (N := 1189) (d := 41) (e := 29)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0283_b04_direct_product: direct_product
example : NontrivialFactor 1189 29 := by
  exact directProductFactor (N := 1189) (d := 29) (e := 41)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0287_b02_direct_product: direct_product
example : NontrivialFactor 1189 29 := by
  exact directProductFactor (N := 1189) (d := 29) (e := 41)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0287_b03_direct_product: direct_product
example : NontrivialFactor 1189 41 := by
  exact directProductFactor (N := 1189) (d := 41) (e := 29)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0291_b03_direct_product: direct_product
example : NontrivialFactor 1333 31 := by
  exact directProductFactor (N := 1333) (d := 31) (e := 43)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0293_b02_direct_product: direct_product
example : NontrivialFactor 1333 31 := by
  exact directProductFactor (N := 1333) (d := 31) (e := 43)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0293_b03_direct_product: direct_product
example : NontrivialFactor 1333 43 := by
  exact directProductFactor (N := 1333) (d := 43) (e := 31)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0295_b01_direct_product: direct_product
example : NontrivialFactor 1333 31 := by
  exact directProductFactor (N := 1333) (d := 31) (e := 43)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0295_b02_direct_product: direct_product
example : NontrivialFactor 1333 43 := by
  exact directProductFactor (N := 1333) (d := 43) (e := 31)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0297_b00_direct_product: direct_product
example : NontrivialFactor 1333 31 := by
  exact directProductFactor (N := 1333) (d := 31) (e := 43)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0297_b01_direct_product: direct_product
example : NontrivialFactor 1333 43 := by
  exact directProductFactor (N := 1333) (d := 43) (e := 31)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0299_b00_direct_product: direct_product
example : NontrivialFactor 1333 43 := by
  exact directProductFactor (N := 1333) (d := 43) (e := 31)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0301_b03_direct_product: direct_product
example : NontrivialFactor 1333 31 := by
  exact directProductFactor (N := 1333) (d := 31) (e := 43)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0303_b02_direct_product: direct_product
example : NontrivialFactor 1333 31 := by
  exact directProductFactor (N := 1333) (d := 31) (e := 43)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0303_b03_direct_product: direct_product
example : NontrivialFactor 1333 43 := by
  exact directProductFactor (N := 1333) (d := 43) (e := 31)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0305_b01_direct_product: direct_product
example : NontrivialFactor 1333 31 := by
  exact directProductFactor (N := 1333) (d := 31) (e := 43)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0305_b02_direct_product: direct_product
example : NontrivialFactor 1333 43 := by
  exact directProductFactor (N := 1333) (d := 43) (e := 31)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0307_b00_direct_product: direct_product
example : NontrivialFactor 1333 31 := by
  exact directProductFactor (N := 1333) (d := 31) (e := 43)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0307_b01_direct_product: direct_product
example : NontrivialFactor 1333 43 := by
  exact directProductFactor (N := 1333) (d := 43) (e := 31)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0309_b00_direct_product: direct_product
example : NontrivialFactor 1333 43 := by
  exact directProductFactor (N := 1333) (d := 43) (e := 31)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0313_b02_direct_product: direct_product
example : NontrivialFactor 1333 31 := by
  exact directProductFactor (N := 1333) (d := 31) (e := 43)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0313_b03_direct_product: direct_product
example : NontrivialFactor 1333 43 := by
  exact directProductFactor (N := 1333) (d := 43) (e := 31)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0315_b01_direct_product: direct_product
example : NontrivialFactor 1333 31 := by
  exact directProductFactor (N := 1333) (d := 31) (e := 43)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0315_b02_direct_product: direct_product
example : NontrivialFactor 1333 43 := by
  exact directProductFactor (N := 1333) (d := 43) (e := 31)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0317_b00_direct_product: direct_product
example : NontrivialFactor 1333 31 := by
  exact directProductFactor (N := 1333) (d := 31) (e := 43)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0317_b01_direct_product: direct_product
example : NontrivialFactor 1333 43 := by
  exact directProductFactor (N := 1333) (d := 43) (e := 31)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0319_b00_direct_product: direct_product
example : NontrivialFactor 1333 43 := by
  exact directProductFactor (N := 1333) (d := 43) (e := 31)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0323_b03_direct_product: direct_product
example : NontrivialFactor 1333 31 := by
  exact directProductFactor (N := 1333) (d := 31) (e := 43)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0325_b01_direct_product: direct_product
example : NontrivialFactor 1333 31 := by
  exact directProductFactor (N := 1333) (d := 31) (e := 43)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0325_b02_direct_product: direct_product
example : NontrivialFactor 1333 43 := by
  exact directProductFactor (N := 1333) (d := 43) (e := 31)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0327_b00_direct_product: direct_product
example : NontrivialFactor 1333 31 := by
  exact directProductFactor (N := 1333) (d := 31) (e := 43)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0327_b01_direct_product: direct_product
example : NontrivialFactor 1333 43 := by
  exact directProductFactor (N := 1333) (d := 43) (e := 31)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0329_b00_direct_product: direct_product
example : NontrivialFactor 1333 43 := by
  exact directProductFactor (N := 1333) (d := 43) (e := 31)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0333_b03_direct_product: direct_product
example : NontrivialFactor 1333 31 := by
  exact directProductFactor (N := 1333) (d := 31) (e := 43)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0335_b02_direct_product: direct_product
example : NontrivialFactor 1333 31 := by
  exact directProductFactor (N := 1333) (d := 31) (e := 43)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0335_b03_direct_product: direct_product
example : NontrivialFactor 1333 43 := by
  exact directProductFactor (N := 1333) (d := 43) (e := 31)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0337_b00_direct_product: direct_product
example : NontrivialFactor 1333 31 := by
  exact directProductFactor (N := 1333) (d := 31) (e := 43)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0337_b01_direct_product: direct_product
example : NontrivialFactor 1333 43 := by
  exact directProductFactor (N := 1333) (d := 43) (e := 31)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0339_b00_direct_product: direct_product
example : NontrivialFactor 1333 43 := by
  exact directProductFactor (N := 1333) (d := 43) (e := 31)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0343_b03_direct_product: direct_product
example : NontrivialFactor 1333 31 := by
  exact directProductFactor (N := 1333) (d := 31) (e := 43)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0345_b02_direct_product: direct_product
example : NontrivialFactor 1333 31 := by
  exact directProductFactor (N := 1333) (d := 31) (e := 43)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0345_b03_direct_product: direct_product
example : NontrivialFactor 1333 43 := by
  exact directProductFactor (N := 1333) (d := 43) (e := 31)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0347_b01_direct_product: direct_product
example : NontrivialFactor 1333 31 := by
  exact directProductFactor (N := 1333) (d := 31) (e := 43)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0347_b02_direct_product: direct_product
example : NontrivialFactor 1333 43 := by
  exact directProductFactor (N := 1333) (d := 43) (e := 31)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0349_b00_direct_product: direct_product
example : NontrivialFactor 1333 43 := by
  exact directProductFactor (N := 1333) (d := 43) (e := 31)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0353_b03_direct_product: direct_product
example : NontrivialFactor 1333 31 := by
  exact directProductFactor (N := 1333) (d := 31) (e := 43)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0355_b02_direct_product: direct_product
example : NontrivialFactor 1333 31 := by
  exact directProductFactor (N := 1333) (d := 31) (e := 43)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0355_b03_direct_product: direct_product
example : NontrivialFactor 1333 43 := by
  exact directProductFactor (N := 1333) (d := 43) (e := 31)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0357_b01_direct_product: direct_product
example : NontrivialFactor 1333 31 := by
  exact directProductFactor (N := 1333) (d := 31) (e := 43)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0357_b02_direct_product: direct_product
example : NontrivialFactor 1333 43 := by
  exact directProductFactor (N := 1333) (d := 43) (e := 31)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0359_b00_direct_product: direct_product
example : NontrivialFactor 1333 31 := by
  exact directProductFactor (N := 1333) (d := 31) (e := 43)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0359_b01_direct_product: direct_product
example : NontrivialFactor 1333 43 := by
  exact directProductFactor (N := 1333) (d := 43) (e := 31)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0361_b02_direct_product: direct_product
example : NontrivialFactor 1739 37 := by
  exact directProductFactor (N := 1739) (d := 37) (e := 47)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0363_b01_direct_product: direct_product
example : NontrivialFactor 1739 37 := by
  exact directProductFactor (N := 1739) (d := 37) (e := 47)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0363_b02_direct_product: direct_product
example : NontrivialFactor 1739 47 := by
  exact directProductFactor (N := 1739) (d := 47) (e := 37)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0365_b00_direct_product: direct_product
example : NontrivialFactor 1739 37 := by
  exact directProductFactor (N := 1739) (d := 37) (e := 47)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0365_b01_direct_product: direct_product
example : NontrivialFactor 1739 47 := by
  exact directProductFactor (N := 1739) (d := 47) (e := 37)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0367_b00_direct_product: direct_product
example : NontrivialFactor 1739 47 := by
  exact directProductFactor (N := 1739) (d := 47) (e := 37)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0371_b03_direct_product: direct_product
example : NontrivialFactor 1739 37 := by
  exact directProductFactor (N := 1739) (d := 37) (e := 47)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0371_b04_direct_product: direct_product
example : NontrivialFactor 1739 47 := by
  exact directProductFactor (N := 1739) (d := 47) (e := 37)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0373_b01_direct_product: direct_product
example : NontrivialFactor 1739 37 := by
  exact directProductFactor (N := 1739) (d := 37) (e := 47)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0373_b02_direct_product: direct_product
example : NontrivialFactor 1739 47 := by
  exact directProductFactor (N := 1739) (d := 47) (e := 37)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0375_b00_direct_product: direct_product
example : NontrivialFactor 1739 37 := by
  exact directProductFactor (N := 1739) (d := 37) (e := 47)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0375_b01_direct_product: direct_product
example : NontrivialFactor 1739 47 := by
  exact directProductFactor (N := 1739) (d := 47) (e := 37)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0377_b00_direct_product: direct_product
example : NontrivialFactor 1739 47 := by
  exact directProductFactor (N := 1739) (d := 47) (e := 37)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0381_b03_direct_product: direct_product
example : NontrivialFactor 1739 37 := by
  exact directProductFactor (N := 1739) (d := 37) (e := 47)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0381_b04_direct_product: direct_product
example : NontrivialFactor 1739 47 := by
  exact directProductFactor (N := 1739) (d := 47) (e := 37)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0383_b02_direct_product: direct_product
example : NontrivialFactor 1739 37 := by
  exact directProductFactor (N := 1739) (d := 37) (e := 47)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0385_b00_direct_product: direct_product
example : NontrivialFactor 1739 37 := by
  exact directProductFactor (N := 1739) (d := 37) (e := 47)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0385_b01_direct_product: direct_product
example : NontrivialFactor 1739 47 := by
  exact directProductFactor (N := 1739) (d := 47) (e := 37)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0387_b00_direct_product: direct_product
example : NontrivialFactor 1739 47 := by
  exact directProductFactor (N := 1739) (d := 47) (e := 37)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0391_b03_direct_product: direct_product
example : NontrivialFactor 1739 37 := by
  exact directProductFactor (N := 1739) (d := 37) (e := 47)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0391_b04_direct_product: direct_product
example : NontrivialFactor 1739 47 := by
  exact directProductFactor (N := 1739) (d := 47) (e := 37)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0393_b02_direct_product: direct_product
example : NontrivialFactor 1739 37 := by
  exact directProductFactor (N := 1739) (d := 37) (e := 47)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0395_b01_direct_product: direct_product
example : NontrivialFactor 1739 37 := by
  exact directProductFactor (N := 1739) (d := 37) (e := 47)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0395_b02_direct_product: direct_product
example : NontrivialFactor 1739 47 := by
  exact directProductFactor (N := 1739) (d := 47) (e := 37)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0397_b00_direct_product: direct_product
example : NontrivialFactor 1739 47 := by
  exact directProductFactor (N := 1739) (d := 47) (e := 37)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0401_b03_direct_product: direct_product
example : NontrivialFactor 1739 37 := by
  exact directProductFactor (N := 1739) (d := 37) (e := 47)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0401_b04_direct_product: direct_product
example : NontrivialFactor 1739 47 := by
  exact directProductFactor (N := 1739) (d := 47) (e := 37)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0403_b02_direct_product: direct_product
example : NontrivialFactor 1739 37 := by
  exact directProductFactor (N := 1739) (d := 37) (e := 47)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0405_b01_direct_product: direct_product
example : NontrivialFactor 1739 37 := by
  exact directProductFactor (N := 1739) (d := 37) (e := 47)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0405_b02_direct_product: direct_product
example : NontrivialFactor 1739 47 := by
  exact directProductFactor (N := 1739) (d := 47) (e := 37)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0407_b00_direct_product: direct_product
example : NontrivialFactor 1739 37 := by
  exact directProductFactor (N := 1739) (d := 37) (e := 47)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0407_b01_direct_product: direct_product
example : NontrivialFactor 1739 47 := by
  exact directProductFactor (N := 1739) (d := 47) (e := 37)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0411_b03_direct_product: direct_product
example : NontrivialFactor 1739 37 := by
  exact directProductFactor (N := 1739) (d := 37) (e := 47)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0411_b04_direct_product: direct_product
example : NontrivialFactor 1739 47 := by
  exact directProductFactor (N := 1739) (d := 47) (e := 37)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0413_b02_direct_product: direct_product
example : NontrivialFactor 1739 37 := by
  exact directProductFactor (N := 1739) (d := 37) (e := 47)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0415_b01_direct_product: direct_product
example : NontrivialFactor 1739 37 := by
  exact directProductFactor (N := 1739) (d := 37) (e := 47)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0415_b02_direct_product: direct_product
example : NontrivialFactor 1739 47 := by
  exact directProductFactor (N := 1739) (d := 47) (e := 37)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0417_b00_direct_product: direct_product
example : NontrivialFactor 1739 37 := by
  exact directProductFactor (N := 1739) (d := 37) (e := 47)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0417_b01_direct_product: direct_product
example : NontrivialFactor 1739 47 := by
  exact directProductFactor (N := 1739) (d := 47) (e := 37)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0419_b00_direct_product: direct_product
example : NontrivialFactor 1739 47 := by
  exact directProductFactor (N := 1739) (d := 47) (e := 37)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0421_b03_direct_product: direct_product
example : NontrivialFactor 1739 37 := by
  exact directProductFactor (N := 1739) (d := 37) (e := 47)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0421_b04_direct_product: direct_product
example : NontrivialFactor 1739 47 := by
  exact directProductFactor (N := 1739) (d := 47) (e := 37)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0423_b02_direct_product: direct_product
example : NontrivialFactor 1739 37 := by
  exact directProductFactor (N := 1739) (d := 37) (e := 47)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0425_b01_direct_product: direct_product
example : NontrivialFactor 1739 37 := by
  exact directProductFactor (N := 1739) (d := 37) (e := 47)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0425_b02_direct_product: direct_product
example : NontrivialFactor 1739 47 := by
  exact directProductFactor (N := 1739) (d := 47) (e := 37)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0427_b00_direct_product: direct_product
example : NontrivialFactor 1739 37 := by
  exact directProductFactor (N := 1739) (d := 37) (e := 47)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0427_b01_direct_product: direct_product
example : NontrivialFactor 1739 47 := by
  exact directProductFactor (N := 1739) (d := 47) (e := 37)
    (by decide) (by decide) (by decide)

-- Fixture p618_p465_row_0429_b00_direct_product: direct_product
example : NontrivialFactor 1739 47 := by
  exact directProductFactor (N := 1739) (d := 47) (e := 37)
    (by decide) (by decide) (by decide)
