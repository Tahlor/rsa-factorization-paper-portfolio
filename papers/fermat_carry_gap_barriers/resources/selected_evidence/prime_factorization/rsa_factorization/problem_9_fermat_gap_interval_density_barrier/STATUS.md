# Status

Current State: Closed on 2026-05-21T18:26:29Z. P009-W01 and P009-W02 are
complete, and no additional narrow solver work order is open. The durable
result is finite Fermat-step evidence: a checked explicit-gap identity, a
deterministic 40-160 bit witness table, and a checked reduction showing why the
original first-success theorem still needs a separate factor-pair
uniqueness/minimal-midpoint lemma.

Latest Artifact Assessment: `workstreams/P009-W01-fermat-step-gap-lower-bound/`
contains `RESULT.md`, `fermat_step_gap_certificate.lean`, and
`fermat_step_gap_witnesses.py`. The Lean command checks the explicit-gap
identity `A*A = p*q + g*g` when `q = p + 2*g` and `A = (p + q) / 2`. The Python
self-test generated `artifacts/fermat_step_gap_witnesses.json` and verified five
balanced odd semiprimes from 40 to 160 bits, with first square gaps at `A` and
exact Fermat steps 7, 15, 31, 63, and 127.

Manager Review 2026-05-21T18:15:21Z: local verification reran successfully for
the Python witness self-test, the Lean certificate, and JSON manifest/table
syntax. The route is not exhausted yet because the existing skeleton isolates a
small Lean target: prove, or sharply block, the finite first-success theorem
using the already-defined `IsCeilSqrtWitness` predicate instead of relying on
unavailable `Nat.ceilSqrt`.

Latest Artifact Assessment: `workstreams/P009-W02-first-success-ceil-witness-proof/`
contains `RESULT.md` and `fermat_first_success_reduction.lean`. The Lean
command checks ceil-witness bounds, the explicit-gap success identity, and a
reduction theorem `first_success_from_explicit_gap_minimality`. That theorem
requires the added finite assumption `AllFermatSquareGapsAtOrAfter N A`, so it
does not prove first success from the original odd-factor hypotheses alone.

Manager Closure 2026-05-21T18:26:29Z: local verification reran successfully for
the W01 Python witness self-test, W01 Lean certificate, W02 Lean reduction, and
JSON artifact syntax. The route is closed because the only remaining theorem is
the missing minimal-midpoint/factor-pair uniqueness statement; assigning that as
another order here would widen the track beyond this Fermat gap interval barrier.
Do not broaden into prime-distribution assumptions, residue-density work, GNFS
tuning, or practical RSA-break claims.

Next Action: none inside problem_9. Let the scheduler/researcher backlog refill
the active slot if needed.

Blocker: the full Lean lower-bound theorem is not proved. P009-W02 shows that
the no-earlier-success part follows once a minimality assumption says all
Fermat square-gap representations of `N` occur at or after `A`, but that is the
substantive factor-pair uniqueness/minimal-midpoint theorem still missing. With
arbitrary odd factors `p <= q`, the statement is not valid when another factor
pair is closer, so the route is currently a tautological reduction rather than
a standalone publishable barrier theorem.
