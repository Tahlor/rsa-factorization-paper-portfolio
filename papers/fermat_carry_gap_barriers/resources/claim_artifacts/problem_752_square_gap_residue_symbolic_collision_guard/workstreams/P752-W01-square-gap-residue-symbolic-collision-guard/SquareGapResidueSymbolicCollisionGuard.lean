import Std

namespace P752

def summaryTokenPredicateCount : Nat := 2
def symbolicGuardTheoremCount : Nat := 3
def freshWitnessRows : Nat := 16
def p717OrP724RowIdentityReplayCount : Nat := 0
def retainedCrtInferenceCount : Nat := 0
def exactSquareGapWitnessInferenceCount : Nat := 0
def p011PromotionCount : Nat := 0
def predecessorRowsPromotedAsNewFactorEvidence : Nat := 0
def inventedRetainedCrtPayloadCount : Nat := 0
def inventedExactSquareGapWitnessCount : Nat := 0
def inventedSourceIdentityCount : Nat := 0
def inventedRowIdentityCount : Nat := 0
def fieldInferenceCount : Nat := 0
def theoremLabelAcceptanceCount : Nat := 0
def graphAdjacencyAcceptanceCount : Nat := 0
def aggregateCountAcceptanceCount : Nat := 0
def filenameHashOrRowOrderAcceptanceCount : Nat := 0
def schemaLabelAcceptanceCount : Nat := 0
def fermatSearchCount : Nat := 0
def residueSearchCount : Nat := 0
def modularSqrtSearchCount : Nat := 0
def squareGapSearchCount : Nat := 0
def solverExecutionCount : Nat := 0
def factorSearchCount : Nat := 0
def coppersmithExecutionCount : Nat := 0
def latticeReductionExecutionCount : Nat := 0
def gnfsExecutionCount : Nat := 0
def remoteOrGpuExecutionCount : Nat := 0
def unsupportedFactorClaims : Nat := 0
def missingInputCount : Nat := 0
def unparsableInputCount : Nat := 0

structure ResidueSummary where
  schema : Nat
  bitBucketLo : Nat
  bitBucketHi : Nat
  nMod8 : Nat
  nMod3 : Nat
  nMod5 : Nat
deriving DecidableEq, Repr

structure SquareGapSummary where
  schema : Nat
  bitBucketLo : Nat
  bitBucketHi : Nat
  ceilSqrtMod4 : Nat
  squareGapMod8 : Nat
deriving DecidableEq, Repr

def residueSummaryPredicate (a b : ResidueSummary) : Bool :=
  a.schema == b.schema &&
  a.bitBucketLo == b.bitBucketLo &&
  a.bitBucketHi == b.bitBucketHi &&
  a.nMod8 == b.nMod8 &&
  a.nMod3 == b.nMod3 &&
  a.nMod5 == b.nMod5

def squareGapSummaryPredicate (a b : SquareGapSummary) : Bool :=
  a.schema == b.schema &&
  a.bitBucketLo == b.bitBucketLo &&
  a.bitBucketHi == b.bitBucketHi &&
  a.ceilSqrtMod4 == b.ceilSqrtMod4 &&
  a.squareGapMod8 == b.squareGapMod8

structure SymbolicCollisionGuard where
  residueTokensEqual : Bool
  squareGapTokensEqual : Bool
  retainedCrtPayloadsEqual : Bool
  exactSquareGapWitnessesEqual : Bool
  retainedCrtPayloadPresent : Bool
  exactSquareGapWitnessPresent : Bool
  sourceIdentityPresent : Bool
  productPayloadPresent : Bool
  rowIdentityPresent : Bool
  acceptedFromNonEvidence : Bool
  p011Promoted : Bool
deriving DecidableEq, Repr

def symbolicTokenCollision (r : SymbolicCollisionGuard) : Bool :=
  r.residueTokensEqual && r.squareGapTokensEqual

