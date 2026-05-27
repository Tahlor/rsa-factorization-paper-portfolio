# Dead-End Ledger

Record failed pivots, negative results, blockers, and whether each item is a
useful paper result or only an execution obstacle.

## 2026-05-24 Manager Review

No dead end yet. The first route is viable only as a CPU-local finite replay.
Close or deprecate if W01 cannot reconstruct P243/P257/P266/P298/P308 counts
without using P349 as a row-level input, if any readiness or unsupported-promotion
counter becomes nonzero, or if progress requires running Coppersmith, lattice,
root-search, factor-recovery, GNFS, GPU, remote, paid, or private workflows.

## 2026-05-24T02:40:40Z: Finite Replay Complete

- Route: P368 deletion-control replay over the named P243/P257/P266/P298/P308
  Coppersmith witness-payload chain, with P349 held out for aggregate
  comparison.
- Evidence: `workstreams/P368-W01-deletion-control-replay/p368_deletion_control_replay_report.json`.
- Result: W01 passed with 4,098 common mutation rows, 14 P298/P308 family rows,
  zero endpoint-ready rows, zero root-recovery-ready rows, zero retained
  witness-payload-positive unsupported rows, zero Coppersmith executions, zero
  unsupported P368 promotions, and P349 aggregate agreement.
- Decision: close as a useful bounded barrier result, not an execution blocker.
  No second P368 work order is opened because the current route's success metric
  is met and a follow-up would need a new concrete witness-payload source or
  out-of-scope Coppersmith/lattice/root-search/factor-recovery work.
- Claim boundary: no Coppersmith recovery theorem, lattice-performance result,
  factor recovery, asymptotic speedup, GNFS progress, or practical RSA break is
  supported.
