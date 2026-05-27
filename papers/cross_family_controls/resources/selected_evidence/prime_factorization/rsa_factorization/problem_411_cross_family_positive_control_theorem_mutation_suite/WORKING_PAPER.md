# Working Paper

This draft is intentionally sparse until `CLAIMS.yaml` contains checked
evidence. Do not promote claims here unless they are tied to evidence or marked
as conjectural/work-in-progress.

## P411-W01 Mutation Evidence

The checked W01 artifact validates the fixed P403 theorem/citation bridge before
claiming anything: P403 status passed, row_count=101, rows with direct/source
labels=76, rows missing explicit labels=25, finite positive-control
endpoint/factor counts=14, unsupported endpoint/factor promotions=0, inferred
cross-family identities=0, row drops=[], silent row additions=[], and the
original family totals P319 25/381, P330 0/0, P360 3/39, P364 45/875, P371
90/4929, and P372 7/149.

Over those rows, W01 emits four deterministic mutation families: theorem-label
deletion, source-problem swap, duplicate citation-key injection, and
attachment-status flip. The mutation matrix has 404 cases, all fail closed, with
zero unsupported endpoint/factor promotion, zero inferred cross-family identity,
zero row drop, and zero silent addition.

This is appendix-level empirical replay evidence about bookkeeping robustness
over named local artifacts. It is not endpoint discovery, factor recovery,
hidden leakage, relation generation, public-N factoring, asymptotic speed-up, or
Coppersmith/lattice/GNFS progress.
