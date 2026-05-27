import Std

/-!
P174-W01 Fermat endpoint normal-form bridge.

This standalone Std-only bridge is a finite permission normal form over retained
constructor evidence. It does not derive factors from public `N`; it only states
which evidence constructors are allowed to support endpoint permission.
-/

inductive P174EndpointConstructor where
  | exactClosePrimeEndpoint
  | firstSuccessCertificate
  | balancedGapLowerBound
  | publicWindowOnly
  | roundingPolicyOnly
  | adaptiveSourceOnly
  | unsupportedFermatEndpointClaim
  deriving DecidableEq, Repr

inductive P174EndpointVerdict where
  | allowExactClosePrimeFirstSuccess
  | denyBalancedGapLowerBoundOnly
  | denyPublicWindowOnly
  | denyRoundingPolicyOnly
  | denyAdaptiveSourceOnly
  | denyUnsupportedFermatEndpointClaim
  deriving DecidableEq, Repr

open P174EndpointConstructor
open P174EndpointVerdict

def exactClosePrimeFirstSuccessEvidence
    (constructor : P174EndpointConstructor) : Prop :=
  constructor = exactClosePrimeEndpoint ∨ constructor = firstSuccessCertificate

def endpointPermission (constructor : P174EndpointConstructor) : Prop :=
  exactClosePrimeFirstSuccessEvidence constructor

def normalFormVerdict (constructor : P174EndpointConstructor) :
    P174EndpointVerdict :=
  match constructor with
  | exactClosePrimeEndpoint => allowExactClosePrimeFirstSuccess
  | firstSuccessCertificate => allowExactClosePrimeFirstSuccess
  | balancedGapLowerBound => denyBalancedGapLowerBoundOnly
  | publicWindowOnly => denyPublicWindowOnly
  | roundingPolicyOnly => denyRoundingPolicyOnly
  | adaptiveSourceOnly => denyAdaptiveSourceOnly
  | unsupportedFermatEndpointClaim => denyUnsupportedFermatEndpointClaim

theorem endpointPermission_iff_exact_close_prime_first_success_evidence
    (constructor : P174EndpointConstructor) :
    endpointPermission constructor ↔
      exactClosePrimeFirstSuccessEvidence constructor := by
  rfl

theorem exact_close_prime_endpoint_permitted :
    endpointPermission exactClosePrimeEndpoint := by
  exact Or.inl rfl

theorem first_success_certificate_permitted :
    endpointPermission firstSuccessCertificate := by
  exact Or.inr rfl

theorem balanced_gap_lower_bound_only_denied :
    ¬ endpointPermission balancedGapLowerBound := by
  intro h
  rcases h with hExact | hFirst
  · cases hExact
  · cases hFirst

theorem public_window_only_denied :
    ¬ endpointPermission publicWindowOnly := by
  intro h
  rcases h with hExact | hFirst
  · cases hExact
  · cases hFirst

theorem rounding_policy_only_denied :
    ¬ endpointPermission roundingPolicyOnly := by
  intro h
  rcases h with hExact | hFirst
  · cases hExact
  · cases hFirst

theorem adaptive_source_only_denied :
    ¬ endpointPermission adaptiveSourceOnly := by
  intro h
  rcases h with hExact | hFirst
  · cases hExact
  · cases hFirst

theorem unsupported_fermat_endpoint_claim_denied :
    ¬ endpointPermission unsupportedFermatEndpointClaim := by
  intro h
  rcases h with hExact | hFirst
  · cases hExact
  · cases hFirst

theorem exact_close_prime_endpoint_verdict :
    normalFormVerdict exactClosePrimeEndpoint =
      allowExactClosePrimeFirstSuccess := by
  rfl

theorem first_success_certificate_verdict :
    normalFormVerdict firstSuccessCertificate =
      allowExactClosePrimeFirstSuccess := by
  rfl

theorem balanced_gap_lower_bound_verdict :
    normalFormVerdict balancedGapLowerBound =
      denyBalancedGapLowerBoundOnly := by
  rfl

theorem public_window_only_verdict :
    normalFormVerdict publicWindowOnly = denyPublicWindowOnly := by
  rfl

theorem rounding_policy_only_verdict :
    normalFormVerdict roundingPolicyOnly = denyRoundingPolicyOnly := by
  rfl

theorem adaptive_source_only_verdict :
    normalFormVerdict adaptiveSourceOnly = denyAdaptiveSourceOnly := by
  rfl

theorem unsupported_fermat_endpoint_claim_verdict :
    normalFormVerdict unsupportedFermatEndpointClaim =
      denyUnsupportedFermatEndpointClaim := by
  rfl
