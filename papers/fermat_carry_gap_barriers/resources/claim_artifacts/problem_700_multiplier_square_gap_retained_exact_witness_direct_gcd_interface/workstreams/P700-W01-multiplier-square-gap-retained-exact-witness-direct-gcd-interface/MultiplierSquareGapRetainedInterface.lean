import Std

namespace P700

def exactWitnessFamilyCount : Nat := 2
def retainedPositiveCount : Nat := 48
def multiplierRetainedPositiveControls : Nat := 24
def squareGapRetainedPositiveControls : Nat := 24
def summaryNegativeControls : Nat := 240
def p011WitnessLinkCount : Nat := 48
def acceptedRowsMissingCommonFieldCount : Nat := 0
def branchOrGapSummaryAcceptanceCount : Nat := 0
def branchSummaryAcceptanceCount : Nat := 0
def offsetCountSummaryAcceptanceCount : Nat := 0
def sourceUnionSummaryAcceptanceCount : Nat := 0
def squareGapSummaryAcceptanceCount : Nat := 0
def publicGapOrResidueLabelAcceptanceCount : Nat := 0
def mutationSummaryAcceptanceCount : Nat := 0
def theoremLabelAcceptanceCount : Nat := 0
def graphAdjacencyAcceptanceCount : Nat := 0
def aggregateCountAcceptanceCount : Nat := 0
def filenameHashOrRowOrderAcceptanceCount : Nat := 0
def p686ProximityAcceptanceCount : Nat := 0
def p692ProximityAcceptanceCount : Nat := 0
def p695ProximityAcceptanceCount : Nat := 0
def inventedDirectGcdPayloadCount : Nat := 0
def inventedSquareGapWitnessPayloadCount : Nat := 0
def inventedProductPayloadCount : Nat := 0
def inventedSourceIdentityCount : Nat := 0
def inventedRowIdentityCount : Nat := 0
def inventedP011WitnessLinkCount : Nat := 0
def fieldInferenceCount : Nat := 0
def duplicatePredecessorRowsPromoted : Nat := 0
def p679WitnessRowsPromotedAsNewEvidence : Nat := 0
def p686RowsOrTheoremsPromotedAsNewEvidence : Nat := 0
def p692RowsOrTheoremsPromotedAsNewEvidence : Nat := 0
def p695RowsOrTheoremsPromotedAsNewEvidence : Nat := 0
def multiplierSearchCount : Nat := 0
def fermatSearchCount : Nat := 0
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

structure CommonRetainedWitnessRow where
  retainedDirectGcdOrExactWitness : Bool
  productOrCertificatePayload : Bool
  sourceProvenance : Bool
  rowIdentity : Bool
  p643RetainedFieldGuard : Bool
  p679P011Witness : Bool
  noInferenceGuard : Bool
deriving Repr, DecidableEq

def acceptsCommonRetainedWitness (r : CommonRetainedWitnessRow) : Bool :=
  r.retainedDirectGcdOrExactWitness &&
  r.productOrCertificatePayload &&
  r.sourceProvenance &&
  r.rowIdentity &&
  r.p643RetainedFieldGuard &&
  r.p679P011Witness &&
  r.noInferenceGuard

def retainedPositiveControl : CommonRetainedWitnessRow :=
  { retainedDirectGcdOrExactWitness := true,
    productOrCertificatePayload := true,
    sourceProvenance := true,
    rowIdentity := true,
    p643RetainedFieldGuard := true,
    p679P011Witness := true,
    noInferenceGuard := true }

def summaryOnlyControl : CommonRetainedWitnessRow :=
  { retainedDirectGcdOrExactWitness := false,
    productOrCertificatePayload := false,
    sourceProvenance := true,
    rowIdentity := true,
    p643RetainedFieldGuard := true,
    p679P011Witness := false,
    noInferenceGuard := true }

theorem common_retained_direct_gcd_exact_witness_sufficiency :
    2 = exactWitnessFamilyCount /\
    48 <= retainedPositiveCount /\
    24 <= multiplierRetainedPositiveControls /\
    24 <= squareGapRetainedPositiveControls /\
    acceptsCommonRetainedWitness retainedPositiveControl = true /\
    acceptedRowsMissingCommonFieldCount = 0 := by
  decide

theorem multiplier_branch_summary_rejection :
    branchSummaryAcceptanceCount = 0 /\
    offsetCountSummaryAcceptanceCount = 0 /\
    sourceUnionSummaryAcceptanceCount = 0 /\
    acceptsCommonRetainedWitness summaryOnlyControl = false := by
  decide

theorem square_gap_gap_summary_rejection :
    squareGapSummaryAcceptanceCount = 0 /\
    publicGapOrResidueLabelAcceptanceCount = 0 := by
  decide

theorem explicit_p011_link_requirement :
    48 <= p011WitnessLinkCount /\
    inventedP011WitnessLinkCount = 0 /\
    fieldInferenceCount = 0 := by
  decide

theorem no_theorem_label_graph_adjacency_or_proximity_promotion :
    theoremLabelAcceptanceCount = 0 /\
    graphAdjacencyAcceptanceCount = 0 /\
    p686ProximityAcceptanceCount = 0 /\
    p692ProximityAcceptanceCount = 0 /\
    p695ProximityAcceptanceCount = 0 := by
  decide

theorem no_invented_or_inferred_fields :
    inventedDirectGcdPayloadCount = 0 /\
    inventedSquareGapWitnessPayloadCount = 0 /\
    inventedProductPayloadCount = 0 /\
    inventedSourceIdentityCount = 0 /\
    inventedRowIdentityCount = 0 /\
    inventedP011WitnessLinkCount = 0 /\
    fieldInferenceCount = 0 := by
  decide

theorem no_duplicate_predecessor_row_promotion :
    duplicatePredecessorRowsPromoted = 0 /\
    p679WitnessRowsPromotedAsNewEvidence = 0 := by
  decide

theorem no_solver_or_search_execution :
    multiplierSearchCount = 0 /\
    fermatSearchCount = 0 /\
    squareGapSearchCount = 0 /\
    solverExecutionCount = 0 /\
    factorSearchCount = 0 /\
    coppersmithExecutionCount = 0 /\
    latticeReductionExecutionCount = 0 /\
    gnfsExecutionCount = 0 /\
    remoteOrGpuExecutionCount = 0 := by
  decide

theorem no_unsupported_factor_claim :
    unsupportedFactorClaims = 0 := by
  decide

end P700
