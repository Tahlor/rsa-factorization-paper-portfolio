# P026-W02 Result: Lean Residue-Candidate Non-Singleton Certificate

## Summary

This workstream adds a standalone Lean certificate for the W01 witness-form
theorem target. The checked theorem
`residueCandidates_nonSingleton_of_two_witnesses` states that if two distinct
natural numbers both lie in a closed interval `[L,H]` and both satisfy the same
explicit residue predicate `d % M = r`, then the corresponding
interval/residue candidate predicate is non-singleton.

The certificate also includes `p026_w01_compact_row_nonSingleton`, a tiny
constant instantiation with `[L,H] = [0,16]`, `M = 16`, `r = 0`, and witnesses
`0` and `16`. This is only a compact sanity instance of the theorem shape; it
does not copy or formalize the full W01 witness table.

## Artifacts

- `residue_candidate_certificate.lean`: standalone Lean file using `import Std`.

## Verification Commands

```text
lean problem_26_discriminant_residue_ambiguity_lower_bound/workstreams/P026-W02-residue-candidate-lean-formalization/residue_candidate_certificate.lean
rg -n "<work-order forbidden-token pattern>" problem_26_discriminant_residue_ambiguity_lower_bound/workstreams/P026-W02-residue-candidate-lean-formalization
```

The Lean command exited successfully. The `rg` command returned no matches.

## Pass/Fail Criteria

Passed:

- The W02 workstream contains a standalone Lean file and this `RESULT.md`.
- The claimed theorem file checks locally with `lean`.
- The claimed theorem file contains no placeholder or trust-bypass constructs
  matching the work-order verifier pattern.
- The artifact proves the witness-form theorem target without broadening beyond
  explicit residue side information for candidate discriminants.

Not pursued:

- The optional `Finset.Icc` cardinality theorem was not included. In this bare
  local setup, the available standalone `import Std` path did not expose the
  needed set/cardinality APIs in a clean one-pass proof. This is not needed for
  the required witness-form certificate.

## Paper Impact

This strengthens the paper state by converting the W01 Lean-ready witness-form
target into a locally checked reusable theorem. It supports only the abstract
natural-number implication from two interval/residue witnesses to a
non-singleton candidate-discriminant predicate. It does not add a practical RSA
break, ordinary-RSA leakage claim, factor-pair ambiguity claim, asymptotic
speed-up, Coppersmith claim, GNFS claim, GPU/remote-compute result, paid API
result, or new semiprime sweep.

## Claim Boundary

The Lean artifact verifies the predicate-level witness theorem and one compact
constant instance. The finite P015-family evidence remains the W01 CPU artifact.
The W02 theorem does not parse JSON, does not certify all 15 W01 rows in Lean,
and does not verify square, parity, multiplication, or factor-pair conditions
for candidate values.
