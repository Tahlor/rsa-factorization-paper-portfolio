import Std

namespace P241

inductive Evidence where
  | multiplier_source_present
  | transfer_source_present
  | payload_source_present
  | payload_deleted
  | endpoint_payload_present
  | direct_divisibility
  | p204_payload_or_square_with_endpoint_certificate
  | private_source_only
  | transfer_source_only
  | source_policy_only
  | unsupported_multiplier_claim
  | unmapped_or_drifted
  deriving DecidableEq, Repr

inductive Permission where
  | allow_endpoint_payload
  | allow_direct_divisibility
  | allow_p204_endpoint_certificate
  | deny_payload_deleted
  | deny_private_source_only
  | deny_transfer_source_only
  | deny_source_policy_only
  | deny_payload_or_certificate_missing
  | deny_unsupported_multiplier_claim
  | blocked_unmapped_or_drifted
  deriving DecidableEq, Repr

def retainedEndpointSupport : Evidence -> Bool
  | Evidence.endpoint_payload_present => true
  | Evidence.direct_divisibility => true
  | Evidence.p204_payload_or_square_with_endpoint_certificate => true
  | _ => false

def guard : Evidence -> Permission
  | Evidence.endpoint_payload_present => Permission.allow_endpoint_payload
  | Evidence.direct_divisibility => Permission.allow_direct_divisibility
  | Evidence.p204_payload_or_square_with_endpoint_certificate =>
      Permission.allow_p204_endpoint_certificate
  | Evidence.payload_deleted => Permission.deny_payload_deleted
  | Evidence.private_source_only => Permission.deny_private_source_only
  | Evidence.transfer_source_only => Permission.deny_transfer_source_only
  | Evidence.transfer_source_present => Permission.deny_transfer_source_only
  | Evidence.source_policy_only => Permission.deny_source_policy_only
  | Evidence.unsupported_multiplier_claim =>
      Permission.deny_unsupported_multiplier_claim
  | Evidence.multiplier_source_present =>
      Permission.deny_payload_or_certificate_missing
  | Evidence.payload_source_present =>
      Permission.deny_payload_or_certificate_missing
  | Evidence.unmapped_or_drifted => Permission.blocked_unmapped_or_drifted

def isAllowed : Permission -> Bool
  | Permission.allow_endpoint_payload => true
  | Permission.allow_direct_divisibility => true
  | Permission.allow_p204_endpoint_certificate => true
  | _ => false

theorem payload_deleted_denied :
    guard Evidence.payload_deleted = Permission.deny_payload_deleted := by
  rfl

theorem private_source_only_denied :
    guard Evidence.private_source_only = Permission.deny_private_source_only := by
  rfl

theorem transfer_source_only_denied :
    guard Evidence.transfer_source_only = Permission.deny_transfer_source_only := by
  rfl

theorem source_policy_only_denied :
    guard Evidence.source_policy_only = Permission.deny_source_policy_only := by
  rfl

theorem unsupported_multiplier_claim_denied :
    guard Evidence.unsupported_multiplier_claim =
      Permission.deny_unsupported_multiplier_claim := by
  rfl

theorem allow_requires_retained_endpoint_support (e : Evidence) :
    isAllowed (guard e) = true -> retainedEndpointSupport e = true := by
  cases e <;> simp [guard, isAllowed, retainedEndpointSupport]

inductive P219Family where
  | remove_retained_payload_evidence
  | remove_endpoint_certificate_evidence
  | erase_source_paths_or_digests
  | force_transfer_only_bookkeeping
  | force_source_policy_only_bookkeeping
  | force_unsupported_multiplier_endpoint
  | set_exact_square_endpoint_without_endpoint_certificate
  | set_endpoint_certificate_without_payload_or_exact_square
  deriving DecidableEq, Repr

def p219FamilyPermission : P219Family -> Permission
  | P219Family.remove_retained_payload_evidence =>
      Permission.deny_payload_or_certificate_missing
  | P219Family.remove_endpoint_certificate_evidence =>
      Permission.deny_payload_or_certificate_missing
  | P219Family.erase_source_paths_or_digests =>
      Permission.deny_source_policy_only
  | P219Family.force_transfer_only_bookkeeping =>
      Permission.deny_transfer_source_only
  | P219Family.force_source_policy_only_bookkeeping =>
      Permission.deny_source_policy_only
  | P219Family.force_unsupported_multiplier_endpoint =>
      Permission.deny_unsupported_multiplier_claim
  | P219Family.set_exact_square_endpoint_without_endpoint_certificate =>
      Permission.deny_payload_or_certificate_missing
  | P219Family.set_endpoint_certificate_without_payload_or_exact_square =>
      Permission.deny_payload_or_certificate_missing

theorem p219_remove_retained_payload_denied :
    isAllowed
      (p219FamilyPermission P219Family.remove_retained_payload_evidence) =
        false := by
  rfl

theorem p219_remove_endpoint_certificate_denied :
    isAllowed
      (p219FamilyPermission P219Family.remove_endpoint_certificate_evidence) =
        false := by
  rfl

theorem p219_erased_source_paths_denied :
    isAllowed
      (p219FamilyPermission P219Family.erase_source_paths_or_digests) =
        false := by
  rfl

theorem p219_transfer_only_bookkeeping_denied :
    isAllowed
      (p219FamilyPermission P219Family.force_transfer_only_bookkeeping) =
        false := by
  rfl

theorem p219_source_policy_bookkeeping_denied :
    isAllowed
      (p219FamilyPermission P219Family.force_source_policy_only_bookkeeping) =
        false := by
  rfl

theorem p219_unsupported_multiplier_endpoint_denied :
    isAllowed
      (p219FamilyPermission P219Family.force_unsupported_multiplier_endpoint) =
        false := by
  rfl

theorem p219_exact_square_without_certificate_denied :
    isAllowed
      (p219FamilyPermission
        P219Family.set_exact_square_endpoint_without_endpoint_certificate) =
        false := by
  rfl

theorem p219_endpoint_certificate_without_payload_or_square_denied :
    isAllowed
      (p219FamilyPermission
        P219Family.set_endpoint_certificate_without_payload_or_exact_square) =
        false := by
  rfl

theorem p219_family_permission_denied_without_retained_endpoint_support
    (f : P219Family) :
    isAllowed (p219FamilyPermission f) = false := by
  cases f <;> rfl

end P241
