# Dead-End Ledger

Record failed pivots, negative results, blockers, and whether each item is a
useful paper result or only an execution obstacle.

## 2026-05-21T17:56:21Z: No Positive Excess for Tested Transcript Policies

P006-W01 tested named bounded adaptive transcript policies with `t <= 4` and
modulus products in `{105, 1155, 15015}`. The zero-false-negative selector
policies did not beat the P002 fixed modulus-product QR baseline by `10x`; they
retained at least as many candidates as the fixed full-modulus predicate. The
stricter veto policies pruned more only while rejecting true Fermat candidates
on the tested rows.

This is a useful negative result, not an execution blocker. It points to a
possible periodic-transcript barrier formalization for last-`t` observation
rules whose observations are functions of `a mod M`.

## 2026-05-21T18:10:24Z - Route closed after periodic-transcript barrier

Manager review closed P006 rather than creating P006-W03. The decision basis is
the completed P006-W01/P006-W02 pair: 504 benchmark rows, 504 verified
periodicity audits, zero false negatives for the named adaptive selector
policies, no `10x` improvement over the P002 fixed modulus-product QR baseline,
and a Lean-checked theorem showing last-`t` rules over period-`M` observations
reduce after warmup to fixed periodic predicates with P002-style count bounds.

This is a useful bounded barrier, not a theorem against all adaptive filters.
Larger reruns or minor reparameterizations of the same QR-mask transcript
policies are deprecated for this route unless a future candidate supplies a
materially different adaptive state or observation source outside the periodic
`a mod M` transcript model.
