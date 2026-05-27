import Std

/-!
P025-W01 balanced-gap Fermat offset lower-bound certificate.

This standalone file copies only the finite definitions needed from P009/P013
and proves a distinct gap/balance-to-offset lower bound.  For factors
`q = p + 2*g`, midpoint `A`, ceil-square-root start `s`, balance bound
`A <= B`, and target offset `m`, the theorem
`offset_lower_bound_from_half_gap` proves that `2*B*m <= g*g` is enough to
certify `m <= A - s`.
-/

def fermatA (p q : Nat) : Nat :=
  (p + q) / 2

def IsCeilSqrtWitness (s N : Nat) : Prop :=
  (s = 0 ∨ (s - 1) * (s - 1) < N) ∧ N <= s * s

theorem half_sum_of_explicit_gap (p g : Nat) :
    fermatA p (p + 2 * g) = p + g := by
  unfold fermatA
  omega

theorem square_gap_identity (p g : Nat) :
    (p + g) * (p + g) = p * (p + 2 * g) + g * g := by
  grind

theorem fermat_success_at_explicit_gap
    {p q N A g : Nat}
    (hN : N = p * q)
    (hq : q = p + 2 * g)
    (hA : A = fermatA p q) :
    A * A = N + g * g := by
  subst N
  subst A
  subst q
  simpa [half_sum_of_explicit_gap] using square_gap_identity p g

theorem ceil_sqrt_le_of_sq_ge
    {s N x : Nat}
    (hs : IsCeilSqrtWitness s N)
    (hx : N <= x * x) :
    s <= x := by
  by_cases hle : s <= x
  · exact hle
  have hxs : x < s := Nat.lt_of_not_ge hle
  rcases hs with ⟨hprev, _hupper⟩
  rcases hprev with hs0 | hprev
  · subst s
    omega
  · have hxprev : x <= s - 1 := by
      omega
    have hsq : x * x <= (s - 1) * (s - 1) :=
      Nat.mul_le_mul hxprev hxprev
    omega

theorem square_offset_energy
    {A m : Nat}
    (hmA : m <= A) :
    (A - m) * (A - m) + 2 * A * m = A * A + m * m := by
  apply Int.ofNat.inj
  have hcast : ((A - m : Nat) : Int) = (A : Int) - (m : Int) := by
    omega
  simp [hcast]
  grind

theorem square_after_offset_ge_of_gap_bound
    {N A g m : Nat}
    (hid : A * A = N + g * g)
    (hmA : m <= A)
    (hAgap : 2 * A * m <= g * g) :
    N <= (A - m) * (A - m) := by
  have hN2 : N + 2 * A * m <= A * A := by
    rw [hid]
    omega
  have hAle : A * A <= (A - m) * (A - m) + 2 * A * m := by
    have hquad := square_offset_energy (A := A) (m := m) hmA
    omega
  have hsum :
      N + 2 * A * m <= (A - m) * (A - m) + 2 * A * m :=
    Nat.le_trans hN2 hAle
  omega

theorem offset_lower_bound_from_half_gap
    {p q N A s g B m : Nat}
    (hN : N = p * q)
    (hq : q = p + 2 * g)
    (hA : A = fermatA p q)
    (hs : IsCeilSqrtWitness s N)
    (hmA : m <= A)
    (hAB : A <= B)
    (hcert : 2 * B * m <= g * g) :
    m <= A - s := by
  have hid : A * A = N + g * g :=
    fermat_success_at_explicit_gap hN hq hA
  have hmono : 2 * A * m <= 2 * B * m := by
    have h2 : 2 * A <= 2 * B := Nat.mul_le_mul_left 2 hAB
    exact Nat.mul_le_mul_right m h2
  have hAgap : 2 * A * m <= g * g := Nat.le_trans hmono hcert
  have hoffset_sq : N <= (A - m) * (A - m) :=
    square_after_offset_ge_of_gap_bound hid hmA hAgap
  have hs_le : s <= A - m := ceil_sqrt_le_of_sq_ge hs hoffset_sq
  omega

theorem midpoint_le_of_factor_upper_bound
    {p q A B : Nat}
    (hpq : p <= q)
    (hqB : q <= B)
    (hA : A = fermatA p q) :
    A <= B := by
  subst A
  unfold fermatA
  omega

theorem offset_lower_bound_from_upper_factor_bound
    {p q N A s g B m : Nat}
    (hpq : p <= q)
    (hN : N = p * q)
    (hq : q = p + 2 * g)
    (hA : A = fermatA p q)
    (hs : IsCeilSqrtWitness s N)
    (hmA : m <= A)
    (hqB : q <= B)
    (hcert : 2 * B * m <= g * g) :
    m <= A - s :=
  offset_lower_bound_from_half_gap hN hq hA hs hmA
    (midpoint_le_of_factor_upper_bound hpq hqB hA) hcert
