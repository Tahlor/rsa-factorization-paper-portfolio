import Std

namespace P250PrimeLatticeMutationGuard

inductive MutationLabel where
  | aggregate_only
  | replay_field_missing
  | relation_scarcity_blocker
  | rank_threshold_only
  | endpoint_payload_deleted
  | nontrivial_gcd_endpoint
  | replayable_relation_endpoint
  | unsupported_lattice_endpoint
  deriving DecidableEq, Repr

inductive MutationPermission where
  | denied
  | finite_predecessor_endpoint
  deriving DecidableEq, Repr

structure MutationEvidence where
  label : MutationLabel
  endpointPayloadRetained : Bool
  replayFieldsRetained : Bool
  predecessorRetained : Bool
  deriving Repr

def labelAdmitsPositiveEndpoint : MutationLabel -> Bool
  | .nontrivial_gcd_endpoint => true
  | .replayable_relation_endpoint => true
  | .aggregate_only => false
  | .replay_field_missing => false
  | .relation_scarcity_blocker => false
  | .rank_threshold_only => false
  | .endpoint_payload_deleted => false
  | .unsupported_lattice_endpoint => false

def permissionFor (row : MutationEvidence) : MutationPermission :=
  if row.predecessorRetained
      && row.endpointPayloadRetained
      && row.replayFieldsRetained
      && labelAdmitsPositiveEndpoint row.label then
    .finite_predecessor_endpoint
  else
    .denied

def EndpointPermissionEvidence (row : MutationEvidence) : Prop :=
  permissionFor row = .finite_predecessor_endpoint

def FactorCertificateEvidence (row : MutationEvidence) : Prop :=
  permissionFor row = .finite_predecessor_endpoint

def FinitePredecessorControl (row : MutationEvidence) : Prop :=
  row.predecessorRetained = true
    /\ (row.label = .nontrivial_gcd_endpoint
      \/ row.label = .replayable_relation_endpoint)

theorem allowed_permission_requires_retained_positive_endpoint
    (row : MutationEvidence) :
    EndpointPermissionEvidence row ->
      row.predecessorRetained = true
        /\ row.endpointPayloadRetained = true
        /\ row.replayFieldsRetained = true
        /\ (row.label = .nontrivial_gcd_endpoint
          \/ row.label = .replayable_relation_endpoint) := by
  cases row with
  | mk label endpointPayloadRetained replayFieldsRetained predecessorRetained =>
    cases label <;> cases endpointPayloadRetained <;>
      cases replayFieldsRetained <;> cases predecessorRetained <;>
      intro h <;>
      simp [EndpointPermissionEvidence, permissionFor,
        labelAdmitsPositiveEndpoint] at h ⊢

theorem factor_certificate_requires_retained_positive_endpoint
    (row : MutationEvidence) :
    FactorCertificateEvidence row ->
      row.predecessorRetained = true
        /\ row.endpointPayloadRetained = true
        /\ row.replayFieldsRetained = true
        /\ (row.label = .nontrivial_gcd_endpoint
          \/ row.label = .replayable_relation_endpoint) := by
  cases row with
  | mk label endpointPayloadRetained replayFieldsRetained predecessorRetained =>
    cases label <;> cases endpointPayloadRetained <;>
      cases replayFieldsRetained <;> cases predecessorRetained <;>
      intro h <;>
      simp [FactorCertificateEvidence, permissionFor,
        labelAdmitsPositiveEndpoint] at h ⊢

theorem aggregate_only_endpoint_denied
    (endpointPayloadRetained replayFieldsRetained predecessorRetained : Bool) :
    ¬ EndpointPermissionEvidence
      { label := .aggregate_only,
        endpointPayloadRetained := endpointPayloadRetained,
        replayFieldsRetained := replayFieldsRetained,
        predecessorRetained := predecessorRetained } := by
  intro h
  cases endpointPayloadRetained <;> cases replayFieldsRetained <;>
    cases predecessorRetained <;>
    simp [EndpointPermissionEvidence, permissionFor,
      labelAdmitsPositiveEndpoint] at h

theorem aggregate_only_factor_certificate_denied
    (endpointPayloadRetained replayFieldsRetained predecessorRetained : Bool) :
    ¬ FactorCertificateEvidence
      { label := .aggregate_only,
        endpointPayloadRetained := endpointPayloadRetained,
        replayFieldsRetained := replayFieldsRetained,
        predecessorRetained := predecessorRetained } := by
  intro h
  cases endpointPayloadRetained <;> cases replayFieldsRetained <;>
    cases predecessorRetained <;>
    simp [FactorCertificateEvidence, permissionFor,
      labelAdmitsPositiveEndpoint] at h

