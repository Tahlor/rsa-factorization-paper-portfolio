import Std

namespace P142ReplayFieldObligation

inductive P124Verdict where
  | aggregate_only_no_endpoint
  | retained_rank_threshold_replay
  | endpoint_payload_without_lattice_replay
  | replayable_dependency_endpoint
  | unsupported_lattice_factor_claim
  deriving DecidableEq, Repr

inductive P142Permission where
  | factor_certificate_denied
  | replay_only_denied
  | endpoint_without_replay_denied
  | replayable_endpoint_allowed
  | unsupported_claim_denied
  deriving DecidableEq, Repr

def permissionFor : P124Verdict -> P142Permission
  | .aggregate_only_no_endpoint => .factor_certificate_denied
  | .retained_rank_threshold_replay => .replay_only_denied
  | .endpoint_payload_without_lattice_replay => .endpoint_without_replay_denied
  | .replayable_dependency_endpoint => .replayable_endpoint_allowed
  | .unsupported_lattice_factor_claim => .unsupported_claim_denied

def FactorCertificateAllowed : P142Permission -> Prop
  | .replayable_endpoint_allowed => True
  | .factor_certificate_denied => False
  | .replay_only_denied => False
  | .endpoint_without_replay_denied => False
  | .unsupported_claim_denied => False

def FactorCertificateAllowedFor (verdict : P124Verdict) : Prop :=
  FactorCertificateAllowed (permissionFor verdict)

theorem aggregateOnlyNoEndpoint_denied :
    ¬ FactorCertificateAllowedFor .aggregate_only_no_endpoint := by
  intro h
  exact h

theorem retainedRankThresholdReplay_denied :
    ¬ FactorCertificateAllowedFor .retained_rank_threshold_replay := by
  intro h
  exact h

theorem endpointPayloadWithoutLatticeReplay_denied :
    ¬ FactorCertificateAllowedFor .endpoint_payload_without_lattice_replay := by
  intro h
  exact h

theorem unsupportedLatticeFactorClaim_denied :
    ¬ FactorCertificateAllowedFor .unsupported_lattice_factor_claim := by
  intro h
  exact h

theorem deniedVerdicts_not_factor_certificates (verdict : P124Verdict)
    (h : verdict = .aggregate_only_no_endpoint
      ∨ verdict = .retained_rank_threshold_replay
      ∨ verdict = .endpoint_payload_without_lattice_replay
      ∨ verdict = .unsupported_lattice_factor_claim) :
    ¬ FactorCertificateAllowedFor verdict := by
  intro allowed
  rcases h with hAggregate | hRetained | hEndpoint | hUnsupported
  · subst verdict
    exact allowed
  · subst verdict
    exact allowed
  · subst verdict
    exact allowed
  · subst verdict
    exact allowed

theorem replayableDependencyEndpoint_permission :
    permissionFor .replayable_dependency_endpoint = .replayable_endpoint_allowed := by
  rfl

theorem replayableDependencyEndpoint_finite_permission_example :
    FactorCertificateAllowedFor .replayable_dependency_endpoint := by
  trivial

end P142ReplayFieldObligation
