# Handoff

Problem status: closed by manager review 2026-05-22T10:02:47Z. Read
`PROBLEM.yaml`, `manager_reviews/20260522T100247Z_manager_review.md`, and the
W01/W02 results first.

Read `PROBLEM.yaml`, `STATUS.md`, `CLAIMS.yaml`,
`workstreams/P071-W01-supplied-bit-interval-formal-gate/RESULT.md`, and
`workstreams/P071-W02-row-instantiated-appendix-bridge/RESULT.md` first.

The first artifact
`work_orders/P071-W01-supplied-bit-interval-formal-gate.yaml` is complete.
Durable outputs are in
`workstreams/P071-W01-supplied-bit-interval-formal-gate/`.

Manager audit `manager_reviews/20260522T095353Z_manager_review.md` verified
W01 locally and queued
`work_orders/P071-W02-row-instantiated-appendix-bridge.yaml`. W02 is complete
and verified locally.

Keep the route source-boundary focused: supplied high/low/mixed bits of one
prime reduce to direct `p`-interval enumeration baselines. Do not start
lattice, Coppersmith recovery, or public-N-only leakage work.

P071-W01 checked the compact Lean theorem names
`P071.highBits_from_suffix`, `P071.lowBits_from_quotient`, and
`P071.mixedBits_intro`. Its replay has zero mismatches for the selected P038
high-bit row, P043 low-bit row, and P038 same-prime mixed row.

P071-W02 checked row-width Lean theorem names
`P071.W02.P038_supplied_p_high_256_bits_fixture`,
`P071.W02.P043_supplied_low_bits_p_univariate_fixture`,
`P071.W02.P043_supplied_low_bits_p_univariate_direct_count`, and
`P071.W02.P038_supplied_p_high_256_low_256_mixed_bits_fixture`, plus a compact
appendix table at
`workstreams/P071-W02-row-instantiated-appendix-bridge/appendix_bridge_table.md`.
The P038 rows remain symbolic over supplied high/low values; no stronger
recovery or factorization claim is supported.

Manager closure:

- No P071-W03 is open. W01 and W02 satisfy the problem success metric, and no
  additional narrow solver task remains without widening into lattice,
  Coppersmith recovery, public-N-only leakage, root recovery, or practical
  factorization claims.
- Let the scheduler/researcher backlog refill the active slot with a distinct
  RSA-factorization problem.

Put run logs in `.agent_runs/`, not here.
