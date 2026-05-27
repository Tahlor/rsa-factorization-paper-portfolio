# Dead-End Ledger

Record failed pivots, negative results, blockers, and whether each item is a
useful paper result or only an execution obstacle.

## 2026-05-21: P016-W01 Branch-Collapse Gate Not Met

`P016-W01-lift-tree-density-enumerator` found no branch-collapse row satisfying
the required gate of zero true-midpoint false negatives and at least 10x
pruning beyond fixed predicate density. This is useful negative evidence, not
an execution blocker: all true midpoint residues were retained, all final rows
had ambiguity witnesses, and the artifact is reproducible from the workstream
script.

Decision implication: pursue only a Lean-ready finite ambiguity theorem target
or route closure as a fixed-density ambiguity barrier unless a manager records
new evidence for an independent branch-collapse rule.

## 2026-05-21: Positive Branch-Collapse Route Closed For W01 Grid

Manager decision at 2026-05-21T22:44:03Z: close branch-collapse follow-up for
the completed generated grid. The basis is the W01 summary: 192 exact rows,
zero true-midpoint false negatives, 30 final-level ambiguity witnesses, and
zero rows satisfying the required 10x beyond-fixed-density pruning gate.

This is not a global impossibility theorem. It is a scoped negative decision
for the tested generated semiprimes and named modulus chains. The only active
continuation is finite ambiguity certification from the existing final-level
witnesses.

## 2026-05-21: W02 Finite Ambiguity Certification Completed

`P016-W02-final-row-ambiguity-certificate` independently verified the 30 W01
final-level ambiguity witnesses. The certificate confirms that each final row
has the true midpoint residue and a distinct allowed witness for the public
predicate modulo the recorded final `M`.

This is useful barrier evidence: it strengthens the non-uniqueness claim for
the tested grid and leaves no positive branch-collapse evidence in the W01/W02
artifact chain.

## 2026-05-21: P016 Route Closed After W01/W02

Manager decision at 2026-05-21T22:51:25Z: close P016 instead of opening a
`P016-W03` order. The basis is that W01 satisfied the declared ambiguity-side
success metric over three bit sizes and five named modulus families, while W02
independently certified all 30 final-level ambiguity witnesses. The positive
branch-collapse route remains unsupported, and the remaining Lean encoding
target is optional formalization polish rather than a new RSA-factorization
solver step.
