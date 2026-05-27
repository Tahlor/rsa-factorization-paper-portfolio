/-!
P072-W01 finite denominator-free CFRAC aggregate check.

The selected fixture is `w04_compact_repair_32-0_factor_recovery_sample_0`.
The aggregate theorem below uses the product of reconstructed p residues and
the square root of the signed residual product. The reconstructed q residues
are recorded for row provenance, but they are not inputs to the x/y endpoint.
-/

def p072N : Nat := 2386591561

def prodMod (N : Nat) : List Nat -> Nat
  | [] => 1 % N
  | x :: xs => (x * prodMod N xs) % N

def p072SelectedPMod : List Nat :=
  [110358371, 1807440942, 1571741638, 1921637073,
   2096750449, 2096750449, 1575554970, 1266146298]

def p072SelectedQMod : List Nat :=
  [2259, 72827601, 1255681725, 1642003598,
   2262855551, 2262855551, 2164925907, 1545478463]

def p072SelectedResidualMod : List Nat :=
  [74200, p072N - 2537, p072N - 4823, p072N - 7080,
   56448, 56448, p072N - 645, 46800]

def p072SelectedY : Nat := 1811955009

theorem p072_w01_relation_rows_modular :
    List.zipWith (fun p r => (p * p) % p072N == r % p072N)
      p072SelectedPMod p072SelectedResidualMod =
      [true, true, true, true, true, true, true, true] := by
  native_decide

theorem p072_w01_fixture_x_product :
    prodMod p072N p072SelectedPMod = 2162071595 := by
  native_decide

theorem p072_w01_residual_product_is_square :
    prodMod p072N p072SelectedResidualMod =
      (p072SelectedY * p072SelectedY) % p072N := by
  native_decide

theorem p072_w01_denominator_free_aggregate_congruence :
    ((prodMod p072N p072SelectedPMod) * (prodMod p072N p072SelectedPMod)) % p072N =
      (p072SelectedY * p072SelectedY) % p072N := by
  native_decide
