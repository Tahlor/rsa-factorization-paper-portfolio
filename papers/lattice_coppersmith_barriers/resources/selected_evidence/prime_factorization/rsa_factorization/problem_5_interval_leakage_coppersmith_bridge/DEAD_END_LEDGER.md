# Dead-End Ledger

Record failed pivots, negative results, blockers, and whether each item is a
useful paper result or only an execution obstacle.

## 2026-05-21T17:42:03Z - Initial manager review

No route is closed yet. The first worker order must compare interval-leakage
systems against direct Fermat enumeration before any Coppersmith follow-up is
opened. If the only recovering intervals are already Fermat-dominated, record
that as a useful bounded barrier rather than creating another lattice task.

## 2026-05-21T17:52:25Z - P005-W01 finite Fermat-dominance barrier

`P005-W01-interval-leakage-catalogue` tested midpoint intervals around
`a=(p+q)/2` and gap intervals around `g=q-p` on 15 deterministic balanced
semiprime samples. Direct interval enumeration recovered all 90 rows. No named
Coppersmith-style proxy row met the required feasible-plus-10x-better comparison
against Fermat. This is useful negative evidence for these tested interval
models, not an execution blocker and not a proof against other leakage models.

## 2026-05-21T18:02:04Z - Route closed after stop condition

Manager review closed P005 rather than creating P005-W02. The decision basis is
the completed P005-W01 catalogue: 90 rows, 90 direct interval recoveries, 8
midpoint rows passing the conservative root-volume feasibility proxy, and 0
rows clearing the required 10x improvement over direct Fermat enumeration. This
triggers the problem stop condition for the named midpoint/gap interval models.
Larger reruns or minor reparameterizations of the same proxy families are
deprecated for this route unless a future candidate supplies a materially
different explicit leakage source with a new falsifiable baseline.
