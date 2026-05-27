import Std

/-!
P355-W01 finite cross-family missing-identity blocker surface.

This file is limited to the named P342/P330 blocker-count interface. It states
only that factor-evidence promotion requires an exact identity key.
-/

namespace P355

inductive AttachmentStatus where
  | exact_identity
  | ambiguous_fail_closed
  | missing_fail_closed
deriving DecidableEq, Repr

inductive BlockerClass where
  | exact_identity_key_present
  | endpoint_fanout_blocker
  | missing_projection_identity_key
  | coppersmith_aggregate_only_join_gap
  | source_family_absent_no_source
  | unclassified_fail_closed_no_identity
deriving DecidableEq, Repr

inductive IdentityKeyStatus where
  | exact_identity_key
  | ambiguous_no_exact_key
  | missing_no_exact_key
  | fanout_no_exact_key
  | projection_missing_no_exact_key
  | aggregate_only_no_row_identity
  | source_family_absent
  | unclassified_no_identity
deriving DecidableEq, Repr

inductive PromotionStatus where
  | factor_evidence_promotion_allowed
  | factor_evidence_promotion_denied
deriving DecidableEq, Repr

structure AttachmentCell where
  attachmentStatus : AttachmentStatus
  blockerClass : BlockerClass
  identityKeyStatus : IdentityKeyStatus
deriving DecidableEq, Repr

def ExactIdentity : AttachmentCell :=
  { attachmentStatus := AttachmentStatus.exact_identity,
    blockerClass := BlockerClass.exact_identity_key_present,
    identityKeyStatus := IdentityKeyStatus.exact_identity_key }

def AmbiguousFailClosed : AttachmentCell :=
  { attachmentStatus := AttachmentStatus.ambiguous_fail_closed,
    blockerClass := BlockerClass.unclassified_fail_closed_no_identity,
    identityKeyStatus := IdentityKeyStatus.ambiguous_no_exact_key }

def MissingFailClosed : AttachmentCell :=
  { attachmentStatus := AttachmentStatus.missing_fail_closed,
    blockerClass := BlockerClass.unclassified_fail_closed_no_identity,
    identityKeyStatus := IdentityKeyStatus.missing_no_exact_key }

def EndpointFanoutBlocker : AttachmentCell :=
  { attachmentStatus := AttachmentStatus.missing_fail_closed,
    blockerClass := BlockerClass.endpoint_fanout_blocker,
    identityKeyStatus := IdentityKeyStatus.fanout_no_exact_key }

def MissingProjectionIdentityKey : AttachmentCell :=
  { attachmentStatus := AttachmentStatus.missing_fail_closed,
    blockerClass := BlockerClass.missing_projection_identity_key,
    identityKeyStatus := IdentityKeyStatus.projection_missing_no_exact_key }

def CoppersmithAggregateOnlyJoinGap : AttachmentCell :=
  { attachmentStatus := AttachmentStatus.missing_fail_closed,
    blockerClass := BlockerClass.coppersmith_aggregate_only_join_gap,
    identityKeyStatus := IdentityKeyStatus.aggregate_only_no_row_identity }

def SourceFamilyAbsentNoSource : AttachmentCell :=
  { attachmentStatus := AttachmentStatus.missing_fail_closed,
    blockerClass := BlockerClass.source_family_absent_no_source,
    identityKeyStatus := IdentityKeyStatus.source_family_absent }

def UnclassifiedFailClosedNoIdentity : AttachmentCell :=
  { attachmentStatus := AttachmentStatus.missing_fail_closed,
    blockerClass := BlockerClass.unclassified_fail_closed_no_identity,
    identityKeyStatus := IdentityKeyStatus.unclassified_no_identity }

def HasExactIdentityKey (cell : AttachmentCell) : Prop :=
  cell.identityKeyStatus = IdentityKeyStatus.exact_identity_key

def FactorEvidencePromotionAllowed (cell : AttachmentCell) : Prop :=
  HasExactIdentityKey cell

