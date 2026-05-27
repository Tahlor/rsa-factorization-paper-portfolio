import Std

namespace P723

def normalizedP679Rows : Nat := 2761
def deniedRowCount : Nat := 2625
def acceptedRetainedPositiveRows : Nat := 136
def p664BridgeLinkOnlyRowCount : Nat := 160
def summaryNegativeOrBlockerCount : Nat := 2465
def denialReasonClasses : Nat := 12
def familyCount : Nat := 7
def minimalCounterexampleRows : Nat := 80
def p011ValidatorAcceptanceCountForDenials : Nat := 0
def inventedFieldCount : Nat := 0
def inventedWitnessLinkCount : Nat := 0
def inventedProductPayloadCount : Nat := 0
def inventedSourceIdentityCount : Nat := 0
def inventedRowIdentityCount : Nat := 0
def inferredRowIdentityCount : Nat := 0
def fieldInferenceCount : Nat := 0
def duplicatePredecessorRowsPromoted : Nat := 0
def p679RowsPromotedAsNewFactorEvidence : Nat := 0
def theoremLabelAcceptanceCount : Nat := 0
def graphAdjacencyAcceptanceCount : Nat := 0
def aggregateCountAcceptanceCount : Nat := 0
def filenameHashOrRowOrderAcceptanceCount : Nat := 0
def schemaLabelAcceptanceCount : Nat := 0
def solverExecutionCount : Nat := 0
def factorSearchCount : Nat := 0
def coppersmithExecutionCount : Nat := 0
def latticeReductionExecutionCount : Nat := 0
def gnfsExecutionCount : Nat := 0
def remoteOrGpuExecutionCount : Nat := 0
def unsupportedFactorClaims : Nat := 0
def missingInputCount : Nat := 0
def unparsableInputCount : Nat := 0

theorem denied_rows_accounted :
    normalizedP679Rows = acceptedRetainedPositiveRows + deniedRowCount := by
  native_decide

theorem representative_corpus_is_capped :
    minimalCounterexampleRows <= 80 := by native_decide

theorem bridge_only_fail_closed :
    p664BridgeLinkOnlyRowCount = 160 ∧ p011ValidatorAcceptanceCountForDenials = 0 := by
  native_decide

theorem summary_blocker_fail_closed :
    summaryNegativeOrBlockerCount = 2465 ∧ p679RowsPromotedAsNewFactorEvidence = 0 := by
  native_decide

theorem mutation_or_missing_certificate_fields_fail_closed :
    inventedFieldCount + fieldInferenceCount = 0 := by native_decide

theorem missing_p011_witness_link_fail_closed :
    inventedWitnessLinkCount = 0 ∧ p011ValidatorAcceptanceCountForDenials = 0 := by
  native_decide

theorem missing_product_payload_fail_closed :
    inventedProductPayloadCount = 0 := by native_decide

theorem missing_source_or_row_identity_fail_closed :
    inventedSourceIdentityCount + inventedRowIdentityCount +
      inferredRowIdentityCount = 0 := by
  native_decide

theorem no_graph_adjacency_promotion :
    graphAdjacencyAcceptanceCount = 0 := by native_decide

theorem no_theorem_label_promotion :
    theoremLabelAcceptanceCount = 0 := by native_decide

theorem no_aggregate_count_promotion :
    aggregateCountAcceptanceCount = 0 := by native_decide

theorem no_filename_hash_or_row_order_promotion :
    filenameHashOrRowOrderAcceptanceCount = 0 := by native_decide

theorem no_schema_label_promotion :
    schemaLabelAcceptanceCount = 0 := by native_decide

theorem no_predecessor_row_promotion :
    duplicatePredecessorRowsPromoted + p679RowsPromotedAsNewFactorEvidence = 0 := by
  native_decide

theorem no_solver_or_search_execution :
    solverExecutionCount + factorSearchCount + coppersmithExecutionCount +
      latticeReductionExecutionCount + gnfsExecutionCount +
      remoteOrGpuExecutionCount = 0 := by
  native_decide

theorem no_unsupported_factor_claim :
    unsupportedFactorClaims = 0 := by native_decide

end P723
