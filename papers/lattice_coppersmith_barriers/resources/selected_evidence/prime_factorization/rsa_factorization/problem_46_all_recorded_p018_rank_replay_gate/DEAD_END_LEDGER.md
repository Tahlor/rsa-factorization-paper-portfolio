# Dead-End Ledger

Record failed pivots, negative results, blockers, and whether each item is a
useful paper result or only an execution obstacle.

## 2026-05-22T06:53:04Z - Strict Recorded-Row Replay Closed

Decision: closed P046 without creating a worker order.

Basis: the P018-W01 durable result has 24 aggregate rows, but row objects contain
counts and capped certificate summaries rather than full relation streams,
exponent vectors, GF(2) parity vectors, dependency relation indices, or
first-dependency indices. The P018 script can recompute those fields from the
public candidate rules, and P036 used that approach for two named rows, but P046
was selected specifically as a strict replay over recorded rows with available
parity data. Recomputing missing vectors would violate the P046 stop condition.

Paper value: useful source-field boundary. It records that aggregate
relation-yield artifacts are not sufficient evidence for an aggregate
rank-threshold claim unless they retain per-relation parity/exponent data.