def PromotionDecision (cell : AttachmentCell) : PromotionStatus :=
  if cell.identityKeyStatus = IdentityKeyStatus.exact_identity_key then
    PromotionStatus.factor_evidence_promotion_allowed
  else
    PromotionStatus.factor_evidence_promotion_denied

def NonexactIdentityKeyStatus : IdentityKeyStatus -> Prop
  | IdentityKeyStatus.exact_identity_key => False
  | _ => True

theorem exact_identity_key_allows_promotion :
    FactorEvidencePromotionAllowed ExactIdentity := by
  rfl

theorem ambiguous_fail_closed_no_promotion :
    ¬ FactorEvidencePromotionAllowed AmbiguousFailClosed := by
  simp [FactorEvidencePromotionAllowed, HasExactIdentityKey, AmbiguousFailClosed]

theorem missing_fail_closed_no_promotion :
    ¬ FactorEvidencePromotionAllowed MissingFailClosed := by
  simp [FactorEvidencePromotionAllowed, HasExactIdentityKey, MissingFailClosed]

theorem endpoint_fanout_blocker_no_promotion :
    ¬ FactorEvidencePromotionAllowed EndpointFanoutBlocker := by
  simp [FactorEvidencePromotionAllowed, HasExactIdentityKey, EndpointFanoutBlocker]

theorem missing_projection_identity_key_no_promotion :
    ¬ FactorEvidencePromotionAllowed MissingProjectionIdentityKey := by
  simp [FactorEvidencePromotionAllowed, HasExactIdentityKey, MissingProjectionIdentityKey]

theorem coppersmith_aggregate_only_join_gap_no_promotion :
    ¬ FactorEvidencePromotionAllowed CoppersmithAggregateOnlyJoinGap := by
  simp [FactorEvidencePromotionAllowed, HasExactIdentityKey, CoppersmithAggregateOnlyJoinGap]

theorem source_family_absent_no_source_no_promotion :
    ¬ FactorEvidencePromotionAllowed SourceFamilyAbsentNoSource := by
  simp [FactorEvidencePromotionAllowed, HasExactIdentityKey, SourceFamilyAbsentNoSource]

theorem unclassified_fail_closed_no_identity_no_promotion :
    ¬ FactorEvidencePromotionAllowed UnclassifiedFailClosedNoIdentity := by
  simp [FactorEvidencePromotionAllowed, HasExactIdentityKey, UnclassifiedFailClosedNoIdentity]

theorem nonexact_identity_status_no_promotion
    (cell : AttachmentCell)
    (h : NonexactIdentityKeyStatus cell.identityKeyStatus) :
    ¬ FactorEvidencePromotionAllowed cell := by
  cases cell with
  | mk attachmentStatus blockerClass identityKeyStatus =>
      cases identityKeyStatus <;>
        simp [NonexactIdentityKeyStatus, FactorEvidencePromotionAllowed, HasExactIdentityKey] at h ⊢

def p342Rows : Nat := 28
def p342ExactAttachments : Nat := 0
def p342AmbiguousFailClosedCells : Nat := 8
def p342MissingFailClosedCells : Nat := 104
def p342NonexactCells : Nat := 112
def p342EndpointFanoutBlockerCells : Nat := 92
def p342UnclassifiedFailClosedNoIdentityCells : Nat := 20
def p342InventedJoins : Nat := 0
def p342UnsupportedFactorEvidencePromotions : Nat := 0

theorem p342_summary_counts_checked :
    p342Rows = 28 ∧
    p342ExactAttachments = 0 ∧
    p342AmbiguousFailClosedCells = 8 ∧
    p342MissingFailClosedCells = 104 ∧
    p342NonexactCells = p342AmbiguousFailClosedCells + p342MissingFailClosedCells ∧
    p342EndpointFanoutBlockerCells + p342UnclassifiedFailClosedNoIdentityCells =
      p342NonexactCells := by
  decide

theorem p342_zero_unsupported_nonexact_promotions_checked :
    p342NonexactCells = 112 ∧
    p342InventedJoins = 0 ∧
    p342UnsupportedFactorEvidencePromotions = 0 := by
  decide

end P355
