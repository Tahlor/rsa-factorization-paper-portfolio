# Dead-End Ledger

Record failed pivots, negative results, blockers, and whether each item is a
useful paper result or only an execution obstacle.

Problem 21 is closed as of manager review 2026-05-21T23:56:30Z. P008-W04
closes exact local WECP-w ambiguity only; it was a baseline for W01, not the
dead end for global carry consistency. The closing basis is W01's larger-size
cutoff rows plus W02's public recurrence explanation of early binary branching.

## 2026-05-21 P021-W01 Global Carry-Prefix Counter

Attempted pivot: use full public schoolbook carry-chain consistency as a source
of forced factor bits beyond the P008 local-window ambiguity baseline.

Result: mixed evidence, not an execution blocker. The W01 counter completed the
24-bit and 32-bit generated samples exactly and met the positive continuation
metric on those adjacent sizes. At 40 and 48 total bits, the same deterministic
traversal hit the 250,000 live-state cutoff after 19 processed columns with
zero nonpublic forced-bit fraction.

Current implication: this supports only a small-instance positive continuation
claim plus a larger-size branch-growth risk for the implemented carry-prefix
state space. Manager review on 2026-05-21T23:39:14Z kept the route active for
one narrow W02 proof note, not for solver benchmarking. If W02 cannot extract a
public recurrence invariant beyond the observed early binary growth, this route
should be closed as a branch-growth barrier.

## 2026-05-21 P021-W02 Carry-Prefix Growth Note

Attempted pivot: isolate a public carry-recurrence invariant from W01's early
live-state growth that could justify a later Lean-check work order or stronger
factor-bit forcing claim.

Result: useful negative evidence, not an execution blocker. W02 derives the
early doubling directly from the public schoolbook column equation: before the
balanced top-bit column, the new factor bits appear only as `p_k + q_k`, so
each live prefix has exactly two parity-compatible successors. The W01 exact
24-bit and 32-bit rows stop doubling first at their top-bit columns. The 40-bit
and 48-bit rows hit the live-state cutoff at column 18 with zero nonpublic
forced-bit fraction before comparable filtering can occur.

Current implication: W02 does not support a Lean proof-skeleton continuation
for stable public factor-bit forcing. It supports closing or deprecating this
global carry-chain successor route as a branch-growth barrier, unless a future
work order identifies a new public pruning invariant outside the W01/W02
recurrence.

Manager closure 2026-05-21T23:56:30Z: route closed as a useful barrier result,
not an execution blocker. No additional solver order is warranted from the
current artifacts. Reopen only for a distinct public pruning invariant outside
the W01/W02 recurrence and still bounded to RSA-style semiprime factorization.
