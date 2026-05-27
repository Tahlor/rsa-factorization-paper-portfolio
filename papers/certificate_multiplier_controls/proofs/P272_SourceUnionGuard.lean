import Std

namespace P272SourceUnionGuard

inductive SourceConstructor where
  | private_control_only
  | public_discovery_without_payload
  | payload_deleted
  | invalid_certificate_mutation
  | schema_denied
  | unsupported_certificate_claim
  | positive_local_control
  | retained_endpoint_payload
  deriving DecidableEq, Repr

structure EndpointEvidence where
  private_control_only : Bool
  public_discovery_without_payload : Bool
  payload_deleted : Bool
  invalid_certificate_mutation : Bool
  schema_denied : Bool
  unsupported_certificate_claim : Bool
  positive_local_control : Bool
  retained_endpoint_payload : Bool
  deriving Repr

def emptyEvidence : EndpointEvidence where
  private_control_only := false
  public_discovery_without_payload := false
  payload_deleted := false
  invalid_certificate_mutation := false
  schema_denied := false
  unsupported_certificate_claim := false
  positive_local_control := false
  retained_endpoint_payload := false

def addConstructor (e : EndpointEvidence) : SourceConstructor -> EndpointEvidence
  | SourceConstructor.private_control_only =>
      { e with private_control_only := true }
  | SourceConstructor.public_discovery_without_payload =>
      { e with public_discovery_without_payload := true }
  | SourceConstructor.payload_deleted =>
      { e with payload_deleted := true }
  | SourceConstructor.invalid_certificate_mutation =>
      { e with invalid_certificate_mutation := true }
  | SourceConstructor.schema_denied =>
      { e with schema_denied := true }
  | SourceConstructor.unsupported_certificate_claim =>
      { e with unsupported_certificate_claim := true }
  | SourceConstructor.positive_local_control =>
      { e with positive_local_control := true }
  | SourceConstructor.retained_endpoint_payload =>
      { e with retained_endpoint_payload := true }

def evidenceFromConstructors (cs : List SourceConstructor) : EndpointEvidence :=
  cs.foldl addConstructor emptyEvidence

def endpointGuard (e : EndpointEvidence) : Bool :=
  if e.private_control_only then
    false
  else if e.public_discovery_without_payload then
    false
  else if e.payload_deleted then
    false
  else if e.invalid_certificate_mutation then
    false
  else if e.schema_denied then
    false
  else if e.unsupported_certificate_claim then
    false
  else
    e.positive_local_control || e.retained_endpoint_payload

theorem private_control_only_rows_denied
    (e : EndpointEvidence) (h : e.private_control_only = true) :
    endpointGuard e = false := by
  simp [endpointGuard, h]

theorem public_discovery_without_payload_rows_denied
    (e : EndpointEvidence) (h : e.public_discovery_without_payload = true) :
    endpointGuard e = false := by
  by_cases hPrivate : e.private_control_only
  · simp [endpointGuard, hPrivate]
  · simp [endpointGuard, hPrivate, h]

theorem payload_deleted_rows_denied
    (e : EndpointEvidence) (h : e.payload_deleted = true) :
    endpointGuard e = false := by
  by_cases hPrivate : e.private_control_only
  · simp [endpointGuard, hPrivate]
  · by_cases hPublicNoPayload : e.public_discovery_without_payload
    · simp [endpointGuard, hPrivate, hPublicNoPayload]
    · simp [endpointGuard, hPrivate, hPublicNoPayload, h]

theorem invalid_certificate_mutation_rows_denied
    (e : EndpointEvidence) (h : e.invalid_certificate_mutation = true) :
    endpointGuard e = false := by
  by_cases hPrivate : e.private_control_only
  · simp [endpointGuard, hPrivate]
  · by_cases hPublicNoPayload : e.public_discovery_without_payload
    · simp [endpointGuard, hPrivate, hPublicNoPayload]
    · by_cases hPayloadDeleted : e.payload_deleted
      · simp [endpointGuard, hPrivate, hPublicNoPayload, hPayloadDeleted]
      · simp [endpointGuard, hPrivate, hPublicNoPayload, hPayloadDeleted, h]

