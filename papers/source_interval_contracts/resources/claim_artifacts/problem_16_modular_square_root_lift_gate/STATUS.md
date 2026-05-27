# Status

Current State: closed by manager review 2026-05-21T22:51:25Z after bounded
lift-tree density enumeration and final-row ambiguity certification. The
positive branch-collapse route is closed for the completed W01 grid, and
`P016-W02-final-row-ambiguity-certificate` independently verified the 30
final-level ambiguity witnesses and produced a Lean-ready finite theorem
target.

`P016-W01-lift-tree-density-enumerator` completed as of 2026-05-21T22:41:48Z.
It produced a deterministic CPU-local script, compact JSON result, and
`RESULT.md`; the artifact manifest records SHA256 digests. The problem is
scoped to a bounded RSA/Fermat barrier question:

```text
a^2 = N + g^2,  where a = (p + q) / 2 and g = |p - q| / 2 for odd semiprimes.
```

Reviewed Scope:

- P002 already proves that fixed predicates on `a mod M` have only
  period-density pruning over complete periods, with bounded endpoint effects.
  P016 must therefore measure whether the square-root lift tree supplies
  information beyond that fixed-predicate baseline.
- P007 already shows public low-bit rewrites alone do not create an independent
  odd-modulus gap source. P016 must not treat public compatibility of
  `a^2 - N` with a square residue as an independent leakage channel unless the
  lift tree records a reproducible branch-collapse rule.
- Any positive claim requires exact branch-retention evidence for generated
  semiprimes and named moduli. Without that, the defensible output is a
  finite ambiguity/density barrier, not a factoring shortcut.

P016-W01 Result:

- Generated two balanced odd semiprime samples at each of 32, 48, and 64 bits
  with fixed seed `1601`.
- Enumerated five named nested modulus families ending at `2^8`, `2^10`,
  `3^5`, `5^4`, and `3^3 * 5^2`.
- Recorded 192 rows. The true midpoint residue was retained in every row.
- All 30 final-level rows had an ambiguity witness distinct from the true
  midpoint residue.
- No row satisfied the positive branch-collapse gate of zero false negatives
  and at least `10x` pruning beyond fixed predicate density.

Manager Decision 2026-05-21T22:44:03Z:

- Close the positive branch-collapse route for the W01 generated grid: no row
  met the zero-false-negative plus 10x-beyond-density gate.
- Keep the problem active only long enough to certify the final-level ambiguity
  witnesses as a finite theorem target. W02 must not widen into new modulus
  searches, interval leakage, Coppersmith, ordinary square-gap filters, or RSA
  break claims.

P016-W02 Result:

- `P016-W02-final-row-ambiguity-certificate` completed as of
  2026-05-21T22:48:38Z.
- The verifier selected exactly the 30 W01 rows where `final_level` is true,
  recomputed square residues modulo each final `M`, verified `a*a == N + g*g`,
  and confirmed that the true midpoint residue and a distinct witness residue
  are both allowed in every row.
- The resulting certificate supports only finite non-uniqueness of the public
  predicate on the recorded generated grid.

Manager Closure 2026-05-21T22:51:25Z:

- Close P016 as a bounded fixed-density ambiguity barrier. W01 satisfied the
  problem success metric on the ambiguity side: at least five named moduli,
  three bit sizes, explicit ambiguity/lift counts, and no branch-collapse row
  beyond the fixed-predicate density baseline.
- Do not open a `P016-W03` order. A Lean encoding of the W02 finite target
  would be optional formalization polish rather than a needed solver step, and
  new modulus search would widen beyond the exhausted W01/W02 route.
- Let the scheduler/researcher backlog refill the active slot. Reopen only if
  a future artifact supplies a distinct RSA-specific square-root lift mechanism
  with CPU-local or explicitly Lean-checkable success criteria.

Next Action: none inside problem_16.

Blocker: none recorded. The route is closed, not blocked.
