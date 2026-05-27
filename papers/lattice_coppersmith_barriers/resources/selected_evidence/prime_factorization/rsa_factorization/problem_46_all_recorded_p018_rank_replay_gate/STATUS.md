# Status

Current State: closed by manager review 2026-05-22T06:53:04Z before opening a
worker order. The strict all-recorded P018 rank replay route is exhausted at
the source-field gate.

Latest Assessment: P018-W01's durable JSON artifact contains 24 public
candidate rows over bit sizes 32, 40, 48, and 56. Each row records aggregate
counts (`relation_count`, `dependency_count`, `nontrivial_gcd_count`) plus at
most five certificate summaries. It does not record the relation stream,
exponent vectors, GF(2) parity vectors, dependency relation indices, or
first-dependency index required to replay every recorded row under P046's strict
claim boundary.

Decision: do not create a P046 worker order. A worker could recompute the
missing parity rows from the deterministic P018 script, as P036 did for two
named rows, but that would rerun the public candidate scan rather than replay
recorded parity data. P046's stop condition explicitly closes the route if
strict replay would require rerunning relation generation or inventing missing
P018 source fields.

Prior Boundary: P036-W01/P036-W02 remain the valid finite rank-threshold
appendix evidence for two named P018 rows. They explicitly do not support an
aggregate P018 rank-threshold claim.

Next Action: none for P046. Let the scheduler/researcher backlog refill the
active slot. Reopen only if a future artifact records full P018 relation rows
with parity/exponent data or a new problem deliberately scopes deterministic
reconstruction as a new CPU replay rather than strict recorded-row replay.

Blocker: missing recorded P018 per-relation parity/exponent data.

Claim Boundary: no new RSA factorization, public relation-yield, smoothness,
rank-threshold, gcd-certificate, or practical RSA-break claim is promoted by
P046. Closure is a source-field boundary result.
