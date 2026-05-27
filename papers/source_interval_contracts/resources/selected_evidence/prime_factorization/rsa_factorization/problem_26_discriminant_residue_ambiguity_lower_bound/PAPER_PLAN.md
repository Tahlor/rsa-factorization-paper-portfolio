# Paper Plan

## Target Shape

A finite ambiguity theorem for discriminant-residue leaks, separating exact-D certificates from residue speculation.

## Core Claim

Supported W01 claim: for the selected P015 residue family with `M = 16`, each
named balanced-semiprime candidate-discriminant interval `[L,H]` contains at
least two natural-number candidate discriminants satisfying `D mod 16 = r`.
The reusable theorem target states the general congruence-count condition under
which explicit `D mod M` side information leaves a non-singleton
candidate-discriminant set. The claim is about ambiguity of explicit
discriminant side information, not factor recovery from ordinary RSA moduli.

## Baseline

P015 exact-D recovery and finite ambiguity catalogue:

- `problem_15_discriminant_residue_ambiguity_barrier/workstreams/P015-W01-discriminant-residue-catalogue/discriminant_residue_catalogue_results.json`
- `problem_15_discriminant_residue_ambiguity_barrier/workstreams/P015-W02-exact-d-proof-and-ambiguity-certificate/EXACT_D_THEOREM_TARGET.md`
- `problem_15_discriminant_residue_ambiguity_barrier/workstreams/P015-W03-exact-d-lean-formalization/ExactDRecovery.lean`

## Figure/Table/Theorem Plan

- Table: W01 provides one compact residue-modulus family extracted from P015
  rows, with `bit_size`, `sample_id`, `N`, `[L,H]`, `M = 16`, residue,
  congruence count, and two candidate `D` examples.
- Theorem target: W01 provides a natural-number congruence-count lemma target
  over intervals showing non-singleton candidate discriminants under
  `D mod M` side information.
- Lean theorem: W02 checks
  `residueCandidates_nonSingleton_of_two_witnesses`, a standalone
  predicate-level witness theorem proving that two distinct interval/residue
  witnesses make the candidate predicate non-singleton. W02 also checks the
  compact instance `p026_w01_compact_row_nonSingleton`; the full W01 table
  remains CPU-verified rather than encoded in Lean.

## Reviewer Risks

- Candidate-discriminant ambiguity is weaker than compatible factor-pair
  ambiguity; do not upgrade the claim unless a worker explicitly verifies
  multiple valid factor pairs for the same public data and leakage predicate.
- P015 examples are generated CPU-local fixtures, not evidence that ordinary
  RSA moduli leak `D`.
- The result must not become a table-copy of P015; W01 must isolate a reusable
  residue-family statement or close the route.

## Next Thread To Tug

Route closed 2026-05-22T04:00:27Z. Any manuscript use should integrate only the
W01 finite family and the W02 checked theorem names, keeping the finite-family
claim tied to the W01 witness artifact. The optional cardinality formalization
remains unnecessary for the current witness-form claim unless a reviewer
specifically asks for a cardinal-count theorem.
