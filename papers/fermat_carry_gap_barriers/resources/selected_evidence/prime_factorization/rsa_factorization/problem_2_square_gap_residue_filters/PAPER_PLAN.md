# Paper Plan

Working title: Residue Filters and Barriers for RSA Square-Gap Search

Target contribution:

- A sound framework for testing residue filters in Fermat/square-gap
  factorization.
- Deterministic CPU benchmarks on balanced semiprimes and close-prime controls.
- A Lean-checked proof of fixed-filter soundness and a Lean-checked
  complete-period density baseline for fixed predicates on `a mod M`.
- A Lean-checked arbitrary-interval boundary-effect lemma connecting the
  fixed-predicate density baseline to actual Fermat scan windows, with endpoint
  error at most `2 * M`.
- A concise bounded negative result for cosmetic Fermat residue filters:
  fixed predicates on `a mod M` give only their one-period allowed-residue
  density up to endpoint effects.

Claim boundary:

Finite pruning ratios are not asymptotic speed-ups. Any positive claim must
state the sampled distribution and the exact soundness theorem. Any negative
claim must separate observed failure from a proved density limitation.

Immediate write-up state:

- P002-W06 completed the manuscript polish. `WORKING_PAPER.md` now has a
  compact short-note section with motivation, setup, theorem/proposition
  sequence, empirical confirmation, limitations, and conclusion. Each
  theorem/proposition-level statement cites the supporting artifact and
  verification command.

Paper decision:

- Manager review 2026-05-21T17:39:45Z closes the active problem slot. The
  bounded-barrier section is ready for a short negative-result note, and the
  fixed-predicate research route is exhausted at the current claim boundary.
  A new research branch should be opened only if it leaves fixed predicates on
  `a mod M` and has a concrete RSA/Fermat claim boundary and falsifiable
  CPU-local success metric. This manager turn rechecked the manifest,
  benchmark self-test, and P002-W02 through P002-W04 Lean certificates after
  reviewing the completed P002-W01 through P002-W06 result stack and latest
  manager review.
