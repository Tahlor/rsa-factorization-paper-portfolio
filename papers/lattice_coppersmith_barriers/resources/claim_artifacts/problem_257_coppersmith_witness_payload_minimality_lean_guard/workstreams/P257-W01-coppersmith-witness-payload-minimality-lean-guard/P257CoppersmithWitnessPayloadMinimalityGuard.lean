import Std

namespace P257

inductive Constructor where
  | no_leak_rewrite_only
  | template_source_declared
  | monomial_budget_only
  | witness_source_declared
  | explicit_witness_deleted
  | endpoint_payload_deleted
  | endpoint_certificate_present
  | root_recovery_ready
  | unsupported_coppersmith_public_claim
  deriving DecidableEq, Repr

structure Evidence where
  label : Constructor
  endpointCertificatePresent : Bool
  rootRecoveryWitnessReady : Bool
  deriving DecidableEq, Repr

def EndpointEvidenceAllowed (e : Evidence) : Prop :=
  e.endpointCertificatePresent = true ∧ e.rootRecoveryWitnessReady = true

def RootRecoveryEvidenceAllowed (e : Evidence) : Prop :=
  e.endpointCertificatePresent = true ∧ e.rootRecoveryWitnessReady = true

def StandaloneEvidence (c : Constructor) : Evidence :=
  { label := c, endpointCertificatePresent := false, rootRecoveryWitnessReady := false }

def DeniedStandaloneLabel : Constructor -> Prop
  | .no_leak_rewrite_only => True
  | .template_source_declared => True
  | .monomial_budget_only => True
  | .witness_source_declared => True
  | .explicit_witness_deleted => True
  | .endpoint_payload_deleted => True
  | .unsupported_coppersmith_public_claim => True
  | .endpoint_certificate_present => False
  | .root_recovery_ready => False

theorem no_leak_rewrite_only_denied_endpoint :
    ¬ EndpointEvidenceAllowed (StandaloneEvidence Constructor.no_leak_rewrite_only) := by
  simp [EndpointEvidenceAllowed, StandaloneEvidence]

theorem no_leak_rewrite_only_denied_root :
    ¬ RootRecoveryEvidenceAllowed (StandaloneEvidence Constructor.no_leak_rewrite_only) := by
  simp [RootRecoveryEvidenceAllowed, StandaloneEvidence]

theorem template_source_declared_denied_endpoint :
    ¬ EndpointEvidenceAllowed (StandaloneEvidence Constructor.template_source_declared) := by
  simp [EndpointEvidenceAllowed, StandaloneEvidence]

theorem template_source_declared_denied_root :
    ¬ RootRecoveryEvidenceAllowed (StandaloneEvidence Constructor.template_source_declared) := by
  simp [RootRecoveryEvidenceAllowed, StandaloneEvidence]

theorem monomial_budget_only_denied_endpoint :
    ¬ EndpointEvidenceAllowed (StandaloneEvidence Constructor.monomial_budget_only) := by
  simp [EndpointEvidenceAllowed, StandaloneEvidence]

theorem monomial_budget_only_denied_root :
    ¬ RootRecoveryEvidenceAllowed (StandaloneEvidence Constructor.monomial_budget_only) := by
  simp [RootRecoveryEvidenceAllowed, StandaloneEvidence]

theorem witness_source_declared_denied_endpoint :
    ¬ EndpointEvidenceAllowed (StandaloneEvidence Constructor.witness_source_declared) := by
  simp [EndpointEvidenceAllowed, StandaloneEvidence]

theorem witness_source_declared_denied_root :
    ¬ RootRecoveryEvidenceAllowed (StandaloneEvidence Constructor.witness_source_declared) := by
  simp [RootRecoveryEvidenceAllowed, StandaloneEvidence]

theorem explicit_witness_deleted_denied_endpoint :
    ¬ EndpointEvidenceAllowed (StandaloneEvidence Constructor.explicit_witness_deleted) := by
  simp [EndpointEvidenceAllowed, StandaloneEvidence]

theorem explicit_witness_deleted_denied_root :
    ¬ RootRecoveryEvidenceAllowed (StandaloneEvidence Constructor.explicit_witness_deleted) := by
  simp [RootRecoveryEvidenceAllowed, StandaloneEvidence]

theorem endpoint_payload_deleted_denied_endpoint :
    ¬ EndpointEvidenceAllowed (StandaloneEvidence Constructor.endpoint_payload_deleted) := by
  simp [EndpointEvidenceAllowed, StandaloneEvidence]

theorem endpoint_payload_deleted_denied_root :
    ¬ RootRecoveryEvidenceAllowed (StandaloneEvidence Constructor.endpoint_payload_deleted) := by
  simp [RootRecoveryEvidenceAllowed, StandaloneEvidence]

theorem unsupported_coppersmith_public_claim_denied_endpoint :
    ¬ EndpointEvidenceAllowed
      (StandaloneEvidence Constructor.unsupported_coppersmith_public_claim) := by
  simp [EndpointEvidenceAllowed, StandaloneEvidence]

theorem unsupported_coppersmith_public_claim_denied_root :
    ¬ RootRecoveryEvidenceAllowed
      (StandaloneEvidence Constructor.unsupported_coppersmith_public_claim) := by
  simp [RootRecoveryEvidenceAllowed, StandaloneEvidence]

theorem denied_standalone_label_not_endpoint_evidence
    (c : Constructor) :
    DeniedStandaloneLabel c -> ¬ EndpointEvidenceAllowed (StandaloneEvidence c) := by
  cases c <;> simp [DeniedStandaloneLabel, EndpointEvidenceAllowed, StandaloneEvidence]

theorem denied_standalone_label_not_root_recovery_evidence
    (c : Constructor) :
    DeniedStandaloneLabel c -> ¬ RootRecoveryEvidenceAllowed (StandaloneEvidence c) := by
  cases c <;> simp [DeniedStandaloneLabel, RootRecoveryEvidenceAllowed, StandaloneEvidence]

theorem endpoint_evidence_requires_endpoint_certificate
    (e : Evidence) :
    EndpointEvidenceAllowed e -> e.endpointCertificatePresent = true := by
  intro h
  exact h.left

theorem endpoint_evidence_requires_root_recovery_witness
    (e : Evidence) :
    EndpointEvidenceAllowed e -> e.rootRecoveryWitnessReady = true := by
  intro h
  exact h.right

theorem root_recovery_evidence_requires_endpoint_certificate
    (e : Evidence) :
    RootRecoveryEvidenceAllowed e -> e.endpointCertificatePresent = true := by
  intro h
  exact h.left

theorem root_recovery_evidence_requires_root_recovery_witness
    (e : Evidence) :
    RootRecoveryEvidenceAllowed e -> e.rootRecoveryWitnessReady = true := by
  intro h
  exact h.right

theorem endpoint_evidence_allowed_iff_both_retained
    (e : Evidence) :
    EndpointEvidenceAllowed e ↔
      e.endpointCertificatePresent = true ∧ e.rootRecoveryWitnessReady = true := by
  rfl

theorem root_recovery_evidence_allowed_iff_both_retained
    (e : Evidence) :
    RootRecoveryEvidenceAllowed e ↔
      e.endpointCertificatePresent = true ∧ e.rootRecoveryWitnessReady = true := by
  rfl

end P257
