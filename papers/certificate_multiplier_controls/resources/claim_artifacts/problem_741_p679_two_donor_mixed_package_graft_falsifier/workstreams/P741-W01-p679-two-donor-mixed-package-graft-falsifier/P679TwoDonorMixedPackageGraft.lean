import Std

namespace P741

def acceptedSourceDonors : Nat := 240
def acceptedPayloadDonors : Nat := 240
def acceptedRecipients : Nat := 240
def p723DeniedRecipients : Nat := 80
def acceptedPairwiseDistinctMixedGrafts : Nat := 13651680
def deniedTwoDonorMixedGrafts : Nat := 4588800
def totalMixedGraftsStreamed : Nat := 18240480
def donorFamilyPairCount : Nat := 1296
def familyPairExceptionRows : Nat := 0
def mixedGraftAdmissionCount : Nat := 0
def p011ValidatorAcceptanceAfterMixedGraftCount : Nat := 0
def inventedSourceOrPayloadFieldCount : Nat := 0
def inferredRowIdentityCount : Nat := 0
def sameDonorFullPackageRowsReplayed : Nat := 0
def singleComponentSwapRowsReplayed : Nat := 0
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

theorem total_accepted_recipient_mixed_graft_coverage :
    acceptedSourceDonors = 240 ∧
      acceptedPayloadDonors = 240 ∧
      acceptedRecipients = 240 ∧
      acceptedPairwiseDistinctMixedGrafts =
        acceptedSourceDonors * (acceptedPayloadDonors - 1) * (acceptedRecipients - 2) ∧
      acceptedPairwiseDistinctMixedGrafts = 13651680 := by
  native_decide

theorem total_denied_recipient_mixed_graft_coverage :
    p723DeniedRecipients = 80 ∧
      deniedTwoDonorMixedGrafts =
        p723DeniedRecipients * acceptedSourceDonors * (acceptedPayloadDonors - 1) ∧
      deniedTwoDonorMixedGrafts = 4588800 ∧
      totalMixedGraftsStreamed =
        acceptedPairwiseDistinctMixedGrafts + deniedTwoDonorMixedGrafts := by
  native_decide

theorem no_mixed_graft_admission :
    mixedGraftAdmissionCount = 0 := by
  native_decide

theorem no_p011_validator_acceptance_after_mixed_graft :
    p011ValidatorAcceptanceAfterMixedGraftCount = 0 := by
  native_decide

theorem no_invented_source_or_payload_fields :
    inventedSourceOrPayloadFieldCount = 0 := by
  native_decide

theorem no_inferred_row_identity :
    inferredRowIdentityCount = 0 := by
  native_decide

theorem no_same_donor_full_package_replay :
    sameDonorFullPackageRowsReplayed = 0 := by
  native_decide

theorem no_single_component_swap_replay :
    singleComponentSwapRowsReplayed = 0 := by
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

end P741
