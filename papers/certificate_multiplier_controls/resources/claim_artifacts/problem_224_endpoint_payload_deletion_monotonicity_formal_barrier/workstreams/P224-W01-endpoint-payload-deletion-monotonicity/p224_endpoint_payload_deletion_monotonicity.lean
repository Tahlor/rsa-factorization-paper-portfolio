import Std

namespace P224

inductive Constructor where
  | endpoint_payload_present
  | direct_divisibility
  | exact_square_endpoint
  | certificate_retained
  | payload_deleted
  | private_seeded_only
  | transfer_only
  | source_policy_only
  | provenance_only
  | branch_only
  | unsupported_after_deletion
  | malformed_or_drifted
  | unjoined_fail_closed
  deriving DecidableEq, Repr

def RetainedEndpoint : Constructor -> Prop
  | Constructor.endpoint_payload_present => True
  | Constructor.direct_divisibility => True
  | Constructor.exact_square_endpoint => True
  | Constructor.certificate_retained => True
  | Constructor.payload_deleted => False
  | Constructor.private_seeded_only => False
  | Constructor.transfer_only => False
  | Constructor.source_policy_only => False
  | Constructor.provenance_only => False
  | Constructor.branch_only => False
  | Constructor.unsupported_after_deletion => False
  | Constructor.malformed_or_drifted => False
  | Constructor.unjoined_fail_closed => False

def EndpointSupported (constructors : List Constructor) : Prop :=
  Exists fun c => c ∈ constructors ∧ RetainedEndpoint c

theorem denied_without_retained_endpoint
    (constructors : List Constructor)
    (h : forall c, c ∈ constructors -> Not (RetainedEndpoint c)) :
    Not (EndpointSupported constructors) := by
  intro hs
  rcases hs with ⟨c, hc_mem, hc_retained⟩
  exact h c hc_mem hc_retained

theorem payload_deleted_denied :
    Not (EndpointSupported [Constructor.payload_deleted]) := by
  simp [EndpointSupported, RetainedEndpoint]

theorem private_seeded_only_denied :
    Not (EndpointSupported [Constructor.private_seeded_only]) := by
  simp [EndpointSupported, RetainedEndpoint]

theorem transfer_only_denied :
    Not (EndpointSupported [Constructor.transfer_only]) := by
  simp [EndpointSupported, RetainedEndpoint]

theorem source_policy_only_denied :
    Not (EndpointSupported [Constructor.source_policy_only]) := by
  simp [EndpointSupported, RetainedEndpoint]

theorem provenance_only_denied :
    Not (EndpointSupported [Constructor.provenance_only]) := by
  simp [EndpointSupported, RetainedEndpoint]

theorem branch_only_denied :
    Not (EndpointSupported [Constructor.branch_only]) := by
  simp [EndpointSupported, RetainedEndpoint]

theorem unsupported_after_deletion_denied :
    Not (EndpointSupported [Constructor.unsupported_after_deletion]) := by
  simp [EndpointSupported, RetainedEndpoint]

theorem malformed_or_drifted_denied :
    Not (EndpointSupported [Constructor.malformed_or_drifted]) := by
  simp [EndpointSupported, RetainedEndpoint]

theorem unjoined_fail_closed_denied :
    Not (EndpointSupported [Constructor.unjoined_fail_closed]) := by
  simp [EndpointSupported, RetainedEndpoint]

theorem retained_endpoint_payload_supported :
    EndpointSupported [Constructor.endpoint_payload_present] := by
  exact ⟨Constructor.endpoint_payload_present, by simp, by simp [RetainedEndpoint]⟩

theorem retained_direct_divisibility_supported :
    EndpointSupported [Constructor.direct_divisibility] := by
  exact ⟨Constructor.direct_divisibility, by simp, by simp [RetainedEndpoint]⟩

theorem retained_exact_square_supported :
    EndpointSupported [Constructor.exact_square_endpoint] := by
  exact ⟨Constructor.exact_square_endpoint, by simp, by simp [RetainedEndpoint]⟩

theorem retained_certificate_supported :
    EndpointSupported [Constructor.certificate_retained] := by
  exact ⟨Constructor.certificate_retained, by simp, by simp [RetainedEndpoint]⟩

end P224
