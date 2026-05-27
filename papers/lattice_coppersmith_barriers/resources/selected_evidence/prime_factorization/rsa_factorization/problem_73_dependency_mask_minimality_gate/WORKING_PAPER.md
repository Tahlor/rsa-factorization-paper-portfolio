# Working Paper

This draft is a bounded appendix note. W02 turned the W01 table below into a
paper-facing boundary note and a checked standalone Lean bridge to the P061/P011
endpoint shape. Manager review 2026-05-22T09:52:16Z closed P073 as a completed
supplied-mask appendix route.

## Working Boundary

P073 is about certificate hygiene for supplied finite relation masks. The
paper-facing separation is:

1. a relation stream may reach a rank threshold;
2. a supplied dependency mask may certify an aggregate square congruence;
3. optional supplied-mask minimality may certify that no earlier/smaller prefix
   mask already gave the same zero-parity dependency;
4. only after square congruence and nontrivial gcd bounds are checked does the
   P011 endpoint certify a factor.

W01 supplies the first checked evidence for this boundary. The CPU replay
checks the P036/P014 `32-0` mask `[6, 8]`, the P036/P018
`32:0:uniform_residue_blake2b` mask `[0, 14, 23, 32]`, and an explicit toy
valid-but-nonminimal mask. The Lean file checks a finite supplied-mask
predicate and concrete accepted/rejected examples. These facts support only
named finite supplied fixtures.

## W01 Table Draft

| fixture | mask | validity | minimality | endpoint branch |
| --- | --- | --- | --- | --- |
| P036/P014 `32-0` | `[6, 8]` | pass | pass | nontrivial minus gcd, `47609 * 50129 = 2386591561` |
| P036/P018 `32:0:uniform_residue_blake2b` | `[0, 14, 23, 32]` | pass | pass | square-congruent but gcd-trivial |
| P073 toy | `[0, 1, 2, 3]` | pass | reject | valid mask has proper zero submask `[0, 1]` |

## Bridge Target

The appendix claim should remain one-way and certificate-local: a supplied mask
minimality check is an optional side condition for a supplied dependency mask.
The actual square-congruence and factor endpoint must still come from a
separate P061/P011-style certificate. This prevents the paper from implying
that prefix minimality discovers a dependency, improves relation yield, or
factors an RSA modulus by itself.

## W02 Appendix Bridge

W02 adds `workstreams/P073-W02-appendix-boundary-bridge/appendix_boundary_bridge.md`,
which turns the W01 table into a paper-facing appendix note. The note states
that the P073 supplied-mask minimality gate does not generate relations,
discover dependencies, prove smoothness yield, replace P061's supplied
aggregate square-congruence certificate, or replace P011's gcd endpoint.

W02 also adds the checked standalone Lean bridge
`minimality_boundary_bridge.lean`. Its theorem names
`sideConditionPreservesMinusGcdEndpoint` and
`sideConditionPreservesPlusGcdEndpoint` carry a supplied-mask side condition
beside a supplied aggregate square-congruence certificate and nontrivial gcd
bounds, then return the same P011-shaped nontrivial factor endpoint.
