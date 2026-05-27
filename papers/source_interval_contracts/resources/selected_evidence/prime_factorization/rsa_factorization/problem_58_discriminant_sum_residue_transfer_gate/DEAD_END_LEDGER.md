# Dead-End Ledger

Record failed pivots, negative results, blockers, and whether each item is a
useful paper result or only an execution obstacle.

## Manager Review - 2026-05-22T07:40:58Z

No dead end is recorded yet. The initial route is narrow enough for one
CPU-local catalogue because it has explicit P012 and P015/P026 baselines. Stop
after W01 if every induced discriminant row is equivalent to, or worse than,
direct CRT enumeration under the predeclared metric.

## Worker Result - 2026-05-22T07:52:52Z

P058-W01 produced a useful finite barrier result rather than a positive
transfer family. The catalogue covers 165 rows over the 15 P015 fixture samples
and 11 moduli, with zero induced-`D` congruence mismatches but zero rows beating
the direct CRT baseline by the predeclared 10x/exact-recovery metric.

This is useful negative evidence for the current route: in the tested finite
catalogue, the sum-residue to discriminant-residue transfer is not stronger
than direct CRT enumeration under the same explicit side information.

## Manager Closure - 2026-05-22T07:59:50Z

Closed the route as a useful finite barrier rather than opening a speculative
successor. The closure basis is P058-W01's 165-row catalogue: 15 P015 fixture
semiprimes, 11 moduli, zero induced-`D` congruence mismatches, zero rows with a
10x candidate reduction against direct CRT enumeration, and zero exhaustive
exact transfer factor-recovery rows.

The remaining theorem statement would only formalize the algebraic transfer
identity already used by the catalogue and would not create a distinct
RSA-factorization work order. No ordinary-RSA leakage, public-`N` recovery
route, Coppersmith handoff, large-modulus result, GNFS relevance, or practical
RSA break is supported.
