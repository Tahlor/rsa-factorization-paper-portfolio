import Std

/-!
P259-W01 square-gap/Fermat policy mutation endpoint guard.

This Std-only file defines a finite permission guard over retained local
predecessor rows. It does not assert that any public RSA modulus is factored.
-/

inductive P259Constructor where
  | balance_ratio_only
  | fermat_window_rounding_policy_only
  | aggregate_under_specified
  | source_only
  | payload_deleted
  | exact_square_endpoint
  | direct_divisibility_endpoint
  | endpoint_payload_present
  | unsupported_square_gap_claim
  deriving DecidableEq, Repr

inductive P259Permission where
  | deny_balance_ratio_only
  | deny_fermat_window_rounding_policy_only
  | deny_aggregate_under_specified
  | deny_source_only
  | deny_payload_deleted
  | allow_exact_square_endpoint
  | allow_direct_divisibility_endpoint
  | allow_endpoint_payload_present
  | deny_unsupported_square_gap_claim
  | blocked_unmapped_or_drifted
  deriving DecidableEq, Repr

open P259Constructor
open P259Permission

def EndpointEvidenceAllowed (constructor : P259Constructor) : Prop :=
  constructor = exact_square_endpoint ∨
    constructor = direct_divisibility_endpoint ∨
    constructor = endpoint_payload_present

def permissionFor (constructor : P259Constructor) : P259Permission :=
  match constructor with
  | balance_ratio_only => deny_balance_ratio_only
  | fermat_window_rounding_policy_only =>
      deny_fermat_window_rounding_policy_only
  | aggregate_under_specified => deny_aggregate_under_specified
  | source_only => deny_source_only
  | payload_deleted => deny_payload_deleted
  | exact_square_endpoint => allow_exact_square_endpoint
  | direct_divisibility_endpoint => allow_direct_divisibility_endpoint
  | endpoint_payload_present => allow_endpoint_payload_present
  | unsupported_square_gap_claim => deny_unsupported_square_gap_claim

def PermissionAllowed (permission : P259Permission) : Prop :=
  permission = allow_exact_square_endpoint ∨
    permission = allow_direct_divisibility_endpoint ∨
    permission = allow_endpoint_payload_present

theorem exact_square_endpoint_allowed :
    EndpointEvidenceAllowed exact_square_endpoint := by
  exact Or.inl rfl

theorem direct_divisibility_endpoint_allowed :
    EndpointEvidenceAllowed direct_divisibility_endpoint := by
  exact Or.inr (Or.inl rfl)

theorem endpoint_payload_present_allowed :
    EndpointEvidenceAllowed endpoint_payload_present := by
  exact Or.inr (Or.inr rfl)

theorem balance_ratio_only_denied :
    ¬ EndpointEvidenceAllowed balance_ratio_only := by
  intro h
  rcases h with hExact | hDirect | hPayload
  · cases hExact
  · cases hDirect
  · cases hPayload

theorem fermat_window_rounding_policy_only_denied :
    ¬ EndpointEvidenceAllowed fermat_window_rounding_policy_only := by
  intro h
  rcases h with hExact | hDirect | hPayload
  · cases hExact
  · cases hDirect
  · cases hPayload

theorem aggregate_under_specified_denied :
    ¬ EndpointEvidenceAllowed aggregate_under_specified := by
  intro h
  rcases h with hExact | hDirect | hPayload
  · cases hExact
  · cases hDirect
  · cases hPayload

theorem source_only_denied :
    ¬ EndpointEvidenceAllowed source_only := by
  intro h
  rcases h with hExact | hDirect | hPayload
  · cases hExact
  · cases hDirect
  · cases hPayload

theorem payload_deleted_denied :
    ¬ EndpointEvidenceAllowed payload_deleted := by
  intro h
  rcases h with hExact | hDirect | hPayload
  · cases hExact
  · cases hDirect
  · cases hPayload

theorem unsupported_square_gap_claim_denied :
    ¬ EndpointEvidenceAllowed unsupported_square_gap_claim := by
  intro h
  rcases h with hExact | hDirect | hPayload
  · cases hExact
  · cases hDirect
  · cases hPayload

theorem allowed_permission_implies_retained_positive_evidence
    (constructor : P259Constructor) :
    PermissionAllowed (permissionFor constructor) ->
      EndpointEvidenceAllowed constructor := by
  intro h
  cases constructor <;> simp [permissionFor, PermissionAllowed,
    EndpointEvidenceAllowed] at h ⊢

theorem balance_ratio_permission_denied :
    permissionFor balance_ratio_only = deny_balance_ratio_only := by
  rfl

theorem fermat_window_rounding_policy_permission_denied :
    permissionFor fermat_window_rounding_policy_only =
      deny_fermat_window_rounding_policy_only := by
  rfl

theorem aggregate_under_specified_permission_denied :
    permissionFor aggregate_under_specified =
      deny_aggregate_under_specified := by
  rfl

theorem source_only_permission_denied :
    permissionFor source_only = deny_source_only := by
  rfl

theorem payload_deleted_permission_denied :
    permissionFor payload_deleted = deny_payload_deleted := by
  rfl

theorem unsupported_square_gap_claim_permission_denied :
    permissionFor unsupported_square_gap_claim =
      deny_unsupported_square_gap_claim := by
  rfl
