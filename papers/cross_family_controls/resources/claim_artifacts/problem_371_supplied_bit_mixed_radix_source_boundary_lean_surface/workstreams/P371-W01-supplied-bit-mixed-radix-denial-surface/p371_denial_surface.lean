import Std

namespace P371

inductive EndpointVerdict where
  | allowedSingletonDirectDivisibility
  | deniedSourceOnly
  | deniedPositiveWidth
  | deniedMissingPayload
  | deniedUnsupported
  deriving DecidableEq, Repr

structure EndpointRow where
  verdict : EndpointVerdict
  singletonDirectDivisibility : Bool
  endpointPayloadOrWitness : Bool
  publicSourceOnly : Bool
  independentSourceDenied : Bool
  positiveWidth : Bool
  unsupportedEndpoint : Bool
  deriving DecidableEq, Repr

def endpointPermissionAllowed (row : EndpointRow) : Prop :=
  row.verdict = EndpointVerdict.allowedSingletonDirectDivisibility ∧
    row.singletonDirectDivisibility = true ∧
    row.endpointPayloadOrWitness = true ∧
    row.publicSourceOnly = false ∧
    row.independentSourceDenied = false ∧
    row.positiveWidth = false ∧
    row.unsupportedEndpoint = false

def sourceOnlyRow (row : EndpointRow) : Prop :=
  row.verdict = EndpointVerdict.deniedSourceOnly ∨
    row.publicSourceOnly = true ∨
    row.independentSourceDenied = true

def positiveWidthRow (row : EndpointRow) : Prop :=
  row.verdict = EndpointVerdict.deniedPositiveWidth ∨ row.positiveWidth = true

def missingPayloadRow (row : EndpointRow) : Prop :=
  row.verdict = EndpointVerdict.deniedMissingPayload ∨
    row.endpointPayloadOrWitness = false

def unsupportedRow (row : EndpointRow) : Prop :=
  row.verdict = EndpointVerdict.deniedUnsupported ∨
    row.unsupportedEndpoint = true

theorem endpoint_permission_requires_singleton_direct_divisibility
    (row : EndpointRow) (h : endpointPermissionAllowed row) :
    row.singletonDirectDivisibility = true := by
  exact h.right.left

theorem endpoint_permission_requires_payload_or_witness
    (row : EndpointRow) (h : endpointPermissionAllowed row) :
    row.endpointPayloadOrWitness = true := by
  exact h.right.right.left

theorem endpoint_permission_has_allowed_verdict
    (row : EndpointRow) (h : endpointPermissionAllowed row) :
    row.verdict = EndpointVerdict.allowedSingletonDirectDivisibility := by
  exact h.left

theorem endpoint_denied_source_only_class_denied
    (row : EndpointRow)
    (hclass : row.verdict = EndpointVerdict.deniedSourceOnly) :
    ¬ endpointPermissionAllowed row := by
  intro h
  have hallowed : row.verdict = EndpointVerdict.allowedSingletonDirectDivisibility := h.left
  rw [hclass] at hallowed
  contradiction

theorem public_source_only_denied
    (row : EndpointRow) (hpublic : row.publicSourceOnly = true) :
    ¬ endpointPermissionAllowed row := by
  intro h
  have hfalse : row.publicSourceOnly = false := h.right.right.right.left
  rw [hpublic] at hfalse
  contradiction

theorem independent_source_denied_denied
    (row : EndpointRow) (hsource : row.independentSourceDenied = true) :
    ¬ endpointPermissionAllowed row := by
  intro h
  have hfalse : row.independentSourceDenied = false := h.right.right.right.right.left
  rw [hsource] at hfalse
  contradiction

theorem endpoint_denied_positive_width_class_denied
    (row : EndpointRow)
    (hclass : row.verdict = EndpointVerdict.deniedPositiveWidth) :
    ¬ endpointPermissionAllowed row := by
  intro h
  have hallowed : row.verdict = EndpointVerdict.allowedSingletonDirectDivisibility := h.left
  rw [hclass] at hallowed
  contradiction

theorem positive_width_denied
    (row : EndpointRow) (hwidth : row.positiveWidth = true) :
    ¬ endpointPermissionAllowed row := by
  intro h
  have hfalse : row.positiveWidth = false := h.right.right.right.right.right.left
  rw [hwidth] at hfalse
  contradiction

theorem endpoint_denied_missing_payload_class_denied
    (row : EndpointRow)
    (hclass : row.verdict = EndpointVerdict.deniedMissingPayload) :
    ¬ endpointPermissionAllowed row := by
  intro h
  have hallowed : row.verdict = EndpointVerdict.allowedSingletonDirectDivisibility := h.left
  rw [hclass] at hallowed
  contradiction

theorem missing_payload_denied
    (row : EndpointRow) (hpayload : row.endpointPayloadOrWitness = false) :
    ¬ endpointPermissionAllowed row := by
  intro h
  have htrue : row.endpointPayloadOrWitness = true := h.right.right.left
  rw [hpayload] at htrue
  contradiction

theorem endpoint_denied_unsupported_class_denied
    (row : EndpointRow)
    (hclass : row.verdict = EndpointVerdict.deniedUnsupported) :
    ¬ endpointPermissionAllowed row := by
  intro h
  have hallowed : row.verdict = EndpointVerdict.allowedSingletonDirectDivisibility := h.left
  rw [hclass] at hallowed
  contradiction

theorem unsupported_endpoint_denied
    (row : EndpointRow) (hunsupported : row.unsupportedEndpoint = true) :
    ¬ endpointPermissionAllowed row := by
  intro h
  have hfalse : row.unsupportedEndpoint = false := h.right.right.right.right.right.right
  rw [hunsupported] at hfalse
  contradiction

end P371