theorem schema_denied_rows_denied
    (e : EndpointEvidence) (h : e.schema_denied = true) :
    endpointGuard e = false := by
  by_cases hPrivate : e.private_control_only
  · simp [endpointGuard, hPrivate]
  · by_cases hPublicNoPayload : e.public_discovery_without_payload
    · simp [endpointGuard, hPrivate, hPublicNoPayload]
    · by_cases hPayloadDeleted : e.payload_deleted
      · simp [endpointGuard, hPrivate, hPublicNoPayload, hPayloadDeleted]
      · by_cases hInvalid : e.invalid_certificate_mutation
        · simp [endpointGuard, hPrivate, hPublicNoPayload, hPayloadDeleted, hInvalid]
        · simp [endpointGuard, hPrivate, hPublicNoPayload, hPayloadDeleted, hInvalid, h]

theorem unsupported_certificate_claim_rows_denied
    (e : EndpointEvidence) (h : e.unsupported_certificate_claim = true) :
    endpointGuard e = false := by
  by_cases hPrivate : e.private_control_only
  · simp [endpointGuard, hPrivate]
  · by_cases hPublicNoPayload : e.public_discovery_without_payload
    · simp [endpointGuard, hPrivate, hPublicNoPayload]
    · by_cases hPayloadDeleted : e.payload_deleted
      · simp [endpointGuard, hPrivate, hPublicNoPayload, hPayloadDeleted]
      · by_cases hInvalid : e.invalid_certificate_mutation
        · simp [endpointGuard, hPrivate, hPublicNoPayload, hPayloadDeleted, hInvalid]
        · by_cases hSchema : e.schema_denied
          · simp [endpointGuard, hPrivate, hPublicNoPayload, hPayloadDeleted, hInvalid, hSchema]
          · simp [endpointGuard, hPrivate, hPublicNoPayload, hPayloadDeleted, hInvalid, hSchema, h]

def positiveLocalControlEvidence : EndpointEvidence :=
  { emptyEvidence with positive_local_control := true }

def retainedEndpointPayloadEvidence : EndpointEvidence :=
  { emptyEvidence with retained_endpoint_payload := true }

theorem positive_local_control_rows_supported :
    endpointGuard positiveLocalControlEvidence = true := by
  rfl

theorem retained_endpoint_payload_rows_supported :
    endpointGuard retainedEndpointPayloadEvidence = true := by
  rfl

theorem private_control_constructor_denied :
    endpointGuard (evidenceFromConstructors [SourceConstructor.private_control_only]) = false := by
  rfl

theorem public_discovery_without_payload_constructor_denied :
    endpointGuard (evidenceFromConstructors [SourceConstructor.public_discovery_without_payload]) = false := by
  rfl

theorem payload_deleted_constructor_denied :
    endpointGuard (evidenceFromConstructors [SourceConstructor.payload_deleted]) = false := by
  rfl

theorem invalid_certificate_mutation_constructor_denied :
    endpointGuard (evidenceFromConstructors [SourceConstructor.invalid_certificate_mutation]) = false := by
  rfl

theorem schema_denied_constructor_denied :
    endpointGuard (evidenceFromConstructors [SourceConstructor.schema_denied]) = false := by
  rfl

theorem unsupported_certificate_claim_constructor_denied :
    endpointGuard (evidenceFromConstructors [SourceConstructor.unsupported_certificate_claim]) = false := by
  rfl

theorem positive_local_control_constructor_supported :
    endpointGuard (evidenceFromConstructors [SourceConstructor.positive_local_control]) = true := by
  rfl

theorem retained_endpoint_payload_constructor_supported :
    endpointGuard (evidenceFromConstructors [SourceConstructor.retained_endpoint_payload]) = true := by
  rfl

end P272SourceUnionGuard
