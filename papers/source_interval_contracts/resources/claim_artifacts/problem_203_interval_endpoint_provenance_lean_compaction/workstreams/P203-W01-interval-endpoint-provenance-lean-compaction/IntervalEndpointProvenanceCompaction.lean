import Std

namespace P203

inductive EndpointConstructor where
  | suppliedClosedInterval
  | finiteCandidateSet
  | positiveWidthDenied
  | sourceOnlyDenied
  | singletonDirectDivisibility
  | endpointPayloadPresent
  | sourceProvenancePresent
  | unsupportedIntervalEndpoint
  | unjoinedFailClosed
deriving DecidableEq, Repr

inductive EndpointEvidence where
  | singletonDirect
  | retainedEndpointPayload
  | retainedSourceProvenance
deriving DecidableEq, Repr

def EndpointPermissionAllowed (c : EndpointConstructor) : Prop :=
  c = EndpointConstructor.singletonDirectDivisibility ∨
    c = EndpointConstructor.endpointPayloadPresent ∨
    c = EndpointConstructor.sourceProvenancePresent

def AcceptedEvidenceFor
    (c : EndpointConstructor) (e : EndpointEvidence) : Prop :=
  (c = EndpointConstructor.singletonDirectDivisibility ∧
      e = EndpointEvidence.singletonDirect) ∨
    (c = EndpointConstructor.endpointPayloadPresent ∧
      e = EndpointEvidence.retainedEndpointPayload) ∨
    (c = EndpointConstructor.sourceProvenancePresent ∧
      e = EndpointEvidence.retainedSourceProvenance)

theorem acceptedEvidence_implies_permission
    (c : EndpointConstructor) (e : EndpointEvidence)
    (h : AcceptedEvidenceFor c e) :
    EndpointPermissionAllowed c := by
  rcases h with h | h | h
  · exact Or.inl h.1
  · exact Or.inr (Or.inl h.1)
  · exact Or.inr (Or.inr h.1)

theorem permission_requires_allowed_constructor
    (c : EndpointConstructor)
    (h : EndpointPermissionAllowed c) :
    c = EndpointConstructor.singletonDirectDivisibility ∨
      c = EndpointConstructor.endpointPayloadPresent ∨
      c = EndpointConstructor.sourceProvenancePresent :=
  h

theorem positiveWidthDenied_rejects_endpoint_permission :
    Not (EndpointPermissionAllowed EndpointConstructor.positiveWidthDenied) := by
  intro h
  rcases h with h | h | h <;> cases h

theorem sourceOnlyDenied_rejects_endpoint_permission :
    Not (EndpointPermissionAllowed EndpointConstructor.sourceOnlyDenied) := by
  intro h
  rcases h with h | h | h <;> cases h

theorem suppliedClosedInterval_rejects_endpoint_permission :
    Not (EndpointPermissionAllowed EndpointConstructor.suppliedClosedInterval) := by
  intro h
  rcases h with h | h | h <;> cases h

theorem finiteCandidateSet_rejects_endpoint_permission :
    Not (EndpointPermissionAllowed EndpointConstructor.finiteCandidateSet) := by
  intro h
  rcases h with h | h | h <;> cases h

theorem missingPayload_rejects_endpoint_permission :
    Not (EndpointPermissionAllowed EndpointConstructor.sourceOnlyDenied) :=
  sourceOnlyDenied_rejects_endpoint_permission

theorem unsupportedIntervalEndpoint_rejects_endpoint_permission :
    Not (EndpointPermissionAllowed EndpointConstructor.unsupportedIntervalEndpoint) := by
  intro h
  rcases h with h | h | h <;> cases h

theorem unjoinedFailClosed_rejects_endpoint_permission :
    Not (EndpointPermissionAllowed EndpointConstructor.unjoinedFailClosed) := by
  intro h
  rcases h with h | h | h <;> cases h

theorem singletonDirectDivisibility_accepts_endpoint_permission :
    EndpointPermissionAllowed EndpointConstructor.singletonDirectDivisibility :=
  Or.inl rfl

theorem endpointPayloadPresent_accepts_endpoint_permission :
    EndpointPermissionAllowed EndpointConstructor.endpointPayloadPresent :=
  Or.inr (Or.inl rfl)

theorem sourceProvenancePresent_accepts_endpoint_permission :
    EndpointPermissionAllowed EndpointConstructor.sourceProvenancePresent :=
  Or.inr (Or.inr rfl)

theorem singletonDirectEvidence_accepts :
    AcceptedEvidenceFor EndpointConstructor.singletonDirectDivisibility
      EndpointEvidence.singletonDirect :=
  Or.inl ⟨rfl, rfl⟩

theorem endpointPayloadEvidence_accepts :
    AcceptedEvidenceFor EndpointConstructor.endpointPayloadPresent
      EndpointEvidence.retainedEndpointPayload :=
  Or.inr (Or.inl ⟨rfl, rfl⟩)

theorem sourceProvenanceEvidence_accepts :
    AcceptedEvidenceFor EndpointConstructor.sourceProvenancePresent
      EndpointEvidence.retainedSourceProvenance :=
  Or.inr (Or.inr ⟨rfl, rfl⟩)

end P203
