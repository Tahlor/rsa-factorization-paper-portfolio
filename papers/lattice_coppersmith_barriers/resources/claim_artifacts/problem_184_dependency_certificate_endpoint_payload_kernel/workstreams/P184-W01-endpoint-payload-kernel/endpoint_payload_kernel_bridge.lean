import Std

namespace P184EndpointPayloadKernel

inductive Constructor where
  | finite_dependency
  | supplied_mask_minimal
  | endpoint_payload_present
  | relation_payload_join
  | dependency_contract_satisfied
  | endpoint_permission
  | public_discovery_denied
  | unsupported_dependency_endpoint
  | endpoint_payload_missing
  | relation_join_without_strict_replay
  | source_drift_or_unknown
deriving DecidableEq, Repr

inductive Permission where
  | allow_endpoint_payload_kernel
  | deny_endpoint_payload_kernel
deriving DecidableEq, Repr

structure EvidenceRow where
  constructor : Constructor
  retained_dependency_or_relation_evidence : Bool
  endpoint_payload_accepted : Bool
  endpoint_nontriviality_accepted : Bool
  exact_join_provenance_retained : Bool
  predecessor_endpoint_permission_allows : Bool
  inherited_drift_zero : Bool
deriving Repr

def deniedConstructor : Constructor -> Bool
  | .finite_dependency => true
  | .supplied_mask_minimal => true
  | .endpoint_payload_present => false
  | .relation_payload_join => false
  | .dependency_contract_satisfied => false
  | .endpoint_permission => false
  | .public_discovery_denied => true
  | .unsupported_dependency_endpoint => true
  | .endpoint_payload_missing => true
  | .relation_join_without_strict_replay => true
  | .source_drift_or_unknown => true

def permissionOfRow (r : EvidenceRow) : Permission :=
  if deniedConstructor r.constructor then
    .deny_endpoint_payload_kernel
  else if r.retained_dependency_or_relation_evidence
      && r.endpoint_payload_accepted
      && r.endpoint_nontriviality_accepted
      && r.exact_join_provenance_retained
      && r.predecessor_endpoint_permission_allows
      && r.inherited_drift_zero then
    .allow_endpoint_payload_kernel
  else
    .deny_endpoint_payload_kernel

def IsAllowed (p : Permission) : Prop :=
  p = .allow_endpoint_payload_kernel

theorem suppliedMaskOnlyDenied
    (r : EvidenceRow) (h : r.constructor = .supplied_mask_minimal) :
    permissionOfRow r = .deny_endpoint_payload_kernel := by
  cases r
  subst h
  simp [permissionOfRow, deniedConstructor]

theorem publicDiscoveryOnlyDenied
    (r : EvidenceRow) (h : r.constructor = .public_discovery_denied) :
    permissionOfRow r = .deny_endpoint_payload_kernel := by
  cases r
  subst h
  simp [permissionOfRow, deniedConstructor]

theorem unsupportedEndpointDenied
    (r : EvidenceRow) (h : r.constructor = .unsupported_dependency_endpoint) :
    permissionOfRow r = .deny_endpoint_payload_kernel := by
  cases r
  subst h
  simp [permissionOfRow, deniedConstructor]

theorem endpointPayloadMissingDenied
    (r : EvidenceRow) (h : r.constructor = .endpoint_payload_missing) :
    permissionOfRow r = .deny_endpoint_payload_kernel := by
  cases r
  subst h
  simp [permissionOfRow, deniedConstructor]

theorem relationJoinWithoutStrictReplayDenied
    (r : EvidenceRow) (h : r.constructor = .relation_join_without_strict_replay) :
    permissionOfRow r = .deny_endpoint_payload_kernel := by
  cases r
  subst h
  simp [permissionOfRow, deniedConstructor]

theorem driftOrUnknownDenied
    (r : EvidenceRow) (h : r.constructor = .source_drift_or_unknown) :
    permissionOfRow r = .deny_endpoint_payload_kernel := by
  cases r
  subst h
  simp [permissionOfRow, deniedConstructor]

theorem allowedEndpointPayloadKernelHasEvidence
    (r : EvidenceRow)
    (h : permissionOfRow r = .allow_endpoint_payload_kernel) :
    r.retained_dependency_or_relation_evidence = true
      ∧ r.endpoint_payload_accepted = true
      ∧ r.endpoint_nontriviality_accepted = true
      ∧ r.exact_join_provenance_retained = true
      ∧ r.predecessor_endpoint_permission_allows = true
      ∧ r.inherited_drift_zero = true := by
  cases r
  case mk c retained payload nontrivial joined predecessor drift =>
    cases c <;> cases retained <;> cases payload <;> cases nontrivial <;>
      cases joined <;> cases predecessor <;> cases drift <;>
      simp [permissionOfRow, deniedConstructor] at h ⊢

def constructorVocabularyWitness : List Constructor := [
  .finite_dependency,
  .supplied_mask_minimal,
  .endpoint_payload_present,
  .relation_payload_join,
  .dependency_contract_satisfied,
  .endpoint_permission,
  .public_discovery_denied,
  .unsupported_dependency_endpoint,
  .endpoint_payload_missing,
  .relation_join_without_strict_replay,
  .source_drift_or_unknown
]

theorem constructorVocabularyWitness_length :
    constructorVocabularyWitness.length = 11 := by
  native_decide

end P184EndpointPayloadKernel
