import Std

namespace P410HeldOutAgreementBridge

inductive MutationId where
  | mut001 | mut002 | mut003 | mut004 | mut005 | mut006 | mut007
  | mut008 | mut009 | mut010 | mut011 | mut012 | mut013 | mut014
  | mut015 | mut016 | mut017 | mut018 | mut019 | mut020 | mut021
  | mut022 | mut023 | mut024 | mut025 | mut026 | mut027 | mut028
  | mut029 | mut030 | mut031 | mut032 | mut033 | mut034 | mut035
  | mut036 | mut037 | mut038 | mut039 | mut040 | mut041 | mut042
deriving DecidableEq, Repr

inductive BridgeRowClass where
  | publicPayload
  | deniedInvalidCertificateMutation
  | deniedPrivateControlOnly
  | deniedUnsupportedCertificateClaim
  | failClosedPayloadDeleted
deriving DecidableEq, Repr

open MutationId BridgeRowClass

def bridgeRowClass : MutationId -> BridgeRowClass
  | mut001 => deniedInvalidCertificateMutation
  | mut002 => deniedInvalidCertificateMutation
  | mut003 => deniedInvalidCertificateMutation
  | mut004 => deniedPrivateControlOnly
  | mut005 => deniedPrivateControlOnly
  | mut006 => publicPayload
  | mut007 => failClosedPayloadDeleted
  | mut008 => deniedUnsupportedCertificateClaim
  | mut009 => deniedInvalidCertificateMutation
  | mut010 => deniedInvalidCertificateMutation
  | mut011 => deniedInvalidCertificateMutation
  | mut012 => deniedInvalidCertificateMutation
  | mut013 => deniedInvalidCertificateMutation
  | mut014 => deniedInvalidCertificateMutation
  | mut015 => deniedPrivateControlOnly
  | mut016 => deniedPrivateControlOnly
  | mut017 => publicPayload
  | mut018 => failClosedPayloadDeleted
  | mut019 => deniedUnsupportedCertificateClaim
  | mut020 => deniedInvalidCertificateMutation
  | mut021 => deniedInvalidCertificateMutation
  | mut022 => deniedInvalidCertificateMutation
  | mut023 => deniedInvalidCertificateMutation
  | mut024 => deniedInvalidCertificateMutation
  | mut025 => deniedInvalidCertificateMutation
  | mut026 => deniedPrivateControlOnly
  | mut027 => deniedPrivateControlOnly
  | mut028 => publicPayload
  | mut029 => failClosedPayloadDeleted
  | mut030 => deniedUnsupportedCertificateClaim
  | mut031 => deniedInvalidCertificateMutation
  | mut032 => deniedInvalidCertificateMutation
  | mut033 => deniedInvalidCertificateMutation
  | mut034 => deniedInvalidCertificateMutation
  | mut035 => deniedInvalidCertificateMutation
  | mut036 => deniedInvalidCertificateMutation
  | mut037 => deniedInvalidCertificateMutation
  | mut038 => deniedInvalidCertificateMutation
  | mut039 => deniedInvalidCertificateMutation
  | mut040 => deniedInvalidCertificateMutation
  | mut041 => deniedInvalidCertificateMutation
  | mut042 => deniedInvalidCertificateMutation

def bridgePublicPayloadPermission (m : MutationId) : Bool :=
  bridgeRowClass m == publicPayload

def bridgeEncodedSurface : List MutationId :=
  [mut001, mut002, mut003, mut004, mut005, mut006, mut007,
   mut008, mut009, mut010, mut011, mut012, mut013, mut014,
   mut015, mut016, mut017, mut018, mut019, mut020, mut021,
   mut022, mut023, mut024, mut025, mut026, mut027, mut028,
   mut029, mut030, mut031, mut032, mut033, mut034, mut035,
   mut036, mut037, mut038, mut039, mut040, mut041, mut042]

theorem bridge_public_payload_permission_only
    {m : MutationId} (h : bridgePublicPayloadPermission m = true) :
    m = mut006 ∨ m = mut017 ∨ m = mut028 := by
  cases m <;> simp [bridgePublicPayloadPermission, bridgeRowClass] at h ⊢

theorem bridge_named_public_payloads_permitted :
    bridgePublicPayloadPermission mut006 = true ∧
    bridgePublicPayloadPermission mut017 = true ∧
    bridgePublicPayloadPermission mut028 = true := by
  simp [bridgePublicPayloadPermission, bridgeRowClass]

theorem bridge_denied_or_fail_closed_not_public
    {m : MutationId}
    (h : bridgeRowClass m = deniedInvalidCertificateMutation ∨
         bridgeRowClass m = deniedPrivateControlOnly ∨
         bridgeRowClass m = deniedUnsupportedCertificateClaim ∨
         bridgeRowClass m = failClosedPayloadDeleted) :
    bridgePublicPayloadPermission m = false := by
  cases m <;> simp [bridgePublicPayloadPermission, bridgeRowClass] at h ⊢

theorem bridge_encoded_surface_has_42_represented_ids :
    bridgeEncodedSurface.length = 42 := by
  native_decide

end P410HeldOutAgreementBridge
