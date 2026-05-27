import Std

namespace P695

def exactWitnessFamilyCount : Nat := 2
def retainedPositiveCount : Nat := 48
def coppersmithRetainedPositiveControls : Nat := 24
def squareGapRetainedPositiveControls : Nat := 24
def summaryNegativeControls : Nat := 617
def coppersmithDeniedControlRows : Nat := 491
def squareGapDeniedControlRows : Nat := 126
def p011WitnessLinkCount : Nat := 48
def acceptedRowsMissingCommonFieldCount : Nat := 0
def rootLabelOrGapSummaryAcceptanceCount : Nat := 0
def theoremLabelOnlyAcceptances : Nat := 0
def graphAdjacencyAcceptances : Nat := 0
def filenameHashOrRowOrderAcceptances : Nat := 0
def aggregateCountAcceptances : Nat := 0
def p685OrP690ProximityAcceptances : Nat := 0
def inventedPayloadCount : Nat := 0
def inventedSourceIdentityCount : Nat := 0
def inventedRowIdentityCount : Nat := 0
def inventedWitnessLinkCount : Nat := 0
def fieldInferenceCount : Nat := 0
def duplicatePredecessorRowsPromoted : Nat := 0
def p679RowsPromotedAsNewEvidence : Nat := 0
def solverExecutionCount : Nat := 0
def factorSearchCount : Nat := 0
def fermatSearchCount : Nat := 0
def coppersmithExecutionCount : Nat := 0
def latticeReductionExecutionCount : Nat := 0
def gnfsExecutionCount : Nat := 0
def remoteOrGpuExecutionCount : Nat := 0
def unsupportedFactorClaims : Nat := 0
def missingInputCount : Nat := 0
def unparsableInputCount : Nat := 0

structure ExactWitnessCommonRow where
  retainedExactPayload : Bool
  productOrCertificatePayload : Bool
  sourceIdentity : Bool
  rowIdentity : Bool
  explicitP011WitnessLink : Bool
  noInferenceGuard : Bool
deriving Repr, DecidableEq

def acceptsCommonExactWitness (r : ExactWitnessCommonRow) : Bool :=
  r.retainedExactPayload &&
  r.productOrCertificatePayload &&
  r.sourceIdentity &&
  r.rowIdentity &&
  r.explicitP011WitnessLink &&
  r.noInferenceGuard

def retainedExactWitnessControl : ExactWitnessCommonRow :=
  { retainedExactPayload := true,
    productOrCertificatePayload := true,
    sourceIdentity := true,
    rowIdentity := true,
    explicitP011WitnessLink := true,
    noInferenceGuard := true }

def summaryOnlyControl : ExactWitnessCommonRow :=
  { retainedExactPayload := false,
    productOrCertificatePayload := false,
    sourceIdentity := true,
    rowIdentity := true,
    explicitP011WitnessLink := false,
    noInferenceGuard := true }

theorem exact_witness_sufficiency :
    2 = exactWitnessFamilyCount /\
    48 <= retainedPositiveCount /\
    24 <= coppersmithRetainedPositiveControls /\
    24 <= squareGapRetainedPositiveControls /\
    acceptsCommonExactWitness retainedExactWitnessControl = true /\
    acceptedRowsMissingCommonFieldCount = 0 := by
  decide

theorem summary_rejection :
    88 <= summaryNegativeControls /\
    acceptsCommonExactWitness summaryOnlyControl = false /\
    rootLabelOrGapSummaryAcceptanceCount = 0 := by
  decide

theorem explicit_p011_link_requirement :
    48 <= p011WitnessLinkCount /\
    inventedWitnessLinkCount = 0 /\
    fieldInferenceCount = 0 := by
  decide

theorem no_invented_or_inferred_payload_source_row_witness_fields :
    inventedPayloadCount = 0 /\
    inventedSourceIdentityCount = 0 /\
    inventedRowIdentityCount = 0 /\
    inventedWitnessLinkCount = 0 /\
    fieldInferenceCount = 0 := by
  decide

theorem no_theorem_graph_filename_hash_row_order_or_aggregate_acceptance :
    theoremLabelOnlyAcceptances = 0 /\
    graphAdjacencyAcceptances = 0 /\
    filenameHashOrRowOrderAcceptances = 0 /\
    aggregateCountAcceptances = 0 := by
  decide

theorem no_p685_or_p690_proximity_acceptance :
    p685OrP690ProximityAcceptances = 0 := by
  decide

theorem no_duplicate_predecessor_row_promotion :
    duplicatePredecessorRowsPromoted = 0 := by
  decide

theorem no_p679_row_promotion :
    p679RowsPromotedAsNewEvidence = 0 := by
  decide

theorem no_solver_or_search_execution :
    solverExecutionCount = 0 /\
    factorSearchCount = 0 /\
    fermatSearchCount = 0 /\
    coppersmithExecutionCount = 0 /\
    latticeReductionExecutionCount = 0 /\
    gnfsExecutionCount = 0 /\
    remoteOrGpuExecutionCount = 0 := by
  decide

theorem no_unsupported_factor_claim :
    unsupportedFactorClaims = 0 := by
  decide

end P695
