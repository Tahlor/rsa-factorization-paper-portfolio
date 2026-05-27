# Working Paper

This draft is intentionally sparse until `CLAIMS.yaml` contains checked
evidence. Do not promote claims here unless they are tied to evidence or marked
as conjectural/work-in-progress.

## P259-W01 Endpoint Permission Guard

W01 adds a finite replay and formal guard for the local P174/P179/P187/P211/P230
square-gap and Fermat policy artifacts. The replay maps 11,891 retained rows or
mutations into the P259 constructors
`balance_ratio_only`, `fermat_window_rounding_policy_only`,
`aggregate_under_specified`, `source_only`, `payload_deleted`,
`exact_square_endpoint`, `direct_divisibility_endpoint`,
`endpoint_payload_present`, and `unsupported_square_gap_claim`.

The checked artifact supports a permission-boundary claim only: balance-ratio,
Fermat-window/rounding-policy, aggregate or under-specified, source-only,
payload-deleted, and unsupported square-gap/Fermat labels are denied as endpoint
factor evidence unless retained exact-square, direct-divisibility/first-success,
or endpoint-payload evidence is present. The replay reports zero unmapped
labels, zero inherited drift or silent drops, and zero denied-constructor
promotions; the Lean theorem
`allowed_permission_implies_retained_positive_evidence` checks in
`p259_w01_endpoint_permission_guard.lean`.

This is section or appendix material for a square-gap/Fermat artifact guard. It
does not claim a new factorization method, public-N factor recovery, Fermat
scan, near-square search, asymptotic speed-up, lattice/GNFS progress, GPU or
remote-compute relevance, paid API use, private credentials, bounties,
leaderboards, or practical RSA breakage.
