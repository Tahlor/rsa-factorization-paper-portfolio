import Std

/-!
P152-W01 source-policy permission bridge.

This standalone Std-only file defines the closed constructor vocabulary used by
the CPU fixture.  Public shortcut permission is intentionally fail-closed: the
only permitted constructor is a retained close-prime first-success endpoint.
-/

inductive SourceConstructor where
  | publicFixedPredicateBarrier
  | adaptiveTranscriptNoPublicGain
  | fermatGapLowerBoundWitness
  | suppliedBalanceOrRatioEndpoint
  | closePrimeFirstSuccess
  | suppliedBalanceWindow
  | phiIntervalSourceOnly
  | endpointPolicyAggregate
  | endpointCertificatePresent
  | unsupportedPublicFermatClaim
  | unclassifiedFailClosed
  deriving DecidableEq, Repr

open SourceConstructor

def publicShortcutPermitted (constructor : SourceConstructor) : Prop :=
  constructor = closePrimeFirstSuccess

theorem close_prime_first_success_permitted :
    publicShortcutPermitted closePrimeFirstSuccess := by
  rfl

theorem public_fixed_predicate_not_permitted :
    ¬ publicShortcutPermitted publicFixedPredicateBarrier := by
  intro h
  cases h

theorem adaptive_transcript_not_permitted :
    ¬ publicShortcutPermitted adaptiveTranscriptNoPublicGain := by
  intro h
  cases h

theorem fermat_gap_lower_bound_witness_not_permitted :
    ¬ publicShortcutPermitted fermatGapLowerBoundWitness := by
  intro h
  cases h

theorem supplied_balance_or_ratio_endpoint_not_permitted :
    ¬ publicShortcutPermitted suppliedBalanceOrRatioEndpoint := by
  intro h
  cases h

theorem supplied_balance_window_not_permitted :
    ¬ publicShortcutPermitted suppliedBalanceWindow := by
  intro h
  cases h

theorem phi_interval_source_only_not_permitted :
    ¬ publicShortcutPermitted phiIntervalSourceOnly := by
  intro h
  cases h

theorem endpoint_policy_aggregate_not_permitted :
    ¬ publicShortcutPermitted endpointPolicyAggregate := by
  intro h
  cases h

theorem endpoint_certificate_present_not_permitted :
    ¬ publicShortcutPermitted endpointCertificatePresent := by
  intro h
  cases h

theorem unsupported_public_fermat_claim_not_permitted :
    ¬ publicShortcutPermitted unsupportedPublicFermatClaim := by
  intro h
  cases h

theorem unclassified_fail_closed_not_permitted :
    ¬ publicShortcutPermitted unclassifiedFailClosed := by
  intro h
  cases h

theorem publicShortcutPermitted_iff_close_prime_first_success
    (constructor : SourceConstructor) :
    publicShortcutPermitted constructor ↔ constructor = closePrimeFirstSuccess := by
  rfl

theorem publicShortcut_fails_closed_unless_close_prime_first_success
    {constructor : SourceConstructor}
    (h : constructor ≠ closePrimeFirstSuccess) :
    ¬ publicShortcutPermitted constructor := by
  intro permitted
  exact h permitted
