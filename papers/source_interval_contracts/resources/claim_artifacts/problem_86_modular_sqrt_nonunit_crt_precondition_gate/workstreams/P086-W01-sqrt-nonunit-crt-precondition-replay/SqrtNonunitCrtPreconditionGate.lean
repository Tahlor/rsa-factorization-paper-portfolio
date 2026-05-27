import Std

/-!
P086 square-root nonunit CRT precondition boundary.

When a public square-root predicate row uses a modulus `M` with
`1 < Nat.gcd N M`, the gcd itself is already a common divisor of the RSA-style
semiprime candidate `N` and the public modulus. With the side condition
`Nat.gcd N M < N`, that common divisor is nontrivial for `N`.
-/

namespace P086W01

theorem sqrt_nonunit_precondition_common_divisor_of_one_lt
    (N M : Nat)
    (hgt : 1 < Nat.gcd N M) :
    ∃ d : Nat, 1 < d ∧ d ∣ N ∧ d ∣ M := by
  refine ⟨Nat.gcd N M, hgt, ?_, ?_⟩
  · exact Nat.gcd_dvd_left N M
  · exact Nat.gcd_dvd_right N M

theorem sqrt_nonunit_precondition_nontrivial_divisor_of_one_lt_of_lt
    (N M : Nat)
    (hgt : 1 < Nat.gcd N M)
    (hlt : Nat.gcd N M < N) :
    ∃ d : Nat, 1 < d ∧ d < N ∧ d ∣ N ∧ d ∣ M := by
  refine ⟨Nat.gcd N M, hgt, hlt, ?_, ?_⟩
  · exact Nat.gcd_dvd_left N M
  · exact Nat.gcd_dvd_right N M

end P086W01
