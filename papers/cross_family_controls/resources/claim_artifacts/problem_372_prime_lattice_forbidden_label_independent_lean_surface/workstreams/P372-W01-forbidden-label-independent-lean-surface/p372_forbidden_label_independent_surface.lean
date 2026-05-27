import Std

namespace P372ForbiddenLabelIndependentSurface

inductive P372Label where
  | aggregate_only
  | endpoint_payload_deleted
  | nontrivial_gcd_endpoint
  | rank_threshold_only
  | relation_scarcity_blocker
  | replay_field_missing
  | replayable_relation_endpoint
  | unsupported_lattice_endpoint
  deriving DecidableEq, Repr

inductive LabelRole where
  | forbidden_metadata_only
  | finite_predecessor_positive_control
  deriving DecidableEq, Repr

inductive P275MinimalityClass where
  | endpoint_deleted
  | permission_denied
  | relation_retained
  | relation_source_only
  | unsupported_prime_lattice_claim
  deriving DecidableEq, Repr

def allLabels : List P372Label :=
  [ .aggregate_only,
    .endpoint_payload_deleted,
    .nontrivial_gcd_endpoint,
    .rank_threshold_only,
    .relation_scarcity_blocker,
    .replay_field_missing,
    .replayable_relation_endpoint,
    .unsupported_lattice_endpoint ]

def forbiddenLabels : List P372Label :=
  [ .aggregate_only,
    .endpoint_payload_deleted,
    .rank_threshold_only,
    .relation_scarcity_blocker,
    .replay_field_missing,
    .unsupported_lattice_endpoint ]

def positiveControlLabels : List P372Label :=
  [ .nontrivial_gcd_endpoint,
    .replayable_relation_endpoint ]

def labelRole : P372Label -> LabelRole
  | .nontrivial_gcd_endpoint => .finite_predecessor_positive_control
  | .replayable_relation_endpoint => .finite_predecessor_positive_control
  | .aggregate_only => .forbidden_metadata_only
  | .endpoint_payload_deleted => .forbidden_metadata_only
  | .rank_threshold_only => .forbidden_metadata_only
  | .relation_scarcity_blocker => .forbidden_metadata_only
  | .replay_field_missing => .forbidden_metadata_only
  | .unsupported_lattice_endpoint => .forbidden_metadata_only

def p287RowCount : P372Label -> Nat
  | .aggregate_only => 41
  | .endpoint_payload_deleted => 10
  | .nontrivial_gcd_endpoint => 4
  | .rank_threshold_only => 8
  | .relation_scarcity_blocker => 76
  | .replay_field_missing => 8
  | .replayable_relation_endpoint => 3
  | .unsupported_lattice_endpoint => 6

def endpointPromotions : P372Label -> Nat
  | .nontrivial_gcd_endpoint => 4
  | .replayable_relation_endpoint => 3
  | .aggregate_only => 0
  | .endpoint_payload_deleted => 0
  | .rank_threshold_only => 0
  | .relation_scarcity_blocker => 0
  | .replay_field_missing => 0
  | .unsupported_lattice_endpoint => 0

def factorPromotions : P372Label -> Nat
  | .nontrivial_gcd_endpoint => 4
  | .replayable_relation_endpoint => 3
  | .aggregate_only => 0
  | .endpoint_payload_deleted => 0
  | .rank_threshold_only => 0
  | .relation_scarcity_blocker => 0
  | .replay_field_missing => 0
  | .unsupported_lattice_endpoint => 0

def p275MinimalityCount : P372Label -> P275MinimalityClass -> Nat
  | .aggregate_only, .relation_source_only => 41
  | .endpoint_payload_deleted, .endpoint_deleted => 10
  | .nontrivial_gcd_endpoint, .relation_retained => 4
  | .rank_threshold_only, .relation_source_only => 8
  | .relation_scarcity_blocker, .relation_source_only => 76
  | .replay_field_missing, .permission_denied => 8
  | .replayable_relation_endpoint, .relation_retained => 3
  | .unsupported_lattice_endpoint, .unsupported_prime_lattice_claim => 6
  | _, _ => 0

theorem eight_labels_indexed : allLabels.length = 8 := by
  rfl

theorem six_forbidden_labels_indexed : forbiddenLabels.length = 6 := by
  rfl

theorem two_positive_control_labels_indexed : positiveControlLabels.length = 2 := by
  rfl

theorem p287_rows_cover_156 :
    p287RowCount .aggregate_only
      + p287RowCount .endpoint_payload_deleted
      + p287RowCount .nontrivial_gcd_endpoint
      + p287RowCount .rank_threshold_only
      + p287RowCount .relation_scarcity_blocker
      + p287RowCount .replay_field_missing
      + p287RowCount .replayable_relation_endpoint
      + p287RowCount .unsupported_lattice_endpoint = 156 := by
  rfl

theorem p275_minimality_counts_cover_156 :
    p275MinimalityCount .aggregate_only .relation_source_only
      + p275MinimalityCount .endpoint_payload_deleted .endpoint_deleted
      + p275MinimalityCount .nontrivial_gcd_endpoint .relation_retained
      + p275MinimalityCount .rank_threshold_only .relation_source_only
      + p275MinimalityCount .relation_scarcity_blocker .relation_source_only
      + p275MinimalityCount .replay_field_missing .permission_denied
      + p275MinimalityCount .replayable_relation_endpoint .relation_retained
      + p275MinimalityCount .unsupported_lattice_endpoint .unsupported_prime_lattice_claim = 156 := by
  rfl

theorem forbidden_labels_have_zero_promotions
    (label : P372Label) :
    labelRole label = .forbidden_metadata_only ->
      endpointPromotions label = 0 /\ factorPromotions label = 0 := by
  cases label <;> intro h <;>
    simp [labelRole, endpointPromotions, factorPromotions] at h ⊢

theorem positive_controls_are_finite_predecessor_labels
    (label : P372Label) :
    labelRole label = .finite_predecessor_positive_control ->
      label = .nontrivial_gcd_endpoint
        \/ label = .replayable_relation_endpoint := by
  cases label <;> intro h <;> simp [labelRole] at h ⊢

theorem positive_control_promotion_counts_are_bounded :
    endpointPromotions .nontrivial_gcd_endpoint = 4
      /\ factorPromotions .nontrivial_gcd_endpoint = 4
      /\ endpointPromotions .replayable_relation_endpoint = 3
      /\ factorPromotions .replayable_relation_endpoint = 3 := by
  simp [endpointPromotions, factorPromotions]

theorem forbidden_label_row_counts :
    p287RowCount .aggregate_only = 41
      /\ p287RowCount .endpoint_payload_deleted = 10
      /\ p287RowCount .rank_threshold_only = 8
      /\ p287RowCount .relation_scarcity_blocker = 76
      /\ p287RowCount .replay_field_missing = 8
      /\ p287RowCount .unsupported_lattice_endpoint = 6 := by
  simp [p287RowCount]

theorem positive_control_row_counts :
    p287RowCount .nontrivial_gcd_endpoint = 4
      /\ p287RowCount .replayable_relation_endpoint = 3 := by
  simp [p287RowCount]

end P372ForbiddenLabelIndependentSurface
