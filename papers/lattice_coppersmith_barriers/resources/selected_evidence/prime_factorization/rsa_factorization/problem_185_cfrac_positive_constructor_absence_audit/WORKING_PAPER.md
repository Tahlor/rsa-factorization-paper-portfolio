# Working Paper

This draft is intentionally sparse until `CLAIMS.yaml` contains checked
evidence. Do not promote claims here unless they are tied to evidence or marked
as conjectural/work-in-progress.

## Manager Scope Note

As of 2026-05-23T03:25:36Z, the paper-facing route is an absence audit, not a
new CFRAC factorization claim. P155 already permits a synthetic positive
constructor but reports zero retained predecessor rows accepted. P185 asks the
worker to make that absence auditable across P120/P136/P143/P155 retained rows
with explicit guard counters and no invented row joins.

## W01 Absence Audit

W01 supplies the first checked evidence for P185. The replay matrix accounts for
P120/P136/P143/P155 predecessor artifacts with zero silent drops, separates the
one P155 synthetic positive constructor, and reports zero retained rows
satisfying every prerequisite of the P155 positive public endpoint constructor.
Three P143 P108-layer row IDs that do not align to P120/P136 retained IDs are
explicit `unjoined_fail_closed` rows.

This supports only a finite retained-row barrier statement over the named local
artifacts. It does not claim relation generation, dependency discovery, factor
recovery, practical RSA breakage, asymptotic improvement, or GNFS/lattice/
Coppersmith relevance.

## Manager Closeout

As of 2026-05-23T03:35:23Z, P185 is closed as section/appendix barrier
evidence. The retained-row absence route is exhausted in the useful sense: W01
achieved the finite coverage target and there is no retained positive row to
send to a verifier work order.
