import Std

/-!
P076 gcd precondition boundary.

If a public modulus pair has `1 < Nat.gcd N M`, the gcd itself is already a
common divisor of `N` and `M`.  With the side condition `Nat.gcd N M < N`, that
common divisor is nontrivial for `N`.
-/

theorem gcd_common_divisor_of_one_lt
    (N M : Nat)
    (hgt : 1 < Nat.gcd N M) :
    ∃ d : Nat, 1 < d ∧ d ∣ N ∧ d ∣ M := by
  refine ⟨Nat.gcd N M, hgt, ?_, ?_⟩
  · exact Nat.gcd_dvd_left N M
  · exact Nat.gcd_dvd_right N M

theorem gcd_nontrivial_divisor_of_one_lt_of_lt
    (N M : Nat)
    (hgt : 1 < Nat.gcd N M)
    (hlt : Nat.gcd N M < N) :
    ∃ d : Nat, 1 < d ∧ d < N ∧ d ∣ N ∧ d ∣ M := by
  refine ⟨Nat.gcd N M, hgt, hlt, ?_, ?_⟩
  · exact Nat.gcd_dvd_left N M
  · exact Nat.gcd_dvd_right N M
