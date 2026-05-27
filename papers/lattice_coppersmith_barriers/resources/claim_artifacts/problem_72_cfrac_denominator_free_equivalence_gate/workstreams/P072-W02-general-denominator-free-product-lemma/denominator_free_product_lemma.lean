/-!
P072-W02 reusable denominator-free product lemma.

The theorem is intentionally only about supplied modular row facts. It does
not formalize continued-fraction recurrence identities or relation generation.
-/

def prodMod (N : Nat) : List Nat -> Nat
  | [] => 1 % N
  | x :: xs => (x * prodMod N xs) % N

def rowSquareCongruent (N : Nat) : List Nat -> List Nat -> Prop
  | [], [] => True
  | p :: ps, r :: rs => (p * p) % N = r % N ∧ rowSquareCongruent N ps rs
  | _, _ => False

theorem p072_w02_prodMod_mod (N : Nat) (xs : List Nat) :
    prodMod N xs % N = prodMod N xs := by
  cases xs with
  | nil => simp [prodMod]
  | cons x xs => simp [prodMod]

theorem p072_w02_mod_square_mul {N p r tail tailr : Nat}
    (hrow : (p * p) % N = r % N)
    (htail : (tail * tail) % N = tailr)
    (htailr : tailr % N = tailr) :
    (((p * tail) % N) * ((p * tail) % N)) % N = (r * tailr) % N := by
  calc
    (((p * tail) % N) * ((p * tail) % N)) % N =
        ((p * tail) * ((p * tail) % N)) % N := by
      rw [Nat.mod_mul_mod]
    _ = (((p * tail) % N) * (p * tail)) % N := by
      rw [Nat.mul_comm]
    _ = ((p * tail) * (p * tail)) % N := by
      rw [Nat.mod_mul_mod]
    _ = ((p * p) * (tail * tail)) % N := by
      rw [show p * tail * (p * tail) = (p * p) * (tail * tail) by ac_rfl]
    _ = (((p * p) % N) * ((tail * tail) % N)) % N := by
      rw [Nat.mul_mod]
    _ = ((r % N) * tailr) % N := by
      rw [hrow, htail]
    _ = ((r % N) * (tailr % N)) % N := by
      rw [htailr]
    _ = (r * tailr) % N := by
      rw [← Nat.mul_mod]

theorem p072_w02_prodMod_square_eq_prodMod_of_rows (N : Nat) :
    ∀ (ps rs : List Nat), rowSquareCongruent N ps rs ->
      ((prodMod N ps) * (prodMod N ps)) % N = prodMod N rs := by
  intro ps
  induction ps with
  | nil =>
      intro rs h
      cases rs with
      | nil => simp [prodMod]
      | cons r rs => simp [rowSquareCongruent] at h
  | cons p ps ih =>
      intro rs h
      cases rs with
      | nil => simp [rowSquareCongruent] at h
      | cons r rs =>
          have hrow : (p * p) % N = r % N := h.left
          have htail :
              ((prodMod N ps) * (prodMod N ps)) % N = prodMod N rs :=
            ih rs h.right
          change
            (((p * prodMod N ps) % N) * ((p * prodMod N ps) % N)) % N =
              (r * prodMod N rs) % N
          exact
            p072_w02_mod_square_mul
              (N := N) (p := p) (r := r) (tail := prodMod N ps)
              (tailr := prodMod N rs)
              hrow htail (p072_w02_prodMod_mod N rs)

theorem p072_w02_square_root_bridge (N : Nat) (ps rs : List Nat) (y : Nat)
    (hrows : rowSquareCongruent N ps rs)
    (hy : prodMod N rs = (y * y) % N) :
    ((prodMod N ps) * (prodMod N ps)) % N = (y * y) % N := by
  rw [p072_w02_prodMod_square_eq_prodMod_of_rows N ps rs hrows, hy]

/-!
Finite instantiation on the W01 accepted fixture. This recovers the W01
denominator-free aggregate endpoint from the reusable product lemma and the
checked supplied square-root fact.
-/

def p072N : Nat := 2386591561

def p072SelectedPMod : List Nat :=
  [110358371, 1807440942, 1571741638, 1921637073,
   2096750449, 2096750449, 1575554970, 1266146298]

def p072SelectedResidualMod : List Nat :=
  [74200, p072N - 2537, p072N - 4823, p072N - 7080,
   56448, 56448, p072N - 645, 46800]

def p072SelectedY : Nat := 1811955009

theorem p072_w02_w01_rows_congruent :
    rowSquareCongruent p072N p072SelectedPMod p072SelectedResidualMod := by
  simp [rowSquareCongruent, p072SelectedPMod, p072SelectedResidualMod, p072N]

theorem p072_w02_w01_residual_product_is_square :
    prodMod p072N p072SelectedResidualMod =
      (p072SelectedY * p072SelectedY) % p072N := by
  native_decide

theorem p072_w02_recovers_w01_denominator_free_aggregate_congruence :
    ((prodMod p072N p072SelectedPMod) * (prodMod p072N p072SelectedPMod)) %
        p072N =
      (p072SelectedY * p072SelectedY) % p072N := by
  exact
    p072_w02_square_root_bridge
      p072N p072SelectedPMod p072SelectedResidualMod p072SelectedY
      p072_w02_w01_rows_congruent
      p072_w02_w01_residual_product_is_square
