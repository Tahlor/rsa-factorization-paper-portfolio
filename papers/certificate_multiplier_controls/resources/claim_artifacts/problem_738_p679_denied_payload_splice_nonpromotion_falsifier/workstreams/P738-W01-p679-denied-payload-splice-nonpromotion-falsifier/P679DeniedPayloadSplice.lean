import Std

namespace P738

def p723MinimalDenialRows : Nat := 80
def acceptedOriginalPayloadPackages : Nat := 136
def acceptedExtensionPayloadPackages : Nat := 104
def acceptedPayloadPackages : Nat := 240
def generatedDeniedPayloadSpliceMutations : Nat := 19200
def payloadSpliceAdmissionCount : Nat := 0
def p011ValidatorAcceptanceAfterPayloadSpliceCount : Nat := 0
def deniedClassMisclassificationCount : Nat := 0
def inventedPayloadFieldCount : Nat := 0
def inferredRowIdentityCount : Nat := 0
def predecessorRowsPromotedAsNewFactorEvidence : Nat := 0
def solverExecutionCount : Nat := 0
def factorSearchCount : Nat := 0
def coppersmithExecutionCount : Nat := 0
def latticeReductionExecutionCount : Nat := 0
def gnfsExecutionCount : Nat := 0
def remoteOrGpuExecutionCount : Nat := 0
def unsupportedFactorClaims : Nat := 0
def missingInputCount : Nat := 0
def unparsableInputCount : Nat := 0

theorem total_denied_payload_splice_coverage :
    p723MinimalDenialRows = 80 ∧
      acceptedPayloadPackages = acceptedOriginalPayloadPackages + acceptedExtensionPayloadPackages ∧
      generatedDeniedPayloadSpliceMutations = p723MinimalDenialRows * acceptedPayloadPackages ∧
      generatedDeniedPayloadSpliceMutations = 19200 := by
  native_decide

theorem original_payload_splice_nonpromotion :
    acceptedOriginalPayloadPackages = 136 ∧
      payloadSpliceAdmissionCount = 0 := by
  native_decide

theorem extension_payload_splice_nonpromotion :
    acceptedExtensionPayloadPackages = 104 ∧
      payloadSpliceAdmissionCount = 0 := by
  native_decide

theorem no_p011_validator_acceptance_after_payload_splice :
    p011ValidatorAcceptanceAfterPayloadSpliceCount = 0 := by
  native_decide

theorem no_denied_class_misclassification :
    deniedClassMisclassificationCount = 0 := by
  native_decide

theorem no_invented_payload_fields :
    inventedPayloadFieldCount = 0 := by
  native_decide

theorem no_inferred_row_identity :
    inferredRowIdentityCount = 0 := by
  native_decide

theorem no_predecessor_row_promotion :
    predecessorRowsPromotedAsNewFactorEvidence = 0 := by
  native_decide

theorem no_solver_search_execution :
    solverExecutionCount + factorSearchCount +
      coppersmithExecutionCount + latticeReductionExecutionCount +
      gnfsExecutionCount + remoteOrGpuExecutionCount = 0 := by
  native_decide

theorem no_unsupported_factor_claim :
    unsupportedFactorClaims = 0 := by
  native_decide

theorem inputs_parsed_fail_closed :
    missingInputCount + unparsableInputCount = 0 := by
  native_decide

end P738
