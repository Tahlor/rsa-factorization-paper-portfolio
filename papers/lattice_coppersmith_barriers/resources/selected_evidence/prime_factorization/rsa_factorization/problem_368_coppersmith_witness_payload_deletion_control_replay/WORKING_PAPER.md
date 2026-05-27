# Working Paper

This draft is intentionally sparse until `CLAIMS.yaml` contains checked
evidence. Do not promote claims here unless they are tied to evidence or marked
as conjectural/work-in-progress.

## P368 W01 Replay Evidence

The W01 replay artifact supports a finite negative Coppersmith witness-payload
deletion-control statement over named predecessor artifacts only. The checker
reconciles 4,098 P243/P257/P266 mutation rows and 14 P298/P308 family rows
representing 4,098 joined rows. The emitted P368 buckets are 1,531
endpoint-payload-deleted denied rows, 1,531 explicit-witness-deleted denied
rows, 177 no-leak-rewrite denied rows, 610 unsupported-public-claim denied rows,
249 source-only denied rows, zero retained witness-payload-positive rows, 14
aggregate no-root-recovery family rows, zero malformed/drifted rows, and zero
unsupported P368 promotions.

The replay preserves zero endpoint-ready rows, zero root-recovery-ready rows,
zero retained witness-payload-positive unsupported rows, and zero Coppersmith
executions. P349 is used only after reconstruction as a held-out aggregate
comparison, where the aggregate counters agree. This evidence is appendix-grade;
it does not claim root recovery, factor recovery, Coppersmith/lattice execution
success, asymptotic speedup, GNFS progress, or practical RSA breakage.

Manager closure on 2026-05-24T02:40:40Z records this as a completed bounded
barrier replay. The publication use is appendix or footnote material unless a
separate future problem introduces a concrete new witness-payload source.
