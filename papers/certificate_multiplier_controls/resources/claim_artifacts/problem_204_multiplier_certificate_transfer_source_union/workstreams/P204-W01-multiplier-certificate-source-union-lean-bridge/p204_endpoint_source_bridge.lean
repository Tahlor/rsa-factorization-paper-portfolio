import Std

namespace P204

inductive Constructor where
  | multiplier_certificate_payload
  | fermat_offset_payload
  | transfer_permission
  | source_policy_only
  | payload_complete
  | exact_square_endpoint
  | endpoint_certificate_present
  | row_level_unjoinable
  | unsupported_multiplier_endpoint
  deriving DecidableEq, Repr

inductive Permission where
  | allow_endpoint_source_certificate
  | deny_transfer_only
  | deny_source_policy_only
  | deny_offset_only
  | deny_parity_only
  | deny_source_unknown
  | deny_missing_payload
  | deny_row_level_unjoinable
  | deny_unsupported_multiplier_endpoint
  deriving DecidableEq, Repr

def endpointSourceAllowed
    (retainedPayload exactSquareEndpoint endpointCertificate sourceKnown rowLevelJoinAvailable : Bool) : Bool :=
  sourceKnown && rowLevelJoinAvailable && ((retainedPayload || exactSquareEndpoint) && endpointCertificate)

def permissionFor
    (constructor : Constructor)
    (retainedPayload exactSquareEndpoint endpointCertificate sourceKnown rowLevelJoinAvailable parityOnly : Bool) :
    Permission :=
  match constructor with
  | .transfer_permission => .deny_transfer_only
  | .source_policy_only => .deny_source_policy_only
  | .fermat_offset_payload =>
      if parityOnly then .deny_parity_only else .deny_offset_only
  | .payload_complete => .deny_missing_payload
  | .row_level_unjoinable => .deny_row_level_unjoinable
  | .unsupported_multiplier_endpoint => .deny_unsupported_multiplier_endpoint
  | .multiplier_certificate_payload
  | .exact_square_endpoint
  | .endpoint_certificate_present =>
      if sourceKnown then
        if rowLevelJoinAvailable then
          if endpointSourceAllowed retainedPayload exactSquareEndpoint endpointCertificate sourceKnown rowLevelJoinAvailable then
            .allow_endpoint_source_certificate
          else
            .deny_row_level_unjoinable
        else
          .deny_row_level_unjoinable
      else
        .deny_source_unknown

theorem transfer_only_denied
    (retainedPayload exactSquareEndpoint endpointCertificate sourceKnown rowLevelJoinAvailable parityOnly : Bool) :
    permissionFor .transfer_permission
      retainedPayload exactSquareEndpoint endpointCertificate sourceKnown rowLevelJoinAvailable parityOnly =
      .deny_transfer_only := by
  simp [permissionFor]

theorem source_policy_only_denied
    (retainedPayload exactSquareEndpoint endpointCertificate sourceKnown rowLevelJoinAvailable parityOnly : Bool) :
    permissionFor .source_policy_only
      retainedPayload exactSquareEndpoint endpointCertificate sourceKnown rowLevelJoinAvailable parityOnly =
      .deny_source_policy_only := by
  simp [permissionFor]

theorem offset_only_denied
    (retainedPayload exactSquareEndpoint endpointCertificate sourceKnown rowLevelJoinAvailable : Bool) :
    permissionFor .fermat_offset_payload
      retainedPayload exactSquareEndpoint endpointCertificate sourceKnown rowLevelJoinAvailable false =
      .deny_offset_only := by
  simp [permissionFor]

theorem parity_only_denied
    (retainedPayload exactSquareEndpoint endpointCertificate sourceKnown rowLevelJoinAvailable : Bool) :
    permissionFor .fermat_offset_payload
      retainedPayload exactSquareEndpoint endpointCertificate sourceKnown rowLevelJoinAvailable true =
      .deny_parity_only := by
  simp [permissionFor]

theorem source_unknown_denied
    (retainedPayload exactSquareEndpoint endpointCertificate rowLevelJoinAvailable parityOnly : Bool) :
    permissionFor .multiplier_certificate_payload
      retainedPayload exactSquareEndpoint endpointCertificate false rowLevelJoinAvailable parityOnly =
      .deny_source_unknown := by
  simp [permissionFor]

theorem missing_payload_denied
    (exactSquareEndpoint endpointCertificate sourceKnown rowLevelJoinAvailable parityOnly : Bool) :
    permissionFor .payload_complete
      false exactSquareEndpoint endpointCertificate sourceKnown rowLevelJoinAvailable parityOnly =
      .deny_missing_payload := by
  simp [permissionFor]

theorem row_level_unjoinable_constructor_denied
    (retainedPayload exactSquareEndpoint endpointCertificate sourceKnown parityOnly : Bool) :
    permissionFor .row_level_unjoinable
      retainedPayload exactSquareEndpoint endpointCertificate sourceKnown false parityOnly =
      .deny_row_level_unjoinable := by
  simp [permissionFor]

theorem row_level_unjoinable_payload_denied
    (retainedPayload exactSquareEndpoint endpointCertificate parityOnly : Bool) :
    permissionFor .multiplier_certificate_payload
      retainedPayload exactSquareEndpoint endpointCertificate true false parityOnly =
      .deny_row_level_unjoinable := by
  simp [permissionFor]

theorem unsupported_multiplier_endpoint_denied
    (retainedPayload exactSquareEndpoint endpointCertificate sourceKnown rowLevelJoinAvailable parityOnly : Bool) :
    permissionFor .unsupported_multiplier_endpoint
      retainedPayload exactSquareEndpoint endpointCertificate sourceKnown rowLevelJoinAvailable parityOnly =
      .deny_unsupported_multiplier_endpoint := by
  simp [permissionFor]

theorem allowed_requires_payload_or_square_and_endpoint_certificate
    {constructor : Constructor}
    {retainedPayload exactSquareEndpoint endpointCertificate sourceKnown rowLevelJoinAvailable parityOnly : Bool}
    (h :
      permissionFor constructor
        retainedPayload exactSquareEndpoint endpointCertificate sourceKnown rowLevelJoinAvailable parityOnly =
        .allow_endpoint_source_certificate) :
    (retainedPayload = true ∨ exactSquareEndpoint = true) ∧ endpointCertificate = true := by
  cases constructor <;>
    cases retainedPayload <;>
    cases exactSquareEndpoint <;>
    cases endpointCertificate <;>
    cases sourceKnown <;>
    cases rowLevelJoinAvailable <;>
    cases parityOnly <;>
    simp [permissionFor, endpointSourceAllowed] at h ⊢

theorem endpoint_source_allowed_requires_payload_or_square_and_certificate
    {retainedPayload exactSquareEndpoint endpointCertificate sourceKnown rowLevelJoinAvailable : Bool}
    (h : endpointSourceAllowed retainedPayload exactSquareEndpoint endpointCertificate sourceKnown rowLevelJoinAvailable = true) :
    (retainedPayload = true ∨ exactSquareEndpoint = true) ∧ endpointCertificate = true := by
  cases retainedPayload <;>
    cases exactSquareEndpoint <;>
    cases endpointCertificate <;>
    cases sourceKnown <;>
    cases rowLevelJoinAvailable <;>
    simp [endpointSourceAllowed] at h ⊢

end P204
