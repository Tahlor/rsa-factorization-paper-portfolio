# Working Paper

This draft remains claim-light after P085-W01: the supported contribution is a
finite joined readiness table, not a lattice or factoring result.

## Planned Section: Readiness Gate

The contribution is a finite intake gate for RSA Coppersmith-style templates.
A row is not lattice-ready merely because it has compact monomial support. It
must pass source independence, support/readiness accounting, and a same-source
direct-baseline comparison. P085-W01 makes the combined P024/P057/P079 verdict
machine-checkable for 12 named P057 rows.

P085-W01 verifies zero required inherited mismatch counters, joins all 9 P024
rows into P057, joins all 7 P079 rows into P057, and leaves 5 P057 rows
explicitly not P079-covered. The finite verdict table contains 5
`reject_public_rewrite`, 2 `reject_redundant_source`, 2
`reject_direct_baseline_dominated`, and 3 `control_declared_source_only` rows.
It contains no `ready_for_narrow_followup` row.

No RSA-break, ordinary-leakage, Coppersmith-recovery, LLL/BKZ, or root-recovery
claim is present in this draft.

## Closure Note

Manager closure on 2026-05-22T13:02:17Z treats P085-W01 as the complete
artifact for this problem. The table is useful as intake evidence for future
Coppersmith-template proposals, but the current finite row set contains no row
that supports a narrow lattice or root-recovery follow-up.
