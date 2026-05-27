# Handoff

Read `PROBLEM.yaml` first. W01 is complete:
`work_orders/P067-W01-supplied-balance-ratio-fermat-table.yaml`.

Durable evidence is in
`workstreams/P067-W01-supplied-balance-ratio-fermat-table/` and
`artifacts/manifest.json`. The catalogue has 90 supplied-band rows across
`ratio_band_q_over_p` and `p_interval_band`, zero arithmetic mismatches, exact
first offsets, offset lower-bound accounting, and direct supplied-interval
enumeration comparisons.

Claim boundary for the next manager: this is finite supplied-side-information
accounting only. It does not support public-`N` leakage, ordinary RSA breakage,
Coppersmith/lattice handoff, GNFS tuning, GPU/remote-compute claims, or a
speed-up over direct enumeration of the induced supplied interval.

Manager closure 2026-05-22T09:17:33Z: close as a completed finite barrier
table. The proof-note follow-up is not opened because it would be paper
packaging rather than a distinct solver work order; W01 already met the success
metric and every row is directly recovered by enumerating the induced supplied
interval.

Next action: none inside problem_67. Reopen only if a future manager records a
new claim-bounded supplied-side-information theorem or CPU-local replay gap
that is more than packaging and remains RSA-factorization specific.
