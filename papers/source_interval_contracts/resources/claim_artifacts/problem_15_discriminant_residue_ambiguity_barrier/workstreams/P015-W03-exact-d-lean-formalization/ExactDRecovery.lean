import Std

/-!
P015-W03 exact-discriminant recovery certificate.

This file is intentionally standalone.  It formalizes only the arithmetic used
by the P015-W02 exact-D theorem target for fixed `N` with explicit certificate
side hypotheses.  It does not state that ordinary RSA moduli reveal `D`.
-/

namespace P015

structure ExactDRecoveryRow where
  N : Nat
  D : Nat
  g : Nat
  s : Nat
  p : Nat
  q : Nat
  hOrder : g <= s
  hD : g * g = D
  hS : s * s = D + 4 * N
  hParityLeft : (s - g) % 2 = 0
  hParityRight : (s + g) % 2 = 0
  hp : p = (s - g) / 2
  hq : q = (s + g) / 2

theorem double_div_of_mod_eq_zero (x p : Nat) (hMod : x % 2 = 0)
    (hp : p = x / 2) : x = 2 * p := by
  have h := Nat.div_add_mod x 2
  rw [hMod, Nat.add_zero] at h
  rw [hp]
  exact h.symm

theorem nat_square_difference_factor (s g : Nat) :
    (s + g) * (s - g) = s * s - g * g := by
  calc
    (s + g) * (s - g) = (s + g) * s - (s + g) * g := by
      rw [Nat.mul_sub_left_distrib]
    _ = (s * s + s * g) - (s * g + g * g) := by
      simp [Nat.left_distrib, Nat.mul_comm]
    _ = (s * s + s * g) - (g * g + s * g) := by
      rw [Nat.add_comm (s * g) (g * g)]
    _ = s * s - g * g := by
      rw [Nat.add_sub_add_right]

theorem exact_d_factor_identity (N D s g : Nat) (_hOrder : g <= s)
    (hD : g * g = D) (hS : s * s = D + 4 * N) :
    4 * N = (s + g) * (s - g) := by
  have hDiff : s * s - g * g = 4 * N := by
    rw [hS, hD]
    simp
  exact (nat_square_difference_factor s g).trans hDiff |>.symm

theorem product_from_factor_identity_and_halves (N s g p q : Nat)
    (hFactor : 4 * N = (s + g) * (s - g))
    (hParityLeft : (s - g) % 2 = 0)
    (hParityRight : (s + g) % 2 = 0)
    (hp : p = (s - g) / 2)
    (hq : q = (s + g) / 2) :
    p * q = N := by
  have hLeft : s - g = 2 * p :=
    double_div_of_mod_eq_zero (s - g) p hParityLeft hp
  have hRight : s + g = 2 * q :=
    double_div_of_mod_eq_zero (s + g) q hParityRight hq
  have h4 : 4 * N = 4 * (p * q) := by
    calc
      4 * N = (s + g) * (s - g) := hFactor
      _ = (2 * q) * (2 * p) := by
        rw [hRight, hLeft]
      _ = 4 * (p * q) := by
        simp [Nat.mul_assoc, Nat.mul_comm, Nat.mul_left_comm]
  have hN : N = p * q := Nat.mul_left_cancel (by decide : 0 < 4) h4
  exact hN.symm

theorem exact_d_recovers_product (row : ExactDRecoveryRow) :
    row.p * row.q = row.N :=
  product_from_factor_identity_and_halves row.N row.s row.g row.p row.q
    (exact_d_factor_identity row.N row.D row.s row.g row.hOrder row.hD row.hS)
    row.hParityLeft row.hParityRight row.hp row.hq

end P015