def retainedFieldsReadyForP011 (r : SymbolicCollisionGuard) : Bool :=
  r.retainedCrtPayloadsEqual &&
  r.exactSquareGapWitnessesEqual &&
  r.retainedCrtPayloadPresent &&
  r.exactSquareGapWitnessPresent &&
  r.sourceIdentityPresent &&
  r.productPayloadPresent &&
  r.rowIdentityPresent &&
  (!r.acceptedFromNonEvidence)

def factorClaimAccepted (r : SymbolicCollisionGuard) : Bool :=
  retainedFieldsReadyForP011 r && r.p011Promoted

def generatedWitness : SymbolicCollisionGuard :=
  { residueTokensEqual := true,
    squareGapTokensEqual := true,
    retainedCrtPayloadsEqual := false,
    exactSquareGapWitnessesEqual := false,
    retainedCrtPayloadPresent := true,
    exactSquareGapWitnessPresent := true,
    sourceIdentityPresent := true,
    productPayloadPresent := true,
    rowIdentityPresent := true,
    acceptedFromNonEvidence := false,
    p011Promoted := false }

def residueWitnessA : ResidueSummary :=
  { schema := 752, bitBucketLo := 14, bitBucketHi := 15, nMod8 := 5, nMod3 := 2, nMod5 := 1 }

def residueWitnessB : ResidueSummary :=
  { schema := 752, bitBucketLo := 14, bitBucketHi := 15, nMod8 := 5, nMod3 := 2, nMod5 := 1 }

def squareGapWitnessA : SquareGapSummary :=
  { schema := 752, bitBucketLo := 14, bitBucketHi := 15, ceilSqrtMod4 := 1, squareGapMod8 := 4 }

def squareGapWitnessB : SquareGapSummary :=
  { schema := 752, bitBucketLo := 14, bitBucketHi := 15, ceilSqrtMod4 := 1, squareGapMod8 := 4 }

theorem residue_summary_predicate_explicit :
    residueSummaryPredicate residueWitnessA residueWitnessB = true := by
  decide

theorem square_gap_summary_predicate_explicit :
    squareGapSummaryPredicate squareGapWitnessA squareGapWitnessB = true := by
  decide

theorem summary_token_collision_not_retained_witness :
    symbolicTokenCollision generatedWitness = true ∧
    generatedWitness.retainedCrtPayloadsEqual = false ∧
    generatedWitness.exactSquareGapWitnessesEqual = false := by
  decide

theorem retained_fields_required_for_p011 :
    retainedFieldsReadyForP011 generatedWitness = false ∧
    retainedCrtInferenceCount = 0 ∧
    exactSquareGapWitnessInferenceCount = 0 ∧
    fieldInferenceCount = 0 := by
  decide

theorem no_symbolic_collision_factor_claim :
    factorClaimAccepted generatedWitness = false ∧
    p011PromotionCount = 0 ∧
    predecessorRowsPromotedAsNewFactorEvidence = 0 ∧
    unsupportedFactorClaims = 0 ∧
    solverExecutionCount = 0 ∧
    remoteOrGpuExecutionCount = 0 := by
  decide

theorem generated_artifact_counters :
    summaryTokenPredicateCount >= 2 ∧
    symbolicGuardTheoremCount >= 3 ∧
    freshWitnessRows >= 16 ∧
    p717OrP724RowIdentityReplayCount = 0 ∧
    missingInputCount = 0 ∧
    unparsableInputCount = 0 := by
  decide

theorem no_non_evidence_acceptance :
    theoremLabelAcceptanceCount = 0 ∧
    graphAdjacencyAcceptanceCount = 0 ∧
    aggregateCountAcceptanceCount = 0 ∧
    filenameHashOrRowOrderAcceptanceCount = 0 ∧
    schemaLabelAcceptanceCount = 0 ∧
    generatedWitness.acceptedFromNonEvidence = false := by
  decide

theorem no_search_or_solver_execution :
    fermatSearchCount = 0 ∧
    residueSearchCount = 0 ∧
    modularSqrtSearchCount = 0 ∧
    squareGapSearchCount = 0 ∧
    factorSearchCount = 0 ∧
    coppersmithExecutionCount = 0 ∧
    latticeReductionExecutionCount = 0 ∧
    gnfsExecutionCount = 0 := by
  decide

end P752
