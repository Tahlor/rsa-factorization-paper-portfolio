# Working Paper

This draft is intentionally sparse until `CLAIMS.yaml` contains checked
evidence. Do not promote claims here unless they are tied to evidence or marked
as conjectural/work-in-progress.

## Current Scope

The active question is a finite bridge test, not a factoring method: can the
P008 local carry-window ambiguity witness be embedded into P021-style public
carry-prefix states for generated bounded RSA-style semiprime rows without
factor-derived pruning? The first artifact must record both survival and
non-survival with exact arithmetic checks and compact reproducible evidence.

## W01 Evidence Snapshot

`P065-W01-carry-window-global-embedding-benchmark` is the first checked bridge
artifact. It covers 252 P008-completion variant rows over generated 24/32/40-bit
semiprime samples. The report has zero arithmetic consistency mismatches and
zero generated true-factor containment losses. It records four survivor rows,
all at window start 0 and therefore duplicate lower-bit P008 witnesses rather
than adjacent public-prefix embeddings. No nonduplicate adjacent public-prefix
survivor is supported by this artifact.

## Manager Closure Snapshot

The route is closed as of 2026-05-22T08:57:22Z. The supported contribution is a
bounded negative bridge table: in the named W01 fixtures, the local P008
completion rows do not produce a nonduplicate adjacent P021-style public-prefix
survivor. This is not a global factor-recovery theorem, practical RSA break,
Coppersmith handoff, SAT/SMT result, lattice result, or GNFS result.