theorem replay_field_missing_endpoint_denied
    (endpointPayloadRetained replayFieldsRetained predecessorRetained : Bool) :
    ¬ EndpointPermissionEvidence
      { label := .replay_field_missing,
        endpointPayloadRetained := endpointPayloadRetained,
        replayFieldsRetained := replayFieldsRetained,
        predecessorRetained := predecessorRetained } := by
  intro h
  cases endpointPayloadRetained <;> cases replayFieldsRetained <;>
    cases predecessorRetained <;>
    simp [EndpointPermissionEvidence, permissionFor,
      labelAdmitsPositiveEndpoint] at h

theorem replay_field_missing_factor_certificate_denied
    (endpointPayloadRetained replayFieldsRetained predecessorRetained : Bool) :
    ¬ FactorCertificateEvidence
      { label := .replay_field_missing,
        endpointPayloadRetained := endpointPayloadRetained,
        replayFieldsRetained := replayFieldsRetained,
        predecessorRetained := predecessorRetained } := by
  intro h
  cases endpointPayloadRetained <;> cases replayFieldsRetained <;>
    cases predecessorRetained <;>
    simp [FactorCertificateEvidence, permissionFor,
      labelAdmitsPositiveEndpoint] at h

theorem relation_scarcity_blocker_endpoint_denied
    (endpointPayloadRetained replayFieldsRetained predecessorRetained : Bool) :
    ¬ EndpointPermissionEvidence
      { label := .relation_scarcity_blocker,
        endpointPayloadRetained := endpointPayloadRetained,
        replayFieldsRetained := replayFieldsRetained,
        predecessorRetained := predecessorRetained } := by
  intro h
  cases endpointPayloadRetained <;> cases replayFieldsRetained <;>
    cases predecessorRetained <;>
    simp [EndpointPermissionEvidence, permissionFor,
      labelAdmitsPositiveEndpoint] at h

theorem relation_scarcity_blocker_factor_certificate_denied
    (endpointPayloadRetained replayFieldsRetained predecessorRetained : Bool) :
    ¬ FactorCertificateEvidence
      { label := .relation_scarcity_blocker,
        endpointPayloadRetained := endpointPayloadRetained,
        replayFieldsRetained := replayFieldsRetained,
        predecessorRetained := predecessorRetained } := by
  intro h
  cases endpointPayloadRetained <;> cases replayFieldsRetained <;>
    cases predecessorRetained <;>
    simp [FactorCertificateEvidence, permissionFor,
      labelAdmitsPositiveEndpoint] at h

theorem rank_threshold_only_endpoint_denied
    (endpointPayloadRetained replayFieldsRetained predecessorRetained : Bool) :
    ¬ EndpointPermissionEvidence
      { label := .rank_threshold_only,
        endpointPayloadRetained := endpointPayloadRetained,
        replayFieldsRetained := replayFieldsRetained,
        predecessorRetained := predecessorRetained } := by
  intro h
  cases endpointPayloadRetained <;> cases replayFieldsRetained <;>
    cases predecessorRetained <;>
    simp [EndpointPermissionEvidence, permissionFor,
      labelAdmitsPositiveEndpoint] at h

theorem rank_threshold_only_factor_certificate_denied
    (endpointPayloadRetained replayFieldsRetained predecessorRetained : Bool) :
    ¬ FactorCertificateEvidence
      { label := .rank_threshold_only,
        endpointPayloadRetained := endpointPayloadRetained,
        replayFieldsRetained := replayFieldsRetained,
        predecessorRetained := predecessorRetained } := by
  intro h
  cases endpointPayloadRetained <;> cases replayFieldsRetained <;>
    cases predecessorRetained <;>
    simp [FactorCertificateEvidence, permissionFor,
      labelAdmitsPositiveEndpoint] at h

theorem endpoint_payload_deleted_endpoint_denied
    (endpointPayloadRetained replayFieldsRetained predecessorRetained : Bool) :
    ¬ EndpointPermissionEvidence
      { label := .endpoint_payload_deleted,
        endpointPayloadRetained := endpointPayloadRetained,
        replayFieldsRetained := replayFieldsRetained,
        predecessorRetained := predecessorRetained } := by
  intro h
  cases endpointPayloadRetained <;> cases replayFieldsRetained <;>
    cases predecessorRetained <;>
    simp [EndpointPermissionEvidence, permissionFor,
      labelAdmitsPositiveEndpoint] at h

