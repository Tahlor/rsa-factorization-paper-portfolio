# Dead-End Ledger

Record failed pivots, negative results, blockers, and whether each item is a
useful paper result or only an execution obstacle.

## 2026-05-21: P010-W01 Coppersmith Follow-Up Gate

P010-W01 compared every generated truncation row against an accounting-only
Coppersmith proxy with variables, root bound, missing-bit count, and a
follow-up justification flag. In the generated 450-row table, no row was marked
as mathematically justified for shift synthesis because no proxy gave a
verified smaller root bound than direct exact-leak enumeration.

Classification: useful negative evidence for this bounded catalogue, not a
proof that no Coppersmith formulation exists.

Manager disposition: do not open Coppersmith shift synthesis from P010-W01.
The only open follow-up is P010-W02, a proof-semantics note for exact-leak
factor equivalence and truncated candidate-space definitions. If P010-W02 does
not uncover a sharper theorem target, close the problem as a direct-enumeration
barrier route.

## 2026-05-21: P010-W02 Sharper Theorem Target Check

P010-W02 produced the hand-checkable proof note for exact symmetric leak
semantics and truncated candidate spaces. The note found no current row family
or reproducible metric that beats direct exact-leak enumeration. The only
sharper theorem target left by the artifact is optional machine-checking of the
same propositions and definitions; no Lean work was performed or claimed.

Classification: useful barrier clarification and reviewer-risk reduction, not
an execution blocker.

Manager disposition: P010 is closed as a direct-enumeration barrier catalogue.
Optional machine-checking of the P010-W02 propositions is formalization polish,
not a live blocker or a reason to keep this route active.
