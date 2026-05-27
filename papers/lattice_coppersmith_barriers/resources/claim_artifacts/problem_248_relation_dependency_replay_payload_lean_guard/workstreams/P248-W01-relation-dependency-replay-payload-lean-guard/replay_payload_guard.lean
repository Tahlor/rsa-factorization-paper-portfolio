import Std

namespace P248ReplayPayloadGuard

inductive P248Constructor where
  | replay_field_retained
  | replay_field_missing
  | payload_join_retained
  | payload_join_missing
  | dependency_mask_only
  | public_discovery_present
  | endpoint_payload_present
  | unsupported_dependency_claim
deriving DecidableEq, Repr

inductive P236Constructor where
  | direct_divisibility
  | exact_square_endpoint
  | nontrivial_gcd_endpoint
  | endpoint_payload_present
  | certificate_retained
  | payload_deleted
  | source_only
  | blocker_reason_present
  | unsupported_public_factor_claim
  | malformed_or_drifted
deriving DecidableEq, Repr

def P236AcceptedEndpoint : P236Constructor -> Prop
  | .direct_divisibility => True
  | .exact_square_endpoint => True
  | .nontrivial_gcd_endpoint => True
  | .endpoint_payload_present => True
  | .certificate_retained => True
  | .payload_deleted => False
  | .source_only => False
  | .blocker_reason_present => False
  | .unsupported_public_factor_claim => False
  | .malformed_or_drifted => False

def HasAcceptedP236Endpoint (constructors : List P236Constructor) : Prop :=
  Exists fun c => c ∈ constructors ∧ P236AcceptedEndpoint c

structure GuardRow where
  p248Constructors : List P248Constructor
  p236Constructors : List P236Constructor
  retainedEndpointPayload : Bool
  driftFree : Bool
deriving Repr

def ReplayPayloadGuardSupported (row : GuardRow) : Prop :=
  row.driftFree = true ∧
    (row.retainedEndpointPayload = true ∨
      HasAcceptedP236Endpoint row.p236Constructors)

theorem replay_payload_guard_supported_iff
    (row : GuardRow) :
    ReplayPayloadGuardSupported row ↔
      row.driftFree = true ∧
        (row.retainedEndpointPayload = true ∨
          HasAcceptedP236Endpoint row.p236Constructors) := by
  rfl

def retainedEndpointPayloadRow : GuardRow :=
  { p248Constructors := [
      .replay_field_retained,
      .payload_join_retained,
      .endpoint_payload_present
    ],
    p236Constructors := [],
    retainedEndpointPayload := true,
    driftFree := true }

theorem retained_endpoint_payload_supported :
    ReplayPayloadGuardSupported retainedEndpointPayloadRow := by
  simp [ReplayPayloadGuardSupported, retainedEndpointPayloadRow]

def p236OnlyRow (c : P236Constructor) : GuardRow :=
  { p248Constructors := [],
    p236Constructors := [c],
    retainedEndpointPayload := false,
    driftFree := true }

theorem direct_divisibility_supported :
    ReplayPayloadGuardSupported (p236OnlyRow .direct_divisibility) := by
  simp [ReplayPayloadGuardSupported, p236OnlyRow, HasAcceptedP236Endpoint,
    P236AcceptedEndpoint]

theorem exact_square_endpoint_supported :
    ReplayPayloadGuardSupported (p236OnlyRow .exact_square_endpoint) := by
  simp [ReplayPayloadGuardSupported, p236OnlyRow, HasAcceptedP236Endpoint,
    P236AcceptedEndpoint]

theorem nontrivial_gcd_endpoint_supported :
    ReplayPayloadGuardSupported (p236OnlyRow .nontrivial_gcd_endpoint) := by
  simp [ReplayPayloadGuardSupported, p236OnlyRow, HasAcceptedP236Endpoint,
    P236AcceptedEndpoint]

theorem endpoint_payload_present_p236_supported :
    ReplayPayloadGuardSupported (p236OnlyRow .endpoint_payload_present) := by
  simp [ReplayPayloadGuardSupported, p236OnlyRow, HasAcceptedP236Endpoint,
    P236AcceptedEndpoint]

theorem certificate_retained_supported :
    ReplayPayloadGuardSupported (p236OnlyRow .certificate_retained) := by
  simp [ReplayPayloadGuardSupported, p236OnlyRow, HasAcceptedP236Endpoint,
    P236AcceptedEndpoint]

def p248OnlyDeniedRow (c : P248Constructor) : GuardRow :=
  { p248Constructors := [c],
    p236Constructors := [],
    retainedEndpointPayload := false,
    driftFree := true }

theorem replay_field_missing_denied :
    Not (ReplayPayloadGuardSupported
      (p248OnlyDeniedRow .replay_field_missing)) := by
  simp [ReplayPayloadGuardSupported, p248OnlyDeniedRow, HasAcceptedP236Endpoint]

theorem payload_join_missing_denied :
    Not (ReplayPayloadGuardSupported
      (p248OnlyDeniedRow .payload_join_missing)) := by
  simp [ReplayPayloadGuardSupported, p248OnlyDeniedRow, HasAcceptedP236Endpoint]

theorem dependency_mask_only_denied :
    Not (ReplayPayloadGuardSupported
      (p248OnlyDeniedRow .dependency_mask_only)) := by
  simp [ReplayPayloadGuardSupported, p248OnlyDeniedRow, HasAcceptedP236Endpoint]

theorem public_discovery_only_denied :
    Not (ReplayPayloadGuardSupported
      (p248OnlyDeniedRow .public_discovery_present)) := by
  simp [ReplayPayloadGuardSupported, p248OnlyDeniedRow, HasAcceptedP236Endpoint]

theorem endpoint_payload_only_denied :
    Not (ReplayPayloadGuardSupported
      (p248OnlyDeniedRow .endpoint_payload_present)) := by
  simp [ReplayPayloadGuardSupported, p248OnlyDeniedRow, HasAcceptedP236Endpoint]

theorem unsupported_dependency_claim_denied :
    Not (ReplayPayloadGuardSupported
      (p248OnlyDeniedRow .unsupported_dependency_claim)) := by
  simp [ReplayPayloadGuardSupported, p248OnlyDeniedRow, HasAcceptedP236Endpoint]

def driftedRow : GuardRow :=
  { p248Constructors := [.replay_field_retained, .payload_join_retained],
    p236Constructors := [.direct_divisibility],
    retainedEndpointPayload := true,
    driftFree := false }

theorem malformed_or_drifted_denied :
    Not (ReplayPayloadGuardSupported driftedRow) := by
  simp [ReplayPayloadGuardSupported, driftedRow]

def p248ConstructorVocabularyWitness : List P248Constructor := [
  .replay_field_retained,
  .replay_field_missing,
  .payload_join_retained,
  .payload_join_missing,
  .dependency_mask_only,
  .public_discovery_present,
  .endpoint_payload_present,
  .unsupported_dependency_claim
]

theorem p248_constructor_vocabulary_witness_length :
    p248ConstructorVocabularyWitness.length = 8 := by
  native_decide

end P248ReplayPayloadGuard