theorem endpoint_payload_deleted_factor_certificate_denied
    (endpointPayloadRetained replayFieldsRetained predecessorRetained : Bool) :
    ¬ FactorCertificateEvidence
      { label := .endpoint_payload_deleted,
        endpointPayloadRetained := endpointPayloadRetained,
        replayFieldsRetained := replayFieldsRetained,
        predecessorRetained := predecessorRetained } := by
  intro h
  cases endpointPayloadRetained <;> cases replayFieldsRetained <;>
    cases predecessorRetained <;>
    simp [FactorCertificateEvidence, permissionFor,
      labelAdmitsPositiveEndpoint] at h

theorem unsupported_lattice_endpoint_endpoint_denied
    (endpointPayloadRetained replayFieldsRetained predecessorRetained : Bool) :
    ¬ EndpointPermissionEvidence
      { label := .unsupported_lattice_endpoint,
        endpointPayloadRetained := endpointPayloadRetained,
        replayFieldsRetained := replayFieldsRetained,
        predecessorRetained := predecessorRetained } := by
  intro h
  cases endpointPayloadRetained <;> cases replayFieldsRetained <;>
    cases predecessorRetained <;>
    simp [EndpointPermissionEvidence, permissionFor,
      labelAdmitsPositiveEndpoint] at h

theorem unsupported_lattice_endpoint_factor_certificate_denied
    (endpointPayloadRetained replayFieldsRetained predecessorRetained : Bool) :
    ¬ FactorCertificateEvidence
      { label := .unsupported_lattice_endpoint,
        endpointPayloadRetained := endpointPayloadRetained,
        replayFieldsRetained := replayFieldsRetained,
        predecessorRetained := predecessorRetained } := by
  intro h
  cases endpointPayloadRetained <;> cases replayFieldsRetained <;>
    cases predecessorRetained <;>
    simp [FactorCertificateEvidence, permissionFor,
      labelAdmitsPositiveEndpoint] at h

theorem endpoint_payload_absent_endpoint_denied
    (label : MutationLabel)
    (replayFieldsRetained predecessorRetained : Bool) :
    ¬ EndpointPermissionEvidence
      { label := label,
        endpointPayloadRetained := false,
        replayFieldsRetained := replayFieldsRetained,
        predecessorRetained := predecessorRetained } := by
  intro h
  cases label <;> cases replayFieldsRetained <;> cases predecessorRetained <;>
    simp [EndpointPermissionEvidence, permissionFor,
      labelAdmitsPositiveEndpoint] at h

theorem endpoint_payload_absent_factor_certificate_denied
    (label : MutationLabel)
    (replayFieldsRetained predecessorRetained : Bool) :
    ¬ FactorCertificateEvidence
      { label := label,
        endpointPayloadRetained := false,
        replayFieldsRetained := replayFieldsRetained,
        predecessorRetained := predecessorRetained } := by
  intro h
  cases label <;> cases replayFieldsRetained <;> cases predecessorRetained <;>
    simp [FactorCertificateEvidence, permissionFor,
      labelAdmitsPositiveEndpoint] at h

theorem positive_controls_are_finite_predecessor_evidence
    (row : MutationEvidence) :
    EndpointPermissionEvidence row -> FinitePredecessorControl row := by
  cases row with
  | mk label endpointPayloadRetained replayFieldsRetained predecessorRetained =>
    cases label <;> cases endpointPayloadRetained <;>
      cases replayFieldsRetained <;> cases predecessorRetained <;>
      intro h <;>
      simp [EndpointPermissionEvidence, FinitePredecessorControl,
        permissionFor, labelAdmitsPositiveEndpoint] at h ⊢

theorem factor_certificate_positive_controls_are_finite_predecessor_evidence
    (row : MutationEvidence) :
    FactorCertificateEvidence row -> FinitePredecessorControl row := by
  cases row with
  | mk label endpointPayloadRetained replayFieldsRetained predecessorRetained =>
    cases label <;> cases endpointPayloadRetained <;>
      cases replayFieldsRetained <;> cases predecessorRetained <;>
      intro h <;>
      simp [FactorCertificateEvidence, FinitePredecessorControl,
        permissionFor, labelAdmitsPositiveEndpoint] at h ⊢

def retainedNontrivialGcdEndpoint : MutationEvidence :=
  { label := .nontrivial_gcd_endpoint,
    endpointPayloadRetained := true,
    replayFieldsRetained := true,
    predecessorRetained := true }

def retainedReplayableRelationEndpoint : MutationEvidence :=
  { label := .replayable_relation_endpoint,
    endpointPayloadRetained := true,
    replayFieldsRetained := true,
    predecessorRetained := true }

theorem retained_nontrivial_gcd_endpoint_allowed :
    EndpointPermissionEvidence retainedNontrivialGcdEndpoint := by
  rfl

theorem retained_replayable_relation_endpoint_allowed :
    EndpointPermissionEvidence retainedReplayableRelationEndpoint := by
  rfl

end P250PrimeLatticeMutationGuard
