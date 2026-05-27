import Std

namespace P295

inductive P295Constructor where
  | supplied_bits_only
  | mixed_radix_source_only
  | endpoint_payload_deleted
  | retained_endpoint_payload
  | explicit_prime_bit_source
  | unsupported_supplied_bit_endpoint
  deriving DecidableEq, Repr

structure BridgeRow where
  supplied_bits_only : Bool
  mixed_radix_source_only : Bool
  endpoint_payload_deleted : Bool
  retained_endpoint_payload : Bool
  explicit_prime_bit_source : Bool
  unsupported_supplied_bit_endpoint : Bool
  singleton_direct_divisibility : Bool
  deriving DecidableEq, Repr

def retainedEndpointEvidence (row : BridgeRow) : Bool :=
  row.retained_endpoint_payload || row.singleton_direct_divisibility

def closedNegativeConstructor (row : BridgeRow) : Bool :=
  row.supplied_bits_only ||
  row.mixed_radix_source_only ||
  row.endpoint_payload_deleted ||
  row.unsupported_supplied_bit_endpoint

def endpointBridgeSupports (row : BridgeRow) : Prop :=
  retainedEndpointEvidence row = true ∧ closedNegativeConstructor row = false

theorem endpoint_bridge_support_requires_retained_evidence
    (row : BridgeRow) (h : endpointBridgeSupports row) :
    retainedEndpointEvidence row = true := by
  exact h.left

theorem endpoint_bridge_support_requires_no_closed_negative
    (row : BridgeRow) (h : endpointBridgeSupports row) :
    closedNegativeConstructor row = false := by
  exact h.right

theorem supplied_bits_only_without_retained_evidence_denied
    (row : BridgeRow)
    (_hsource : row.supplied_bits_only = true)
    (hpayload : row.retained_endpoint_payload = false)
    (hsingleton : row.singleton_direct_divisibility = false) :
    Not (endpointBridgeSupports row) := by
  intro h
  have hev : retainedEndpointEvidence row = true := h.left
  simp [retainedEndpointEvidence, hpayload, hsingleton] at hev

theorem mixed_radix_source_only_without_retained_evidence_denied
    (row : BridgeRow)
    (_hmixed : row.mixed_radix_source_only = true)
    (hpayload : row.retained_endpoint_payload = false)
    (hsingleton : row.singleton_direct_divisibility = false) :
    Not (endpointBridgeSupports row) := by
  intro h
  have hev : retainedEndpointEvidence row = true := h.left
  simp [retainedEndpointEvidence, hpayload, hsingleton] at hev

theorem endpoint_payload_deleted_without_retained_evidence_denied
    (row : BridgeRow)
    (_hdeleted : row.endpoint_payload_deleted = true)
    (hpayload : row.retained_endpoint_payload = false)
    (hsingleton : row.singleton_direct_divisibility = false) :
    Not (endpointBridgeSupports row) := by
  intro h
  have hev : retainedEndpointEvidence row = true := h.left
  simp [retainedEndpointEvidence, hpayload, hsingleton] at hev

theorem unsupported_supplied_bit_endpoint_without_retained_evidence_denied
    (row : BridgeRow)
    (_hunsupported : row.unsupported_supplied_bit_endpoint = true)
    (hpayload : row.retained_endpoint_payload = false)
    (hsingleton : row.singleton_direct_divisibility = false) :
    Not (endpointBridgeSupports row) := by
  intro h
  have hev : retainedEndpointEvidence row = true := h.left
  simp [retainedEndpointEvidence, hpayload, hsingleton] at hev

theorem closed_negative_constructor_forces_denial
    (row : BridgeRow) (hneg : closedNegativeConstructor row = true) :
    Not (endpointBridgeSupports row) := by
  intro h
  have hclosed : closedNegativeConstructor row = false := h.right
  rw [hclosed] at hneg
  contradiction

def retainedSingletonDirectDivisibilityControl : BridgeRow :=
  { supplied_bits_only := false
    mixed_radix_source_only := false
    endpoint_payload_deleted := false
    retained_endpoint_payload := true
    explicit_prime_bit_source := true
    unsupported_supplied_bit_endpoint := false
    singleton_direct_divisibility := true }

theorem retained_singleton_direct_divisibility_control_supported :
    endpointBridgeSupports retainedSingletonDirectDivisibilityControl := by
  simp [endpointBridgeSupports, retainedEndpointEvidence, closedNegativeConstructor,
    retainedSingletonDirectDivisibilityControl]

theorem retained_endpoint_payload_without_closed_negative_supported
    (row : BridgeRow)
    (hpayload : row.retained_endpoint_payload = true)
    (hsource : row.supplied_bits_only = false)
    (hmixed : row.mixed_radix_source_only = false)
    (hdeleted : row.endpoint_payload_deleted = false)
    (hunsupported : row.unsupported_supplied_bit_endpoint = false) :
    endpointBridgeSupports row := by
  constructor
  · simp [retainedEndpointEvidence, hpayload]
  · simp [closedNegativeConstructor, hsource, hmixed, hdeleted, hunsupported]

theorem singleton_direct_divisibility_without_closed_negative_supported
    (row : BridgeRow)
    (hsingleton : row.singleton_direct_divisibility = true)
    (hsource : row.supplied_bits_only = false)
    (hmixed : row.mixed_radix_source_only = false)
    (hdeleted : row.endpoint_payload_deleted = false)
    (hunsupported : row.unsupported_supplied_bit_endpoint = false) :
    endpointBridgeSupports row := by
  constructor
  · simp [retainedEndpointEvidence, hsingleton]
  · simp [closedNegativeConstructor, hsource, hmixed, hdeleted, hunsupported]

end P295
