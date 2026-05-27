import Std

/-!
P165-W01 finite public-discovery permission bridge.

This standalone Std-only file states the finite constructor rule used by the
P165 replay artifact.  It does not discover relations, recover factors, or
claim any factoring method.
-/

namespace P165PublicDiscovery

inductive P165EvidenceConstructor where
  | aggregateRelationOnly
  | replayFieldsMissing
  | dependencyMaskSuppliedOnly
  | endpointWithoutDependencyReplay
  | replayableDependencyEndpoint
  | factorPayloadPresent
  | unsupportedDiscoveredRelationEndpoint
  | sourceDriftOrUnknown
  deriving DecidableEq, Repr

structure EvidenceRow where
  constructor : P165EvidenceConstructor
  retainedReplayEvidence : Bool
  acceptedNontrivialEndpointPayload : Bool
  predecessorAllowsReplayableEndpoint : Bool
  inheritedDriftFree : Bool
  deriving Repr

def ReplayPlusAcceptedNontrivialEndpoint (r : EvidenceRow) : Prop :=
  r.retainedReplayEvidence = true ∧
    r.acceptedNontrivialEndpointPayload = true ∧
    r.predecessorAllowsReplayableEndpoint = true ∧
    r.inheritedDriftFree = true

def PublicDiscoveryAllowed (r : EvidenceRow) : Prop :=
  r.constructor = P165EvidenceConstructor.replayableDependencyEndpoint ∧
    ReplayPlusAcceptedNontrivialEndpoint r

private theorem constructor_denied
    (r : EvidenceRow)
    (c : P165EvidenceConstructor)
    (hrow : r.constructor = c)
    (hneq : c ≠ P165EvidenceConstructor.replayableDependencyEndpoint) :
    ¬ PublicDiscoveryAllowed r := by
  intro allowed
  exact hneq (hrow ▸ allowed.left)

theorem aggregateRelationOnly_denied
    (r : EvidenceRow)
    (h : r.constructor = P165EvidenceConstructor.aggregateRelationOnly) :
    ¬ PublicDiscoveryAllowed r := by
  exact constructor_denied r P165EvidenceConstructor.aggregateRelationOnly h (by intro hEq; cases hEq)

theorem replayFieldsMissing_denied
    (r : EvidenceRow)
    (h : r.constructor = P165EvidenceConstructor.replayFieldsMissing) :
    ¬ PublicDiscoveryAllowed r := by
  exact constructor_denied r P165EvidenceConstructor.replayFieldsMissing h (by intro hEq; cases hEq)

theorem dependencyMaskSuppliedOnly_denied
    (r : EvidenceRow)
    (h : r.constructor = P165EvidenceConstructor.dependencyMaskSuppliedOnly) :
    ¬ PublicDiscoveryAllowed r := by
  exact constructor_denied r P165EvidenceConstructor.dependencyMaskSuppliedOnly h (by intro hEq; cases hEq)

theorem endpointWithoutDependencyReplay_denied
    (r : EvidenceRow)
    (h : r.constructor = P165EvidenceConstructor.endpointWithoutDependencyReplay) :
    ¬ PublicDiscoveryAllowed r := by
  exact constructor_denied r P165EvidenceConstructor.endpointWithoutDependencyReplay h (by intro hEq; cases hEq)

theorem factorPayloadPresent_denied
    (r : EvidenceRow)
    (h : r.constructor = P165EvidenceConstructor.factorPayloadPresent) :
    ¬ PublicDiscoveryAllowed r := by
  exact constructor_denied r P165EvidenceConstructor.factorPayloadPresent h (by intro hEq; cases hEq)

theorem unsupportedDiscoveredRelationEndpoint_denied
    (r : EvidenceRow)
    (h : r.constructor = P165EvidenceConstructor.unsupportedDiscoveredRelationEndpoint) :
    ¬ PublicDiscoveryAllowed r := by
  exact constructor_denied r P165EvidenceConstructor.unsupportedDiscoveredRelationEndpoint h (by intro hEq; cases hEq)

theorem sourceDriftOrUnknown_denied
    (r : EvidenceRow)
    (h : r.constructor = P165EvidenceConstructor.sourceDriftOrUnknown) :
    ¬ PublicDiscoveryAllowed r := by
  exact constructor_denied r P165EvidenceConstructor.sourceDriftOrUnknown h (by intro hEq; cases hEq)

theorem publicDiscoveryRequiresReplayableEndpointAcceptedPayload
    (r : EvidenceRow)
    (h : PublicDiscoveryAllowed r) :
    r.constructor = P165EvidenceConstructor.replayableDependencyEndpoint ∧
      r.retainedReplayEvidence = true ∧
      r.acceptedNontrivialEndpointPayload = true ∧
      r.predecessorAllowsReplayableEndpoint = true ∧
      r.inheritedDriftFree = true := by
  exact ⟨h.left, h.right.left, h.right.right.left,
    h.right.right.right.left, h.right.right.right.right⟩

def finiteConstructorVocabularyWitness : List P165EvidenceConstructor :=
  [P165EvidenceConstructor.aggregateRelationOnly,
   P165EvidenceConstructor.replayFieldsMissing,
   P165EvidenceConstructor.dependencyMaskSuppliedOnly,
   P165EvidenceConstructor.endpointWithoutDependencyReplay,
   P165EvidenceConstructor.replayableDependencyEndpoint,
   P165EvidenceConstructor.factorPayloadPresent,
   P165EvidenceConstructor.unsupportedDiscoveredRelationEndpoint,
   P165EvidenceConstructor.sourceDriftOrUnknown]

theorem finiteConstructorVocabularyWitness_length :
    finiteConstructorVocabularyWitness.length = 8 := by
  native_decide

end P165PublicDiscovery
