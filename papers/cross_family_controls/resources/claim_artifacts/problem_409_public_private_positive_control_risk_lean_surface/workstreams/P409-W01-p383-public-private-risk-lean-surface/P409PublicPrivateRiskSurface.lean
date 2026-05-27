import Std

namespace P409PublicPrivateRiskSurface

inductive ReviewerRiskClass where
  | inheritedPositiveControlIdentity
  | suppliedPrivateSourceUnionRow
  | publicPayloadRow
  | ambiguousPublicationSpineAttachment
  | missingPublicationSpineAttachment
  | unsupportedPublicSearchPromotion
  deriving DecidableEq, Repr

inductive PublicPrivateStatus where
  | p376PositiveControlLedger
  | publicPayloadAllowed
  | deniedOrFailClosed
  deriving DecidableEq, Repr

inductive AttachmentStatus where
  | exactPublicationSpineKey
  | exactBoundaryReplayKey
  | notPublicationFamilyKey
  | ambiguousFailClosed
  | missingFailClosed
  deriving DecidableEq, Repr

structure RiskRow where
  riskClass : ReviewerRiskClass
  hasSourceFamilyKey : Bool
  hasPositiveControlIdentity : Bool
  publicPrivateStatus : PublicPrivateStatus
  publicationAttachment : AttachmentStatus
  boundaryAttachment : AttachmentStatus
  publicPayloadPermission : Bool
  endpointPromotion : Bool
  factorPromotion : Bool
  deriving DecidableEq, Repr

def validP409Row (row : RiskRow) : Prop :=
  row.endpointPromotion = false /\ row.factorPromotion = false

def failClosedAttachment (status : AttachmentStatus) : Prop :=
  status = AttachmentStatus.ambiguousFailClosed \/
    status = AttachmentStatus.missingFailClosed

def publicPayloadPermissionAlone (row : RiskRow) : Prop :=
  row.riskClass = ReviewerRiskClass.publicPayloadRow /\
    row.publicPayloadPermission = true /\
    row.hasSourceFamilyKey = true

theorem valid_row_cannot_promote_endpoint
    (row : RiskRow) (h : validP409Row row) :
    row.endpointPromotion = false := by
  exact h.left

theorem valid_row_cannot_promote_factor
    (row : RiskRow) (h : validP409Row row) :
    row.factorPromotion = false := by
  exact h.right

theorem valid_row_has_no_endpoint_or_factor_promotion
    (row : RiskRow) (h : validP409Row row) :
    row.endpointPromotion = false /\ row.factorPromotion = false := by
  exact h

theorem ambiguous_attachment_remains_fail_closed :
    failClosedAttachment AttachmentStatus.ambiguousFailClosed := by
  exact Or.inl rfl

theorem missing_attachment_remains_fail_closed :
    failClosedAttachment AttachmentStatus.missingFailClosed := by
  exact Or.inr rfl

theorem public_payload_permission_alone_is_not_factor_evidence
    (row : RiskRow)
    (_hpayload : publicPayloadPermissionAlone row)
    (hvalid : validP409Row row) :
    row.factorPromotion = false := by
  exact hvalid.right

end P409PublicPrivateRiskSurface
