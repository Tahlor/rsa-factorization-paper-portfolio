# Working Paper

## Current Checked Claim

P011-W01 provides a standalone Lean certificate kernel for supplied RSA
semiprime factor certificates. The checked artifact defines
`NontrivialFactor N d`, requiring `d ∣ N`, `1 < d`, and `d < N`, and includes
validators for two certificate formats: square-congruence gcd certificates and
direct divisor-product witnesses.

The kernel checks toy examples for a square-congruence gcd certificate on
`N = 15` and a direct divisor-product certificate on `N = 21`.

## Boundary

This is a proof-carrying verifier, not a factor generator. It does not prove
that any relation search will find certificates at RSA sizes, improve
asymptotic factoring complexity, or break practical RSA moduli.

## Integration Gap

P011-W02 adds a portable JSON representation,
`p011-factor-certificate-v1`, for three supplied-certificate variants:
`square_congruence_gcd_minus`, `square_congruence_gcd_plus`, and
`direct_product`. Its CPU-local validator checks the included fixtures by
recomputing modular square congruences, selected-branch gcd equalities, direct
product equalities, and strict nontriviality bounds.

The W02 validator is an integration precheck, not proof-carrying evidence. A
future JSON-to-Lean emitter could connect validated JSON fixtures to the W01
kernel, but that proof-producing bridge has not been implemented in W02.

## Bridge Order Outcome

P011-W03 built that bridge for the fixed W02 fixture set only. W02 valid JSON
fixtures deterministically emit Lean examples, the W02 invalid fixture is
rejected before emission, and the generated Lean file checks against the W01
certificate boundary.

## JSON-To-Lean Fixture Bridge

P011-W03 implements the fixed bridge for the W02 fixture set. The emitter first
uses the W02 validator logic and accepts only fixture cases marked `accept`.
For the valid fixture set it emits `generated_w02_fixtures.lean`, which prepends
the W01 kernel text with provenance and appends Lean examples for the minus-gcd
fixture on `N = 15`, the plus-gcd fixture on `N = 15`, and the direct-product
fixture on `N = 21`.

The generated Lean file checks locally. The invalid W02 fixture is rejected
before output. The checked claim is limited to these named fixtures and the W01
certificate boundary; the Python validator and emitter remain untrusted
precheck and generation tools for paper purposes.

## Manager Disposition

Manager review 2026-05-21T18:54:11Z closes P011 as a completed
proof-carrying certificate-kernel route. The note should claim only that
supplied square-congruence gcd, plus-branch gcd, and direct-product toy
fixtures can be represented in the fixed JSON format and emitted to Lean
examples that check against the standalone kernel. It should not claim relation
generation, asymptotic factoring improvement, or practical RSA breakage.
