/-!
P132-W01 public-discovery permission gate.

This file is intentionally finite and vocabulary-level.  It does not prove
factor discovery.  It states the fail-closed permission predicate used by the
P132 retained-row join: a row has public-discovery permission only when the
payload shape can be discovery evidence and the retained provenance/source
label explicitly permits public discovery.
-/

inductive PayloadShape where
  | directDivisorProduct
  | squareCongruenceEndpoint
  | otherOrMalformed

inductive PermissionLabel where
  | verificationOnlyAccepted
  | factorSeededVerificationOnly
  | malformedOrRejected
  | explicitSideInformationEndpoint
  | transferOnly
  | retainedPublicDiscoveryEndpoint

def PayloadShape.publicCandidate : PayloadShape -> Prop
  | .directDivisorProduct => True
  | .squareCongruenceEndpoint => True
  | .otherOrMalformed => False

def PermissionLabel.provenancePermits : PermissionLabel -> Prop
  | .retainedPublicDiscoveryEndpoint => True
  | .verificationOnlyAccepted => False
  | .factorSeededVerificationOnly => False
  | .malformedOrRejected => False
  | .explicitSideInformationEndpoint => False
  | .transferOnly => False

structure PermissionRow where
  upstreamAccepted : Prop
  payloadShape : PayloadShape
  permissionLabel : PermissionLabel

def PublicDiscoveryPermission (row : PermissionRow) : Prop :=
  row.upstreamAccepted ∧
    row.payloadShape.publicCandidate ∧
    row.permissionLabel.provenancePermits

theorem publicDiscoveryPermission_requires_payload_and_provenance
    {row : PermissionRow}
    (h : PublicDiscoveryPermission row) :
    row.payloadShape.publicCandidate ∧
      row.permissionLabel.provenancePermits := by
  exact ⟨h.2.1, h.2.2⟩

theorem factor_seeded_verification_only_rejected
    (shape : PayloadShape) :
    ¬ PublicDiscoveryPermission
      { upstreamAccepted := True
        payloadShape := shape
        permissionLabel := .factorSeededVerificationOnly } := by
  intro h
  exact h.2.2

theorem verification_only_accepted_certificate_rejected
    (shape : PayloadShape) :
    ¬ PublicDiscoveryPermission
      { upstreamAccepted := True
        payloadShape := shape
        permissionLabel := .verificationOnlyAccepted } := by
  intro h
  exact h.2.2

theorem malformed_or_rejected_certificate_rejected
    (shape : PayloadShape) :
    ¬ PublicDiscoveryPermission
      { upstreamAccepted := False
        payloadShape := shape
        permissionLabel := .malformedOrRejected } := by
  intro h
  exact h.1

theorem explicit_side_information_endpoint_rejected
    (shape : PayloadShape) :
    ¬ PublicDiscoveryPermission
      { upstreamAccepted := True
        payloadShape := shape
        permissionLabel := .explicitSideInformationEndpoint } := by
  intro h
  exact h.2.2

theorem transfer_only_rejected
    (shape : PayloadShape) :
    ¬ PublicDiscoveryPermission
      { upstreamAccepted := True
        payloadShape := shape
        permissionLabel := .transferOnly } := by
  intro h
  exact h.2.2

theorem p011_direct_product_verification_only_rejected :
    ¬ PublicDiscoveryPermission
      { upstreamAccepted := True
        payloadShape := .directDivisorProduct
        permissionLabel := .verificationOnlyAccepted } := by
  exact verification_only_accepted_certificate_rejected .directDivisorProduct

theorem p011_square_certificate_verification_only_rejected :
    ¬ PublicDiscoveryPermission
      { upstreamAccepted := True
        payloadShape := .squareCongruenceEndpoint
        permissionLabel := .verificationOnlyAccepted } := by
  exact verification_only_accepted_certificate_rejected .squareCongruenceEndpoint

theorem p102_factor_seeded_direct_payload_rejected :
    ¬ PublicDiscoveryPermission
      { upstreamAccepted := True
        payloadShape := .directDivisorProduct
        permissionLabel := .factorSeededVerificationOnly } := by
  exact factor_seeded_verification_only_rejected .directDivisorProduct

theorem p091_malformed_direct_product_rejected :
    ¬ PublicDiscoveryPermission
      { upstreamAccepted := False
        payloadShape := .directDivisorProduct
        permissionLabel := .malformedOrRejected } := by
  exact malformed_or_rejected_certificate_rejected .directDivisorProduct

theorem retained_square_endpoint_public_discovery_permitted :
    PublicDiscoveryPermission
      { upstreamAccepted := True
        payloadShape := .squareCongruenceEndpoint
        permissionLabel := .retainedPublicDiscoveryEndpoint } := by
  exact ⟨trivial, trivial, trivial⟩

