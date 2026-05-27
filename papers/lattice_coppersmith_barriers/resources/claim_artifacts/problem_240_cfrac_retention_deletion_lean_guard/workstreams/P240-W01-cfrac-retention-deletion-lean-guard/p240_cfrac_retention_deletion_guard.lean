import Std

namespace P240

inductive EvidenceAtom where
  | recurrence_retained
  | recurrence_deleted
  | certificate_retained
  | certificate_deleted
  | endpoint_payload_present
  | positive_constructor_absent
  | unsupported_cfrac_public_claim
  | malformed_or_drift_or_unknown
  deriving DecidableEq, Repr

structure DeletionGuardEvidence where
  retained_convergent_field : Bool
  recurrence_retained : Bool
  recurrence_deleted : Bool
  certificate_retained : Bool
  certificate_deleted : Bool
  endpoint_payload_present : Bool
  positive_constructor_absent : Bool
  clean_provenance : Bool
  unsupported_cfrac_public_claim : Bool
  malformed_or_drift_or_unknown : Bool
  deriving DecidableEq, Repr

def HasRetainedSourceEvidence (e : DeletionGuardEvidence) : Prop :=
  e.retained_convergent_field = true ∨ e.recurrence_retained = true

def NoDeletionBlocker (e : DeletionGuardEvidence) : Prop :=
  e.recurrence_deleted = false ∧ e.certificate_deleted = false

def NoFailClosedBlocker (e : DeletionGuardEvidence) : Prop :=
  e.unsupported_cfrac_public_claim = false ∧
  NoDeletionBlocker e ∧
  e.malformed_or_drift_or_unknown = false

def PublicCfracClaimSupported (e : DeletionGuardEvidence) : Prop :=
  HasRetainedSourceEvidence e ∧
  e.certificate_retained = true ∧
  e.endpoint_payload_present = true ∧
  e.clean_provenance = true ∧
  NoFailClosedBlocker e

def completeRetainedEndpointEvidence : DeletionGuardEvidence :=
  { retained_convergent_field := true,
    recurrence_retained := false,
    recurrence_deleted := false,
    certificate_retained := true,
    certificate_deleted := false,
    endpoint_payload_present := true,
    positive_constructor_absent := false,
    clean_provenance := true,
    unsupported_cfrac_public_claim := false,
    malformed_or_drift_or_unknown := false }

def recurrenceDeletedRow : DeletionGuardEvidence :=
  { completeRetainedEndpointEvidence with
    retained_convergent_field := false,
    recurrence_retained := false,
    recurrence_deleted := true,
    certificate_retained := false,
    endpoint_payload_present := false,
    unsupported_cfrac_public_claim := true }

def certificateDeletedRow : DeletionGuardEvidence :=
  { completeRetainedEndpointEvidence with
    retained_convergent_field := false,
    recurrence_retained := false,
    certificate_retained := false,
    certificate_deleted := true,
    positive_constructor_absent := true,
    unsupported_cfrac_public_claim := true }

def unsupportedPublicClaimRow : DeletionGuardEvidence :=
  { completeRetainedEndpointEvidence with
    unsupported_cfrac_public_claim := true }

def missingEndpointPayloadRow : DeletionGuardEvidence :=
  { completeRetainedEndpointEvidence with
    endpoint_payload_present := false,
    positive_constructor_absent := true }

def missingRetainedCertificateRow : DeletionGuardEvidence :=
  { completeRetainedEndpointEvidence with
    certificate_retained := false }

def malformedOrDriftRow : DeletionGuardEvidence :=
  { completeRetainedEndpointEvidence with
    malformed_or_drift_or_unknown := true }

theorem complete_retained_endpoint_supported :
    PublicCfracClaimSupported completeRetainedEndpointEvidence := by
  simp [PublicCfracClaimSupported, HasRetainedSourceEvidence,
    NoFailClosedBlocker, NoDeletionBlocker, completeRetainedEndpointEvidence]

theorem publicClaim_requires_retained_source_evidence
    (e : DeletionGuardEvidence) (h : PublicCfracClaimSupported e) :
    HasRetainedSourceEvidence e := by
  exact h.1

theorem publicClaim_requires_retained_certificate
    (e : DeletionGuardEvidence) (h : PublicCfracClaimSupported e) :
    e.certificate_retained = true := by
  exact h.2.1

theorem publicClaim_requires_endpoint_payload
    (e : DeletionGuardEvidence) (h : PublicCfracClaimSupported e) :
    e.endpoint_payload_present = true := by
  exact h.2.2.1

