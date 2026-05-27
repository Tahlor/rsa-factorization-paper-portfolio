# Working Paper

This draft is intentionally sparse until `CLAIMS.yaml` contains checked
evidence. Do not promote claims here unless they are tied to evidence or marked
as conjectural/work-in-progress.

## Working Scope

Problem 26 separates exact-discriminant recovery from residue-only speculation.
Exact `D` remains a catastrophic certificate-side input as formalized by P015;
this problem asks for a lower-bound family showing that `D mod M` can leave a
non-singleton candidate-discriminant set under explicit interval hypotheses.

## W01 Evidence

W01 supports a bounded finite family and theorem target. The verifier selects
the P015 residue family `M = 16` and checks 15 rows across bit sizes `32`,
`48`, `64`, `80`, and `96`. For each row, it recomputes the number of natural
numbers `d` in the recorded candidate-discriminant interval `[L,H]` satisfying
`d % 16 = r`, matches the source `candidate_space_size`, and records two
candidate `D` examples satisfying the same interval/residue predicate. The
minimum recomputed congruence count among selected rows is `67,104,768`.

This evidence supports the following bounded statement: in the selected P015
intervals, explicit residue side information `D mod 16 = r` leaves a
non-singleton candidate-discriminant set. It does not support a claim that
ordinary RSA moduli leak `D`, that residue side information factors RSA moduli,
or that the candidate examples are multiple valid factor-pair discriminants.

The reusable theorem target is the natural-number lemma that if an interval
`[L,H]` contains at least two numbers congruent to `r` modulo a positive
modulus `M`, then the residue candidate set is non-singleton.

## W02 Lean Certificate

W02 checks a standalone Lean version of the witness-form theorem target. The
theorem `residueCandidates_nonSingleton_of_two_witnesses` proves that if two
distinct natural numbers both lie in `[L,H]` and both satisfy the same explicit
residue predicate `d % M = r`, then the predicate-level interval/residue
candidate set is non-singleton. The file also checks the compact constant
instance `p026_w01_compact_row_nonSingleton`.

This Lean certificate supports the reusable theorem shape only. The finite
P015-family instantiation remains supported by W01 CPU verification, not by
Lean parsing of the witness artifact. The result still does not support a
claim that ordinary RSA moduli leak `D`, that residue side information factors
RSA moduli, or that the candidate examples are multiple valid factor-pair
discriminants.

## Closure Note

Manager review 2026-05-22T04:00:27Z closes this route as success-metric
complete. The supported paper contribution is the finite W01 `M = 16`
candidate-discriminant ambiguity family plus the W02 Lean-checked witness-form
non-singleton theorem. No additional solver work order is opened inside this
problem.
