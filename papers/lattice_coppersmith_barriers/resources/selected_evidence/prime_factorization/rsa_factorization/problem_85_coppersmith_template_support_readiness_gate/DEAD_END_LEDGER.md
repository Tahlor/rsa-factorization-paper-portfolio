# Dead-End Ledger

Record failed pivots, negative results, blockers, and whether each item is a
useful paper result or only an execution obstacle.

## 2026-05-22T12:43:45Z Manager Scope Guard

- Do not open lattice-reduction, BKZ/LLL tuning, root-recovery, or practical
  RSA-break work from this problem's current evidence.
- Basis: P057-W01 reports no lattice follow-up recommendation across its
  selected rows, and P079-W01 is a finite support/sumset lower-bound gate rather
  than a Coppersmith recovery theorem.
- Paper value: useful as a scope guard if P085-W01 emits row-level readiness
  reasons showing why template candidates are rejected before lattice work.

## 2026-05-22T12:46:26Z P085-W01 Zero Ready Rows

- P085-W01 emitted no `ready_for_narrow_followup` rows across the 12 named P057
  rows.
- Basis: `workstreams/P085-W01-coppersmith-template-readiness-linter/coppersmith_template_readiness_verdicts.json`
  reports 5 `reject_public_rewrite`, 2 `reject_redundant_source`, 2
  `reject_direct_baseline_dominated`, and 3 `control_declared_source_only`
  rows, with zero P024/P079 join failures and zero inherited mismatch counters.
- Paper value: useful negative readiness evidence for the finite named row set;
  not evidence about all possible Coppersmith templates.

## 2026-05-22T13:02:17Z Manager Closure Boundary

- P085 is closed rather than extended with another solver work order.
- Basis: manager verification re-ran the W01 self-test, validated the verdict
  and manifest JSON files, checked all manifest SHA256 digests, and confirmed
  zero `ready_for_narrow_followup` rows. Any immediate follow-up would either
  restate the same finite intake gate or widen into unsupported lattice
  reduction, root recovery, hidden leakage, ordinary-RSA leakage, or practical
  RSA-break scope.
- Paper value: useful as a clean terminal boundary for the reusable
  Coppersmith-template intake gate.
