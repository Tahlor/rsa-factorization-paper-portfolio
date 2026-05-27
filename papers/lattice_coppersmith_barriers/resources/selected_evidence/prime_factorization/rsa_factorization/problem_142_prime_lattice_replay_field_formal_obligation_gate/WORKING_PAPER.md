# Working Paper

This draft states only claims tied to `CLAIMS.yaml` and the local W01 evidence.

## Current Result

P142-W01 turns the P124 finite endpoint-boundary labels into a Lean-checkable
permission gate. The checked paper statement is limited to retained toy
RSA-style evidence: aggregate lattice/CVP relation rows, retained rank-threshold
replay rows without accepted endpoint payload, endpoint-payload rows without
same-row lattice replay, and unsupported lattice-factor claim rows are denied
factor-certificate status by the finite P142 permission predicate.

The fixture covers exactly the 61 P124 verdict rows: 41
`aggregate_only_no_endpoint`, six `retained_rank_threshold_replay`, eight
`endpoint_payload_without_lattice_replay`, three
`replayable_dependency_endpoint`, and three
`unsupported_lattice_factor_claim`. The permission counts are 41
`factor_certificate_denied`, six `replay_only_denied`, eight
`endpoint_without_replay_denied`, three `replayable_endpoint_allowed`, and three
`unsupported_claim_denied`.

The positive `replayable_endpoint_allowed` constructor is a finite permission
example only. It does not assert that any row factors a named RSA modulus, and
it does not claim new relation discovery, lattice/CVP/GNFS progress, or
practical RSA breakage.

## Manager Closure

The P142 route is complete as a section-level finite formal gate. The reusable
paper contribution is the checked obligation predicate and 61-row table, not a
new factoring method or endpoint discovery result.
