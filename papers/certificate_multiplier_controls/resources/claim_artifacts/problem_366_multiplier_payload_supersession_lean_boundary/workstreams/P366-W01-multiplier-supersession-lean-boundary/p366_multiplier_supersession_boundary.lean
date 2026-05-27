import Std

namespace P366

inductive GapStatus where
  | fully_superseded
  | p241_mapping_gap
  | p254_verifier_gap
  | certificate_coverage_gap
  | source_path_gap
  | out_of_scope_for_p300
  deriving DecidableEq, Repr

inductive RowClass where
  | p219_mutation_family
  | p224_retained_positive_control
  | p224_denied_bookkeeping
  | p227_summary_row
  deriving DecidableEq, Repr

inductive EvidenceKind where
  | endpoint_payload_present
  | direct_divisibility
  | exact_square_endpoint
  | certificate_retained
  | transfer_only
  | payload_deleted
  | source_policy_only
  | unsupported_multiplier_claim
  | malformed_or_drifted
  | private_seeded_only
  | unjoined_fail_closed
  | no_endpoint_payload
  deriving DecidableEq, Repr

def hasRetainedEndpointSupport : EvidenceKind -> Bool
  | EvidenceKind.endpoint_payload_present => true
  | EvidenceKind.direct_divisibility => true
  | EvidenceKind.exact_square_endpoint => true
  | EvidenceKind.certificate_retained => true
  | _ => false

def endpointSupportedByP300Boundary
    (status : GapStatus) (evidence : EvidenceKind) : Bool :=
  match status with
  | GapStatus.out_of_scope_for_p300 => hasRetainedEndpointSupport evidence
  | _ => false

def promotedAsFactorEvidence
    (rowClass : RowClass) (status : GapStatus) (evidence : EvidenceKind) :
    Bool :=
  match rowClass with
  | RowClass.p224_retained_positive_control => false
  | RowClass.p227_summary_row => false
  | _ => endpointSupportedByP300Boundary status evidence

theorem fully_superseded_without_retained_support_denied
    (evidence : EvidenceKind)
    (_h : hasRetainedEndpointSupport evidence = false) :
    endpointSupportedByP300Boundary GapStatus.fully_superseded evidence =
      false := by
  rfl

theorem transfer_only_denial_example :
    endpointSupportedByP300Boundary
      GapStatus.fully_superseded EvidenceKind.transfer_only = false := by
  rfl

theorem payload_deleted_denial_example :
    endpointSupportedByP300Boundary
      GapStatus.fully_superseded EvidenceKind.payload_deleted = false := by
  rfl

theorem source_policy_only_denial_example :
    endpointSupportedByP300Boundary
      GapStatus.fully_superseded EvidenceKind.source_policy_only = false := by
  rfl

theorem unsupported_multiplier_claim_denial_example :
    endpointSupportedByP300Boundary
      GapStatus.fully_superseded EvidenceKind.unsupported_multiplier_claim =
        false := by
  rfl

theorem p219_mutation_family_not_promoted_without_retained_support
    (evidence : EvidenceKind)
    (h : hasRetainedEndpointSupport evidence = false) :
    promotedAsFactorEvidence
      RowClass.p219_mutation_family GapStatus.fully_superseded evidence =
        false := by
  exact fully_superseded_without_retained_support_denied evidence h

theorem p224_denied_bookkeeping_not_promoted
    (evidence : EvidenceKind)
    (h : hasRetainedEndpointSupport evidence = false) :
    promotedAsFactorEvidence
      RowClass.p224_denied_bookkeeping GapStatus.fully_superseded evidence =
        false := by
  exact fully_superseded_without_retained_support_denied evidence h

theorem retained_positive_control_not_new_factor_evidence
    (status : GapStatus) (evidence : EvidenceKind) :
    promotedAsFactorEvidence
      RowClass.p224_retained_positive_control status evidence = false := by
  rfl

theorem out_of_scope_summary_not_new_factor_evidence
    (status : GapStatus) (evidence : EvidenceKind) :
    promotedAsFactorEvidence RowClass.p227_summary_row status evidence =
      false := by
  rfl

theorem transfer_only_not_promoted_as_factor_evidence :
    promotedAsFactorEvidence
      RowClass.p224_denied_bookkeeping
      GapStatus.fully_superseded
      EvidenceKind.transfer_only = false := by
  rfl

theorem payload_deleted_not_promoted_as_factor_evidence :
    promotedAsFactorEvidence
      RowClass.p224_denied_bookkeeping
      GapStatus.fully_superseded
      EvidenceKind.payload_deleted = false := by
  rfl

theorem source_policy_only_not_promoted_as_factor_evidence :
    promotedAsFactorEvidence
      RowClass.p224_denied_bookkeeping
      GapStatus.fully_superseded
      EvidenceKind.source_policy_only = false := by
  rfl

theorem unsupported_multiplier_claim_not_promoted_as_factor_evidence :
    promotedAsFactorEvidence
      RowClass.p219_mutation_family
      GapStatus.fully_superseded
      EvidenceKind.unsupported_multiplier_claim = false := by
  rfl

end P366
