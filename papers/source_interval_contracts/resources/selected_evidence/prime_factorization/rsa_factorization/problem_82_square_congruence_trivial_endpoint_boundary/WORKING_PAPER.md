# Working Paper

This draft states only claims tied to `CLAIMS.yaml` evidence or explicitly
marked as work-in-progress.

## Work-In-Progress Boundary

P082 is a supplied-certificate endpoint-boundary track. W01 compares a valid
nontrivial square-congruence endpoint with a valid but gcd-trivial endpoint.

## W01 Supported Claim

For supplied square-congruence certificates, the endpoint check must classify
the selected plus/minus gcd branch before treating the row as a factor
certificate. The checked W01 Lean classifier separates endpoints with `gcd = 1`,
endpoints with `gcd = N`, and endpoints with `1 < gcd < N`; only the
strictly-internal gcd branch is connected to a P011-shaped `NontrivialFactor`
theorem.

The CPU replay supports the same boundary on two named retained fixtures:
P073/P036/P014 `32-0` is classified as nontrivial on both minus and plus gcd
branches with selected minus reason `selected_branch_nontrivial_factor`, while
P073/P036/P018 `32:0:uniform_residue_blake2b` is classified as gcd-trivial with
minus `N` and plus `1`. Both rows have zero expected-vs-observed mismatches in
`square_endpoint_replay_report.json`.

This is not a relation-generation, dependency-discovery, smoothness-yield,
asymptotic factoring, or practical RSA-break claim.

## W02 Packaging Target

The next paper-facing artifact should package W01, not expand its evidence
claim. The retained source inventory currently supports exactly the two
endpoint-relevant certificate rows above. A compact appendix note should list
the checked theorem names, row ids, gcd endpoints, endpoint classes, reason
codes, replay command, placeholder scan, and limitation that valid supplied
square congruences still require nontrivial gcd endpoints before they count as
factor certificates.

## W02 Appendix Boundary Package

W02 adds `appendix_endpoint_boundary_note.md`, `appendix_boundary_table.json`,
`verify_appendix_table.py`, `LEAN_BRIDGE_BLOCKER.md`, and `RESULT.md` under
`workstreams/P082-W02-endpoint-boundary-appendix-package/`.

The appendix table records P073/P036/P014 `32-0` with `N = 2386591561`,
`x = 781904`, `y = 20160`, minus gcd `47609` and plus gcd `50129`, both
classified nontrivial with zero mismatches. It records P073/P036/P018
`32:0:uniform_residue_blake2b` with `N = 3297186733`, `x = 238837180`,
`y = 238837180`, minus gcd `3297186733` classified `trivial_N` and plus gcd `1`
classified `trivial_one`, also with zero mismatches. The verifier checks these
table fields against the W01 replay report.

No additional W02 Lean bridge is promoted. The W02 bridge decision is a scope
boundary: W01 already checks the theorem-shaped classifier and named fixture
fragments, so W02 contributes the paper package and machine-readable table
rather than a distinct theorem.

## Manager Closure

P082 is closed as of 2026-05-22T11:35:58Z. The supported paper claim remains:
for supplied RSA-style square-congruence certificates, a valid square
congruence does not become a factor certificate until a selected plus/minus gcd
branch is strictly between `1` and `N`. The durable evidence is limited to the
W01 checked theorem fragments, the W01 two-row zero-mismatch replay, and the W02
verified appendix table. No broader retained-row coverage, relation generation,
dependency discovery, smoothness-yield, asymptotic factoring, or practical
RSA-break claim is promoted.
