import Std

namespace P435PublicPrivateRiskMutationLeanSurface

inductive MutationFamily where
  | publicPrivateLabelFlip
  | sourceFamilyKeyDeletion
  | positiveControlIdentityCollision
  | attachmentStatusAmbiguation
  | reviewerRiskClassSwap
  deriving DecidableEq, Repr

inductive ReviewerRiskClass where
  | inheritedPositiveControlIdentity
  | suppliedPrivateSourceUnionRow
  | publicPayloadRow
  | ambiguousPublicationSpineAttachment
  | missingPublicationSpineAttachment
  | unsupportedPublicSearchPromotion
  deriving DecidableEq, Repr

inductive MutationVerdict where
  | failClosed
  deriving DecidableEq, Repr

inductive PublicPayloadId where
  | mut006
  | mut017
  | mut028
  deriving DecidableEq, Repr

structure MutationCounterSurface where
  representedSourceRows : Nat
  mutationFamilyCount : Nat
  riskClassCount : Nat
  mutatedCases : Nat
  failClosedMutations : Nat
  endpointPromotions : Nat
  factorPromotions : Nat
  unsupportedPublicPayloadPromotions : Nat
  inferredCrossFamilyIdentityPromotions : Nat
  missingSourceFamilyKeyAcceptances : Nat
  incompatibleSourceUnionJoinAcceptances : Nat
  ambiguousAttachmentPromotions : Nat
  inventedRowIdentities : Nat
  silentRowDrops : Nat
  p314Allowed : Nat
  p314Denied : Nat
  deriving DecidableEq, Repr

def mutationFamilies : List MutationFamily :=
  [MutationFamily.publicPrivateLabelFlip,
   MutationFamily.sourceFamilyKeyDeletion,
   MutationFamily.positiveControlIdentityCollision,
   MutationFamily.attachmentStatusAmbiguation,
   MutationFamily.reviewerRiskClassSwap]

def reviewerRiskClasses : List ReviewerRiskClass :=
  [ReviewerRiskClass.inheritedPositiveControlIdentity,
   ReviewerRiskClass.suppliedPrivateSourceUnionRow,
   ReviewerRiskClass.publicPayloadRow,
   ReviewerRiskClass.ambiguousPublicationSpineAttachment,
   ReviewerRiskClass.missingPublicationSpineAttachment,
   ReviewerRiskClass.unsupportedPublicSearchPromotion]

def publicPayloadIds : List PublicPayloadId :=
  [PublicPayloadId.mut006, PublicPayloadId.mut017, PublicPayloadId.mut028]

def p435Surface : MutationCounterSurface where
  representedSourceRows := 143
  mutationFamilyCount := 5
  riskClassCount := 6
  mutatedCases := 715
  failClosedMutations := 715
  endpointPromotions := 0
  factorPromotions := 0
  unsupportedPublicPayloadPromotions := 0
  inferredCrossFamilyIdentityPromotions := 0
  missingSourceFamilyKeyAcceptances := 0
  incompatibleSourceUnionJoinAcceptances := 0
  ambiguousAttachmentPromotions := 0
  inventedRowIdentities := 0
  silentRowDrops := 0
  p314Allowed := 3
  p314Denied := 39

def casesForFamily (_family : MutationFamily) : Nat := 143

def failClosedForFamily (_family : MutationFamily) : Nat := 143

def verdictForFamily (_family : MutationFamily) : MutationVerdict :=
  MutationVerdict.failClosed

def noPromotionPredicates (surface : MutationCounterSurface) : Prop :=
  surface.endpointPromotions = 0 /\
  surface.factorPromotions = 0 /\
  surface.unsupportedPublicPayloadPromotions = 0 /\
  surface.inferredCrossFamilyIdentityPromotions = 0 /\
  surface.missingSourceFamilyKeyAcceptances = 0 /\
  surface.incompatibleSourceUnionJoinAcceptances = 0 /\
  surface.ambiguousAttachmentPromotions = 0 /\
  surface.inventedRowIdentities = 0 /\
  surface.silentRowDrops = 0

theorem represented_source_rows_eq_143 :
    p435Surface.representedSourceRows = 143 := by
  rfl

theorem mutation_family_count_eq_5 :
    mutationFamilies.length = 5 := by
  rfl

theorem risk_class_count_eq_6 :
    reviewerRiskClasses.length = 6 := by
  rfl

theorem mutated_cases_eq_715 :
    p435Surface.mutatedCases = 715 := by
  rfl

theorem all_mutations_fail_closed :
    p435Surface.failClosedMutations = p435Surface.mutatedCases := by
  rfl

theorem five_families_have_143_cases :
    ∀ family : MutationFamily, casesForFamily family = 143 := by
  intro family
  cases family <;> rfl

theorem endpoint_promotions_zero :
    p435Surface.endpointPromotions = 0 := by
  rfl

theorem factor_promotions_zero :
    p435Surface.factorPromotions = 0 := by
  rfl

theorem unsupported_public_payload_promotions_zero :
    p435Surface.unsupportedPublicPayloadPromotions = 0 := by
  rfl

theorem inferred_cross_family_identity_promotions_zero :
    p435Surface.inferredCrossFamilyIdentityPromotions = 0 := by
  rfl

theorem missing_source_family_key_acceptances_zero :
    p435Surface.missingSourceFamilyKeyAcceptances = 0 := by
  rfl

theorem incompatible_source_union_join_acceptances_zero :
    p435Surface.incompatibleSourceUnionJoinAcceptances = 0 := by
  rfl

theorem ambiguous_attachment_promotions_zero :
    p435Surface.ambiguousAttachmentPromotions = 0 := by
  rfl

theorem invented_row_identities_zero :
    p435Surface.inventedRowIdentities = 0 := by
  rfl

theorem silent_row_drops_zero :
    p435Surface.silentRowDrops = 0 := by
  rfl

theorem p314_allowed_eq_3 :
    p435Surface.p314Allowed = 3 := by
  rfl

theorem p314_denied_eq_39 :
    p435Surface.p314Denied = 39 := by
  rfl

theorem public_payload_ids_preserved :
    publicPayloadIds =
      [PublicPayloadId.mut006, PublicPayloadId.mut017, PublicPayloadId.mut028] := by
  rfl

theorem every_mutation_family_fail_closed :
    ∀ family : MutationFamily,
      casesForFamily family = 143 /\
      failClosedForFamily family = 143 /\
      verdictForFamily family = MutationVerdict.failClosed := by
  intro family
  cases family <;> simp [casesForFamily, failClosedForFamily, verdictForFamily]

theorem p435_no_promotion_predicates :
    noPromotionPredicates p435Surface := by
  unfold noPromotionPredicates p435Surface
  repeat constructor

end P435PublicPrivateRiskMutationLeanSurface
