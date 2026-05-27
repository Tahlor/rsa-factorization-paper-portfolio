import Std

/-!
P281-W01 finite relation-payload deletion minimality bridge.

The paired replay script checks that the named P234/P248/P268 local artifacts
map exactly into this six-constructor vocabulary.
-/

namespace P281

inductive RelationPayloadConstructor where
  | dependency_mask_only
  | replay_payload_deleted
  | retained_replay_payload
  | retained_endpoint_payload
  | unsupported_dependency_claim
  | endpoint_permission_denied
deriving DecidableEq, Repr

def IsRetainedPayload : RelationPayloadConstructor -> Prop
  | RelationPayloadConstructor.retained_replay_payload => True
  | RelationPayloadConstructor.retained_endpoint_payload => True
  | _ => False

def ForcesDenial : RelationPayloadConstructor -> Prop
  | RelationPayloadConstructor.dependency_mask_only => True
  | RelationPayloadConstructor.replay_payload_deleted => True
  | RelationPayloadConstructor.unsupported_dependency_claim => True
  | RelationPayloadConstructor.endpoint_permission_denied => True
  | _ => False

def HasRetainedPayload (constructors : List RelationPayloadConstructor) : Prop :=
  Exists fun c => c ∈ constructors ∧ IsRetainedPayload c

def HasForcedDenial (constructors : List RelationPayloadConstructor) : Prop :=
  Exists fun c => c ∈ constructors ∧ ForcesDenial c

def RelationPayloadDeletionSupported
    (constructors : List RelationPayloadConstructor) : Prop :=
  HasRetainedPayload constructors ∧ Not (HasForcedDenial constructors)

theorem relation_payload_deletion_supported_iff
    (constructors : List RelationPayloadConstructor) :
    RelationPayloadDeletionSupported constructors ↔
      HasRetainedPayload constructors ∧ Not (HasForcedDenial constructors) := by
  rfl

theorem retained_replay_payload_supported :
    RelationPayloadDeletionSupported
      [RelationPayloadConstructor.retained_replay_payload] := by
  simp [RelationPayloadDeletionSupported, HasRetainedPayload, HasForcedDenial,
    IsRetainedPayload, ForcesDenial]

theorem retained_endpoint_payload_supported :
    RelationPayloadDeletionSupported
      [RelationPayloadConstructor.retained_endpoint_payload] := by
  simp [RelationPayloadDeletionSupported, HasRetainedPayload, HasForcedDenial,
    IsRetainedPayload, ForcesDenial]

theorem dependency_mask_only_denied_without_retained_payload :
    Not
      (RelationPayloadDeletionSupported
        [RelationPayloadConstructor.dependency_mask_only]) := by
  simp [RelationPayloadDeletionSupported, HasRetainedPayload, IsRetainedPayload]

theorem replay_payload_deleted_denied_without_retained_payload :
    Not
      (RelationPayloadDeletionSupported
        [RelationPayloadConstructor.replay_payload_deleted]) := by
  simp [RelationPayloadDeletionSupported, HasRetainedPayload, IsRetainedPayload]

theorem unsupported_dependency_claim_denied_without_retained_payload :
    Not
      (RelationPayloadDeletionSupported
        [RelationPayloadConstructor.unsupported_dependency_claim]) := by
  simp [RelationPayloadDeletionSupported, HasRetainedPayload, IsRetainedPayload]

theorem endpoint_permission_denied_without_retained_payload :
    Not
      (RelationPayloadDeletionSupported
        [RelationPayloadConstructor.endpoint_permission_denied]) := by
  simp [RelationPayloadDeletionSupported, HasRetainedPayload, IsRetainedPayload]

theorem dependency_mask_only_forces_denial_even_with_retained_payload :
    Not
      (RelationPayloadDeletionSupported
        [ RelationPayloadConstructor.dependency_mask_only,
          RelationPayloadConstructor.retained_replay_payload ]) := by
  simp [RelationPayloadDeletionSupported, HasRetainedPayload, HasForcedDenial,
    IsRetainedPayload, ForcesDenial]

theorem replay_payload_deleted_forces_denial_even_with_retained_payload :
    Not
      (RelationPayloadDeletionSupported
        [ RelationPayloadConstructor.replay_payload_deleted,
          RelationPayloadConstructor.retained_endpoint_payload ]) := by
  simp [RelationPayloadDeletionSupported, HasRetainedPayload, HasForcedDenial,
    IsRetainedPayload, ForcesDenial]

def p281ConstructorVocabularyWitness : List RelationPayloadConstructor := [
  RelationPayloadConstructor.dependency_mask_only,
  RelationPayloadConstructor.replay_payload_deleted,
  RelationPayloadConstructor.retained_replay_payload,
  RelationPayloadConstructor.retained_endpoint_payload,
  RelationPayloadConstructor.unsupported_dependency_claim,
  RelationPayloadConstructor.endpoint_permission_denied
]

theorem p281_constructor_vocabulary_witness_length :
    p281ConstructorVocabularyWitness.length = 6 := by
  rfl

end P281
