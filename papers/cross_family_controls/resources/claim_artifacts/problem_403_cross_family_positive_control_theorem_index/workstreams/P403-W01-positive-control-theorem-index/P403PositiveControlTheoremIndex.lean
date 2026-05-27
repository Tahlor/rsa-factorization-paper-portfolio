import Std

namespace P403PositiveControlTheoremIndex

inductive SourceProblem where
  | p319 | p330 | p360 | p364 | p371 | p372
  deriving DecidableEq, Repr

inductive RowClass where
  | sourceFamilyPositiveControlsAndDenials
  | boundaryReplayFailClosedAttachmentStatus
  | publicPayloadPositiveControl
  | deniedOrFailClosedPublicPayloadClass
  | retainedPositiveConstructorClass
  | deniedOrNonPositiveConstructorClass
  | suppliedBitAllowedPositiveControl
  | suppliedBitDeniedEndpointClass
  | primeLatticeFinitePredecessorPositiveControl
  | primeLatticeForbiddenOrDeniedLabel
  deriving DecidableEq, Repr

inductive AttachmentStatus where
  | explicitSourceKey
  | explicitLeanRowClass
  | explicitConstructorClass
  | explicitEndpointVerdictClass
  | explicitPrimeLatticeLabelClass
  | missingFailClosed
  | ambiguousFailClosed
  | structuralFailClosed
  deriving DecidableEq, Repr

structure TheoremIndexRow where
  source : SourceProblem
  rowClass : RowClass
  attachment : AttachmentStatus
  positiveControl : Bool
  deniedOrFailClosed : Bool
  endpointPromotion : Bool
  factorPromotion : Bool
  deriving DecidableEq, Repr

def validP403Row (row : TheoremIndexRow) : Prop :=
  row.endpointPromotion = false /\ row.factorPromotion = false

def failClosedAttachment (row : TheoremIndexRow) : Prop :=
  row.attachment = AttachmentStatus.missingFailClosed \/
    row.attachment = AttachmentStatus.ambiguousFailClosed \/
    row.attachment = AttachmentStatus.structuralFailClosed

def unsupportedPromotion (row : TheoremIndexRow) : Prop :=
  row.endpointPromotion = true \/ row.factorPromotion = true

theorem valid_row_cannot_promote_unsupported_endpoint
    (row : TheoremIndexRow) (h : validP403Row row) :
    row.endpointPromotion = false := by
  exact h.left

theorem valid_row_cannot_promote_unsupported_factor
    (row : TheoremIndexRow) (h : validP403Row row) :
    row.factorPromotion = false := by
  exact h.right

theorem valid_row_has_no_unsupported_promotion
    (row : TheoremIndexRow) (h : validP403Row row) :
    Not (unsupportedPromotion row) := by
  intro hp
  cases hp with
  | inl hend =>
      have hfalse : row.endpointPromotion = false := h.left
      rw [hend] at hfalse
      contradiction
  | inr hfac =>
      have hfalse : row.factorPromotion = false := h.right
      rw [hfac] at hfalse
      contradiction

theorem missing_attachment_remains_fail_closed
    (row : TheoremIndexRow)
    (h : row.attachment = AttachmentStatus.missingFailClosed) :
    failClosedAttachment row := by
  exact Or.inl h

theorem ambiguous_attachment_remains_fail_closed
    (row : TheoremIndexRow)
    (h : row.attachment = AttachmentStatus.ambiguousFailClosed) :
    failClosedAttachment row := by
  exact Or.inr (Or.inl h)

theorem structural_attachment_remains_fail_closed
    (row : TheoremIndexRow)
    (h : row.attachment = AttachmentStatus.structuralFailClosed) :
    failClosedAttachment row := by
  exact Or.inr (Or.inr h)

theorem fail_closed_attachment_is_not_promotion_evidence
    (row : TheoremIndexRow)
    (hvalid : validP403Row row)
    (_hclosed : failClosedAttachment row) :
    row.endpointPromotion = false /\ row.factorPromotion = false := by
  exact hvalid

end P403PositiveControlTheoremIndex
