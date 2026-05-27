# Working Paper

This draft is intentionally sparse until `CLAIMS.yaml` contains checked
evidence. Do not promote claims here unless they are tied to evidence or marked
as conjectural/work-in-progress.

## W01 Evidence Note

`P096-W01-mixed-bit-phi-direct-intersection-catalogue` supplies the first
checked evidence for this problem. In 90 deterministic generated toy
RSA-style semiprime rows, the replay keeps p-bit predicates and phi(N)
intervals as explicit source labels and compares bit-only, phi-only, and mixed
direct-intersection candidate widths. The checked claim is finite-row only:
there were zero true-factor containment failures and zero rows claiming a
factoring improvement beyond direct source intersection; all 90 mixed singleton
rows carry accepted divisibility certificates.

## W02 Source-Set Note

`P096-W02-source-set-proof-note` adds a proof-note formulation for the reusable
source accounting statement. For a row with an explicitly supplied p-bit
predicate, let `B` be the finite set of odd p-bit candidates satisfying that
predicate. For an explicitly supplied closed phi(N) interval, let `F` be the
finite set obtained by scanning the interval through `s = N - phi + 1`,
requiring a square discriminant, and checking `p*q=N`. The mixed gate `M`
requires both supplied-source predicates, so the proof note records the
definitional equality `M = B ∩ F` by both inclusions. A factor-recovery row is
accepted only under the singleton divisibility certificate condition
`M = {p0}` with `p0` a nontrivial divisor of `N`.