theorem recurrenceDeleted_denied
    (e : DeletionGuardEvidence)
    (h_deleted : e.recurrence_deleted = true) :
    ¬ PublicCfracClaimSupported e := by
  intro h
  have blockers : NoFailClosedBlocker e := h.2.2.2.2
  have no_deleted : NoDeletionBlocker e := blockers.2.1
  have h_false : e.recurrence_deleted = false := no_deleted.1
  rw [h_deleted] at h_false
  cases h_false

theorem certificateDeleted_denied
    (e : DeletionGuardEvidence)
    (h_deleted : e.certificate_deleted = true) :
    ¬ PublicCfracClaimSupported e := by
  intro h
  have blockers : NoFailClosedBlocker e := h.2.2.2.2
  have no_deleted : NoDeletionBlocker e := blockers.2.1
  have h_false : e.certificate_deleted = false := no_deleted.2
  rw [h_deleted] at h_false
  cases h_false

theorem unsupportedPublicCfracClaim_denied
    (e : DeletionGuardEvidence)
    (h_unsupported : e.unsupported_cfrac_public_claim = true) :
    ¬ PublicCfracClaimSupported e := by
  intro h
  have blockers : NoFailClosedBlocker e := h.2.2.2.2
  have h_false : e.unsupported_cfrac_public_claim = false := blockers.1
  rw [h_unsupported] at h_false
  cases h_false

theorem missingEndpointPayload_denied
    (e : DeletionGuardEvidence)
    (h_payload : e.endpoint_payload_present = false) :
    ¬ PublicCfracClaimSupported e := by
  intro h
  have h_true : e.endpoint_payload_present = true := h.2.2.1
  rw [h_payload] at h_true
  cases h_true

theorem missingRetainedCertificate_denied
    (e : DeletionGuardEvidence)
    (h_certificate : e.certificate_retained = false) :
    ¬ PublicCfracClaimSupported e := by
  intro h
  have h_true : e.certificate_retained = true := h.2.1
  rw [h_certificate] at h_true
  cases h_true

theorem malformedOrDriftOrUnknown_denied
    (e : DeletionGuardEvidence)
    (h_bad : e.malformed_or_drift_or_unknown = true) :
    ¬ PublicCfracClaimSupported e := by
  intro h
  have blockers : NoFailClosedBlocker e := h.2.2.2.2
  have h_false : e.malformed_or_drift_or_unknown = false := blockers.2.2
  rw [h_bad] at h_false
  cases h_false

theorem positiveConstructorAbsenceWithoutEndpointPayload_denied
    (e : DeletionGuardEvidence)
    (_h_absent : e.positive_constructor_absent = true)
    (h_payload : e.endpoint_payload_present = false) :
    ¬ PublicCfracClaimSupported e := by
  exact missingEndpointPayload_denied e h_payload

theorem recurrenceDeletedExample_denied :
    ¬ PublicCfracClaimSupported recurrenceDeletedRow := by
  exact recurrenceDeleted_denied recurrenceDeletedRow rfl

theorem certificateDeletedExample_denied :
    ¬ PublicCfracClaimSupported certificateDeletedRow := by
  exact certificateDeleted_denied certificateDeletedRow rfl

theorem unsupportedPublicClaimExample_denied :
    ¬ PublicCfracClaimSupported unsupportedPublicClaimRow := by
  exact unsupportedPublicCfracClaim_denied unsupportedPublicClaimRow rfl

theorem missingEndpointPayloadExample_denied :
    ¬ PublicCfracClaimSupported missingEndpointPayloadRow := by
  exact missingEndpointPayload_denied missingEndpointPayloadRow rfl

theorem missingRetainedCertificateExample_denied :
    ¬ PublicCfracClaimSupported missingRetainedCertificateRow := by
  exact missingRetainedCertificate_denied missingRetainedCertificateRow rfl

theorem malformedOrDriftExample_denied :
    ¬ PublicCfracClaimSupported malformedOrDriftRow := by
  exact malformedOrDriftOrUnknown_denied malformedOrDriftRow rfl

theorem positiveConstructorAbsenceWithoutEndpointPayloadExample_denied :
    ¬ PublicCfracClaimSupported missingEndpointPayloadRow := by
  exact positiveConstructorAbsenceWithoutEndpointPayload_denied
    missingEndpointPayloadRow rfl rfl

end P240
