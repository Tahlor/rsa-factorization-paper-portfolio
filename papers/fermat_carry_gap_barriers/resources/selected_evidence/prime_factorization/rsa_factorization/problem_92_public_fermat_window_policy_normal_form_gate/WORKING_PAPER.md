# Working Paper

This draft is intentionally sparse until `CLAIMS.yaml` contains checked
evidence. Do not promote claims here unless they are tied to evidence or marked
as conjectural/work-in-progress.

## Checked Finite Normal Form

P092-W01 lifts the P090 row-level source-label gate into a reusable endpoint
policy normal form. The checked replay consumes the passed P090 report,
normalizes all 25 P090 records, and adds 20 deterministic generated policy
specs from the five stored baseline rows.

The replay records zero endpoint-source mismatches and zero public-only
strict-reduction flags. The generated and replayed policies separate four
source classes: `public_predeclared`, `inclusive_fermat_equivalent`,
`supplied_gap_window`, and `factor_seeded`. Supplied-window reductions are
recorded only as side information, not public recovery from `N`; factor-seeded
policies are rejected from supported public claims.

The Lean theorem `inclusive_fermat_prefix_not_strict_reduction` checks a local
interval-count lemma: a policy window exactly equal to the inclusive Fermat
prefix from candidate 0 through the first square is not a strict
candidate-count reduction over inclusive Fermat accounting.

These claims are finite to the named P090 records and generated policy specs.
They do not establish a practical factoring method, public close-prime
detector, average-case RSA behavior, or asymptotic speed-up.

## Manager Close Note

Manager verification on 2026-05-22T17:04:09Z re-ran the W01 replay self-test,
JSON validations, Lean check, forbidden-token scan, and manifest SHA256
coverage check successfully. P92 is closed as a bounded section-level result:
the artifact is useful for source-discipline review of close-prime
Fermat-window claims, but it is not a standalone public factoring method.
