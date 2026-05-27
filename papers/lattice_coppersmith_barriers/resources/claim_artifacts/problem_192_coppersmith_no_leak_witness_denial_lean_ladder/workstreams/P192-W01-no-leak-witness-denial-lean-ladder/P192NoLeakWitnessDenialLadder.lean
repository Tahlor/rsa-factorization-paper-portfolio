import Std

namespace P192

inductive LeanConstructor where
  | public_rewrite_only
  | template_support_only
  | declared_source_only
  | witness_payload_missing
  | endpoint_payload_missing
  | fail_closed_unjoined_row
  | unsupported_coppersmith_endpoint
  | explicit_root_witness
  | endpoint_payload
  | explicit_witness_endpoint_ready
  deriving DecidableEq, Repr

def EndpointRecoveryAllowed : LeanConstructor -> Prop
  | .explicit_witness_endpoint_ready => True
  | _ => False

def DeniedConstructor : LeanConstructor -> Prop
  | .public_rewrite_only => True
  | .template_support_only => True
  | .declared_source_only => True
  | .witness_payload_missing => True
  | .endpoint_payload_missing => True
  | .fail_closed_unjoined_row => True
  | .unsupported_coppersmith_endpoint => True
  | .explicit_root_witness => True
  | .endpoint_payload => True
  | .explicit_witness_endpoint_ready => False

theorem public_rewrite_only_denied :
    ¬ EndpointRecoveryAllowed LeanConstructor.public_rewrite_only := by
  simp [EndpointRecoveryAllowed]

theorem template_support_only_denied :
    ¬ EndpointRecoveryAllowed LeanConstructor.template_support_only := by
  simp [EndpointRecoveryAllowed]

theorem declared_source_only_denied :
    ¬ EndpointRecoveryAllowed LeanConstructor.declared_source_only := by
  simp [EndpointRecoveryAllowed]

theorem witness_payload_missing_denied :
    ¬ EndpointRecoveryAllowed LeanConstructor.witness_payload_missing := by
  simp [EndpointRecoveryAllowed]

theorem endpoint_payload_missing_denied :
    ¬ EndpointRecoveryAllowed LeanConstructor.endpoint_payload_missing := by
  simp [EndpointRecoveryAllowed]

theorem fail_closed_unjoined_row_denied :
    ¬ EndpointRecoveryAllowed LeanConstructor.fail_closed_unjoined_row := by
  simp [EndpointRecoveryAllowed]

theorem unsupported_coppersmith_endpoint_denied :
    ¬ EndpointRecoveryAllowed LeanConstructor.unsupported_coppersmith_endpoint := by
  simp [EndpointRecoveryAllowed]

theorem explicit_root_witness_alone_denied :
    ¬ EndpointRecoveryAllowed LeanConstructor.explicit_root_witness := by
  simp [EndpointRecoveryAllowed]

theorem endpoint_payload_alone_denied :
    ¬ EndpointRecoveryAllowed LeanConstructor.endpoint_payload := by
  simp [EndpointRecoveryAllowed]

theorem explicit_witness_endpoint_ready_allowed :
    EndpointRecoveryAllowed LeanConstructor.explicit_witness_endpoint_ready := by
  simp [EndpointRecoveryAllowed]

theorem denied_constructor_not_endpoint_recovery_evidence
    (c : LeanConstructor) :
    DeniedConstructor c -> ¬ EndpointRecoveryAllowed c := by
  cases c <;> simp [DeniedConstructor, EndpointRecoveryAllowed]

theorem endpoint_recovery_allowed_iff_explicit_witness_endpoint_ready
    (c : LeanConstructor) :
    EndpointRecoveryAllowed c ↔ c = LeanConstructor.explicit_witness_endpoint_ready := by
  cases c <;> simp [EndpointRecoveryAllowed]

end P192
