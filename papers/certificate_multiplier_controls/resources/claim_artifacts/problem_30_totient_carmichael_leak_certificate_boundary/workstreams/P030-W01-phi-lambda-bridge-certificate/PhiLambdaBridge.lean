import Std

/-!
P030-W01 supplied phi/lambda bridge certificate.

This file is standalone. It formalizes only certificate-side arithmetic for a
fixed `N` with explicitly supplied leak fields. It does not assert that public
RSA moduli reveal `phi`, `lambda`, a cofactor, or a discriminant.
-/

namespace P030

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

structure PhiBridgeRow where
  N : Nat
  phi : Nat
  s : Nat
  D : Nat
  g : Nat
  p : Nat
  q : Nat
  hSDef : s = N - phi + 1
  hDDef : D = s * s - 4 * N
  hDNonneg : 4 * N <= s * s
  hOrder : g <= s
  hSquare : g * g = D
  hParityLeft : (s - g) % 2 = 0
  hParityRight : (s + g) % 2 = 0
  hp : p = (s - g) / 2
  hq : q = (s + g) / 2

structure LambdaCofactorBridgeRow where
  N : Nat
  lambda : Nat
  cofactor : Nat
  phi : Nat
  s : Nat
  D : Nat
  g : Nat
  p : Nat
  q : Nat
  hPhiFromLambda : phi = lambda * cofactor
  hSDef : s = N - phi + 1
  hDDef : D = s * s - 4 * N
  hDNonneg : 4 * N <= s * s
  hOrder : g <= s
  hSquare : g * g = D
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

theorem discriminant_sub_to_sum_square (N s D : Nat)
    (hDNonneg : 4 * N <= s * s)
    (hDDef : D = s * s - 4 * N) :
    s * s = D + 4 * N := by
  have h : s * s - 4 * N + 4 * N = s * s :=
    Nat.sub_add_cancel hDNonneg
  rw [← hDDef] at h
  exact h.symm

theorem phi_bridge_exact_d_recovers_product (row : PhiBridgeRow) :
    row.p * row.q = row.N := by
  have hS : row.s * row.s = row.D + 4 * row.N :=
    discriminant_sub_to_sum_square row.N row.s row.D row.hDNonneg row.hDDef
  exact
    exact_d_recovers_product
      { N := row.N
        D := row.D
        g := row.g
        s := row.s
        p := row.p
        q := row.q
        hOrder := row.hOrder
        hD := row.hSquare
        hS := hS
        hParityLeft := row.hParityLeft
        hParityRight := row.hParityRight
        hp := row.hp
        hq := row.hq }

theorem lambda_cofactor_bridge_exact_d_recovers_product
    (row : LambdaCofactorBridgeRow) :
    row.p * row.q = row.N :=
  phi_bridge_exact_d_recovers_product
    { N := row.N
      phi := row.phi
      s := row.s
      D := row.D
      g := row.g
      p := row.p
      q := row.q
      hSDef := row.hSDef
      hDDef := row.hDDef
      hDNonneg := row.hDNonneg
      hOrder := row.hOrder
      hSquare := row.hSquare
      hParityLeft := row.hParityLeft
      hParityRight := row.hParityRight
      hp := row.hp
      hq := row.hq }

example : (PhiBridgeRow.mk
    33 20 14 64 8 3 11
    (by decide) (by decide) (by decide) (by decide) (by decide)
    (by decide) (by decide) (by decide) (by decide)).p *
    (PhiBridgeRow.mk
      33 20 14 64 8 3 11
      (by decide) (by decide) (by decide) (by decide) (by decide)
      (by decide) (by decide) (by decide) (by decide)).q = 33 := by
  exact phi_bridge_exact_d_recovers_product
    { N := 33
      phi := 20
      s := 14
      D := 64
      g := 8
      p := 3
      q := 11
      hSDef := by decide
      hDDef := by decide
      hDNonneg := by decide
      hOrder := by decide
      hSquare := by decide
      hParityLeft := by decide
      hParityRight := by decide
      hp := by decide
      hq := by decide }

example : (LambdaCofactorBridgeRow.mk
    65 12 4 48 18 64 8 5 13
    (by decide) (by decide) (by decide) (by decide) (by decide)
    (by decide) (by decide) (by decide) (by decide) (by decide)).p *
    (LambdaCofactorBridgeRow.mk
      65 12 4 48 18 64 8 5 13
      (by decide) (by decide) (by decide) (by decide) (by decide)
      (by decide) (by decide) (by decide) (by decide) (by decide)).q = 65 := by
  exact lambda_cofactor_bridge_exact_d_recovers_product
    { N := 65
      lambda := 12
      cofactor := 4
      phi := 48
      s := 18
      D := 64
      g := 8
      p := 5
      q := 13
      hPhiFromLambda := by decide
      hSDef := by decide
      hDDef := by decide
      hDNonneg := by decide
      hOrder := by decide
      hSquare := by decide
      hParityLeft := by decide
      hParityRight := by decide
      hp := by decide
      hq := by decide }

end P030
