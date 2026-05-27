inductive Reason where
  | acceptExactDSuppliedPhi
  | acceptExactDLambdaCofactor
  | rejectMissingCofactor
  | rejectPhiLambdaCofactorMismatch
  | rejectDiscriminantNotSquare
  | rejectFactorSideConditionFailure
  deriving DecidableEq, Repr

structure RowPredicate where
  hasPhi : Bool
  hasCofactor : Bool
  phiLambdaCofactor : Bool
  squareCheck : Bool
  parityCheck : Bool
  productCheck : Bool
  factorSideConditionCheck : Bool
  suppliedPhi : Bool
  deriving DecidableEq, Repr

def classify (r : RowPredicate) : Reason :=
  if !r.hasPhi then
    Reason.rejectMissingCofactor
  else if r.hasCofactor && !r.phiLambdaCofactor then
    Reason.rejectPhiLambdaCofactorMismatch
  else if !r.squareCheck || !r.parityCheck then
    Reason.rejectDiscriminantNotSquare
  else if !r.productCheck || !r.factorSideConditionCheck then
    Reason.rejectFactorSideConditionFailure
  else if r.suppliedPhi then
    Reason.acceptExactDSuppliedPhi
  else
    Reason.acceptExactDLambdaCofactor

def p030ValidPhi33 : RowPredicate :=
  { hasPhi := true
    hasCofactor := false
    phiLambdaCofactor := true
    squareCheck := true
    parityCheck := true
    productCheck := true
    factorSideConditionCheck := true
    suppliedPhi := true }

def generatedTrueCofactor001 : RowPredicate :=
  { hasPhi := true
    hasCofactor := true
    phiLambdaCofactor := true
    squareCheck := true
    parityCheck := true
    productCheck := true
    factorSideConditionCheck := true
    suppliedPhi := false }

def generatedBareLambda001 : RowPredicate :=
  { hasPhi := false
    hasCofactor := false
    phiLambdaCofactor := false
    squareCheck := false
    parityCheck := false
    productCheck := false
    factorSideConditionCheck := false
    suppliedPhi := false }

def p088PhiLambdaMismatchControl : RowPredicate :=
  { hasPhi := true
    hasCofactor := true
    phiLambdaCofactor := false
    squareCheck := false
    parityCheck := false
    productCheck := false
    factorSideConditionCheck := false
    suppliedPhi := false }

def generatedNonsquare001 : RowPredicate :=
  { hasPhi := true
    hasCofactor := true
    phiLambdaCofactor := true
    squareCheck := false
    parityCheck := false
    productCheck := false
    factorSideConditionCheck := true
    suppliedPhi := false }

def generatedSideFailure001 : RowPredicate :=
  { hasPhi := true
    hasCofactor := true
    phiLambdaCofactor := true
    squareCheck := true
    parityCheck := true
    productCheck := false
    factorSideConditionCheck := false
    suppliedPhi := false }

example : classify p030ValidPhi33 = Reason.acceptExactDSuppliedPhi := by
  decide

example : classify generatedTrueCofactor001 = Reason.acceptExactDLambdaCofactor := by
  decide

example : classify generatedBareLambda001 = Reason.rejectMissingCofactor := by
  decide

example : classify p088PhiLambdaMismatchControl = Reason.rejectPhiLambdaCofactorMismatch := by
  decide

example : classify generatedNonsquare001 = Reason.rejectDiscriminantNotSquare := by
  decide

example : classify generatedSideFailure001 = Reason.rejectFactorSideConditionFailure := by
  decide
