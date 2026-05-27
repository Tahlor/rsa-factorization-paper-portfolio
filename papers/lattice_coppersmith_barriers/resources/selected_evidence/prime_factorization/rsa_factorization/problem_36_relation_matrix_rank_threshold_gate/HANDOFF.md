# Handoff

Read `PROBLEM.yaml` first. The initial first artifact was:

Build a CPU replay that converts P014/P018 smooth relation rows into exponent-parity matrices, records the first dependency index, and emits the matching certificate row when a dependency exists.

Manager review 2026-05-22T05:54:45Z created
`work_orders/P036-W01-relation-rank-threshold-replay.yaml`. W01 is complete in
`workstreams/P036-W01-relation-rank-threshold-replay/`.

- P014 `32-0`: first dependency at relation index 8, checked nontrivial
  certificate `2386591561 = 47609 * 50129`.
- P018 `32:0:uniform_residue_blake2b`: first dependency at relation index 32,
  square-congruent but gcd-trivial.
- P018 `56:0:fermat_midpoint_offsets`: 11 relations, rank 11, no dependency
  threshold.

Manager review 2026-05-22T06:06:02Z created one narrow packaging step:
`work_orders/P036-W02-rank-threshold-appendix-note.yaml`. W02 is complete in
`workstreams/P036-W02-rank-threshold-appendix-note/`.

Manager review 2026-05-22T06:13:29Z closes P036. W02's coverage decision is
`close_p036_after_w02_packaging`: the bounded appendix contribution is complete,
and an all-recorded-P018 replay is only future conditional work for a later
aggregate P018 rank-threshold claim.

Do not promote any practical RSA-break, new relation-generator, smoothness, or
GNFS/lattice-performance claim.

Keep this file short. Put run logs in `.agent_runs/`, not here. No active P036
solver order remains.
