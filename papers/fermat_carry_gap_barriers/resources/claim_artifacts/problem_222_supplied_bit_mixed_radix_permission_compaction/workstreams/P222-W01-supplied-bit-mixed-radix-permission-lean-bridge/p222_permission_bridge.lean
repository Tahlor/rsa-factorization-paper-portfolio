import Std

namespace P222

inductive BridgeConstructor where
  | mixedRadixSource
  | suppliedPrimeBits
  | publicSourceOnly
  | independentSourceDenied
  | singletonDirectDivisibility
  | endpointPayloadPresent
  | unsupportedSuppliedBitEndpoint
  deriving DecidableEq, Repr

structure BridgeRow where
  mixedRadixSource : Bool
  suppliedPrimeBits : Bool
  publicSourceOnly : Bool
  independentSourceDenied : Bool
  singletonDirectDivisibility : Bool
  endpointPayloadPresent : Bool
  unsupportedSuppliedBitEndpoint : Bool
  deriving DecidableEq, Repr

def endpointPermissionAllowed (row : BridgeRow) : Prop :=
  row.singletonDirectDivisibility = true ∧
    row.endpointPayloadPresent = true ∧
    row.publicSourceOnly = false ∧
    row.independentSourceDenied = false ∧
    row.unsupportedSuppliedBitEndpoint = false

theorem endpoint_permission_requires_singleton_and_payload
    (row : BridgeRow) (h : endpointPermissionAllowed row) :
    row.singletonDirectDivisibility = true ∧ row.endpointPayloadPresent = true := by
  exact And.intro h.left h.right.left

theorem public_source_only_denied
    (row : BridgeRow) (hpublic : row.publicSourceOnly = true) :
    ¬ endpointPermissionAllowed row := by
  intro h
  have hfalse : row.publicSourceOnly = false := h.right.right.left
  rw [hpublic] at hfalse
  contradiction

theorem independent_source_denied_denied
    (row : BridgeRow) (hdenied : row.independentSourceDenied = true) :
    ¬ endpointPermissionAllowed row := by
  intro h
  have hfalse : row.independentSourceDenied = false := h.right.right.right.left
  rw [hdenied] at hfalse
  contradiction

theorem mixed_radix_source_without_endpoint_payload_denied
    (row : BridgeRow)
    (_hmixed : row.mixedRadixSource = true)
    (hpayload : row.endpointPayloadPresent = false) :
    ¬ endpointPermissionAllowed row := by
  intro h
  have htrue : row.endpointPayloadPresent = true := h.right.left
  rw [hpayload] at htrue
  contradiction

theorem supplied_prime_bits_without_endpoint_payload_denied
    (row : BridgeRow)
    (_hsupplied : row.suppliedPrimeBits = true)
    (hpayload : row.endpointPayloadPresent = false) :
    ¬ endpointPermissionAllowed row := by
  intro h
  have htrue : row.endpointPayloadPresent = true := h.right.left
  rw [hpayload] at htrue
  contradiction

theorem unsupported_supplied_bit_endpoint_denied
    (row : BridgeRow) (hunsupported : row.unsupportedSuppliedBitEndpoint = true) :
    ¬ endpointPermissionAllowed row := by
  intro h
  have hfalse : row.unsupportedSuppliedBitEndpoint = false := h.right.right.right.right
  rw [hunsupported] at hfalse
  contradiction

end P222
