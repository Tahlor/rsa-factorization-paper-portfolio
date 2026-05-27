# Dead-End Ledger

Record failed pivots, negative results, blockers, and whether each item is a
useful paper result or only an execution obstacle.

## 2026-05-21T18:04:42Z Manager Check

No route is closed yet. The main stop risk is that the finite Fermat-step
statement may be too tautological unless the worker can state it as a reusable,
claim-bounded barrier for non-close-prime semiprimes. If so, close the route
rather than spawning broader distributional or residue-filter work.

## 2026-05-21T18:11:57Z P009-W01 Lean Scope Blocker

P009-W01 did not close the route as a dead end, but it exposed a proof-scope
blocker for the full lower-bound theorem. Standalone Lean 4.29.1 on this host
does not expose `Nat.ceilSqrt`; the workstream therefore used an
`IsCeilSqrtWitness` predicate and checked only the explicit-gap identity plus a
scan-length unfolding lemma. A full first-success theorem would need a later
narrow proof pass for ceil-square-root bounds, parity, and semiprime
factor-pair uniqueness. This is useful reviewer-risk evidence, not an external
compute blocker.

## 2026-05-21T18:15:21Z Manager Route Decision

The route is not closed yet. The existing certificate leaves a narrow,
RSA/Fermat-specific proof target that can be attempted without remote compute,
prime-distribution assumptions, or residue-density experiments. Open W02 for
one Lean proof pass using `IsCeilSqrtWitness`. If W02 cannot convert the
skeleton into a reusable first-success lower-bound theorem, the next manager
should close or deprecate this proof route unless the blocker is a small,
well-isolated missing lemma.

## 2026-05-21T18:20:00Z P009-W02 First-Success Route Closure

P009-W02 did not prove the full first-success theorem from the original
odd-factor hypotheses. It produced a checked Lean reduction showing that the
target follows from an added finite assumption,
`AllFermatSquareGapsAtOrAfter N A`, but that assumption is exactly the missing
minimal-midpoint/factor-pair uniqueness content. Arbitrary odd factors
`p <= q` do not suffice when another factor pair is closer, and proving the RSA
semiprime case would require a separate uniqueness theorem not supplied by this
narrow Std-only pass.

This closes the ceil-witness proof route as a tautological repackaging with no
publishable barrier value beyond P009-W01's finite identity and deterministic
witness table, unless a future manager identifies a narrow, paper-useful
factor-pair uniqueness lemma.

## 2026-05-21T18:26:29Z Manager Problem Closure

Manager verification reran the W01 witness self-test, W01 Lean certificate, W02
Lean reduction certificate, and JSON syntax checks successfully. The problem is
closed rather than assigned another work order because the remaining theorem
would require a separate factor-pair uniqueness/minimal-midpoint development.
That is outside this track's narrow Fermat gap interval density barrier route
and would risk widening into generic factorization formalization rather than a
new RSA-specific mechanism.
