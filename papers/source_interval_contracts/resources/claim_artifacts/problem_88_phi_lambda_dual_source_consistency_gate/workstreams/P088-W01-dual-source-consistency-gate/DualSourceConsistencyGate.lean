import Std

/-!
P088-W01 finite supplied phi/lambda/cofactor consistency gate.

This standalone file checks only concrete toy records with explicitly supplied
source fields.  It does not infer phi, lambda, a cofactor, or factors from a
public modulus.
-/

namespace P088

inductive ReasonCode where
  | accepted_dual_source_consistent
  | reject_missing_cofactor
  | reject_phi_lambda_cofactor_mismatch
  | reject_discriminant_not_square
  | reject_factor_side_condition_mismatch
deriving DecidableEq, Repr

def finiteSquareCheck (D : Nat) : Bool :=
  (List.range (D + 1)).any (fun g => g * g == D)

structure DualSourceRow where
  N : Nat
  phi : Nat
  lambda : Nat
  cofactor : Nat
  hasPhi : Bool
  hasLambda : Bool
  hasCofactor : Bool
  suppliedS : Nat
  suppliedD : Nat
  g : Nat
  p : Nat
  q : Nat
  hasSideFactors : Bool
  sideP : Nat
  sideQ : Nat

def exactDChecks (row : DualSourceRow) : Bool :=
  (row.suppliedS == row.N - row.phi + 1) &&
  (row.suppliedD == row.suppliedS * row.suppliedS - 4 * row.N) &&
  finiteSquareCheck row.suppliedD &&
  (row.g * row.g == row.suppliedD) &&
  ((row.suppliedS - row.g) % 2 == 0) &&
  ((row.suppliedS + row.g) % 2 == 0) &&
  (row.p == (row.suppliedS - row.g) / 2) &&
  (row.q == (row.suppliedS + row.g) / 2) &&
  (row.p * row.q == row.N)

def sideConditionChecks (row : DualSourceRow) : Bool :=
  (!row.hasSideFactors) || ((row.sideP == row.p) && (row.sideQ == row.q))

def dualSourceReason (row : DualSourceRow) : ReasonCode :=
  if !(row.hasPhi && row.hasLambda && row.hasCofactor) then
    ReasonCode.reject_missing_cofactor
  else if row.phi != row.lambda * row.cofactor then
    ReasonCode.reject_phi_lambda_cofactor_mismatch
  else if !exactDChecks row then
    ReasonCode.reject_discriminant_not_square
  else if !sideConditionChecks row then
    ReasonCode.reject_factor_side_condition_mismatch
  else
    ReasonCode.accepted_dual_source_consistent

def p030ValidLambdaCofactor65 : DualSourceRow :=
  { N := 65
    phi := 48
    lambda := 12
    cofactor := 4
    hasPhi := true
    hasLambda := true
    hasCofactor := true
    suppliedS := 18
    suppliedD := 64
    g := 8
    p := 5
    q := 13
    hasSideFactors := true
    sideP := 5
    sideQ := 13 }

def p045BareLambdaMissingCofactor : DualSourceRow :=
  { N := 15
    phi := 0
    lambda := 4
    cofactor := 0
    hasPhi := false
    hasLambda := true
    hasCofactor := false
    suppliedS := 0
    suppliedD := 0
    g := 0
    p := 0
    q := 0
    hasSideFactors := false
    sideP := 0
    sideQ := 0 }

def p045TruePhiSmallDivisorMismatch : DualSourceRow :=
  { N := 15
    phi := 8
    lambda := 4
    cofactor := 1
    hasPhi := true
    hasLambda := true
    hasCofactor := true
    suppliedS := 12
    suppliedD := 84
    g := 0
    p := 0
    q := 0
    hasSideFactors := false
    sideP := 0
    sideQ := 0 }

def p074Generated001SmallDivisor : DualSourceRow :=
  { N := 15
    phi := 4
    lambda := 4
    cofactor := 1
    hasPhi := true
    hasLambda := true
    hasCofactor := true
    suppliedS := 12
    suppliedD := 84
    g := 0
    p := 0
    q := 0
    hasSideFactors := false
    sideP := 0
    sideQ := 0 }

def p045ProductSideConditionFailure : DualSourceRow :=
  { N := 15
    phi := 8
    lambda := 4
    cofactor := 2
    hasPhi := true
    hasLambda := true
    hasCofactor := true
    suppliedS := 8
    suppliedD := 4
    g := 2
    p := 3
    q := 5
    hasSideFactors := true
    sideP := 3
    sideQ := 7 }

theorem p030_valid_lambda_cofactor_65_accepts :
    dualSourceReason p030ValidLambdaCofactor65 =
      ReasonCode.accepted_dual_source_consistent := by
  decide

theorem p045_bare_lambda_rejects_missing_cofactor :
    dualSourceReason p045BareLambdaMissingCofactor =
      ReasonCode.reject_missing_cofactor := by
  decide

theorem p045_true_phi_small_divisor_rejects_mismatch :
    dualSourceReason p045TruePhiSmallDivisorMismatch =
      ReasonCode.reject_phi_lambda_cofactor_mismatch := by
  decide

theorem p074_generated_001_small_divisor_rejects_discriminant :
    dualSourceReason p074Generated001SmallDivisor =
      ReasonCode.reject_discriminant_not_square := by
  decide

theorem p045_product_side_condition_rejects_side_mismatch :
    dualSourceReason p045ProductSideConditionFailure =
      ReasonCode.reject_factor_side_condition_mismatch := by
  decide

end P088
