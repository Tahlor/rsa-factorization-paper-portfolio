# Status

Current State: closed by manager review 2026-05-22T06:13:29Z after W01 and W02.
The bounded rank-threshold appendix route is complete and no P036-W03 is open.

Latest Evidence: W01 reconstructs one P014 CFRAC row and two P018
public-candidate rows as GF(2) parity matrices, records first dependency
thresholds where present, and separates threshold crossings from nontrivial gcd
certificates. P014 `32-0` reaches its first dependency at relation index 8 and
yields a checked nontrivial certificate for `2386591561 = 47609 * 50129`. P018
`32:0:uniform_residue_blake2b` reaches a first dependency at relation index 32
but the gcd branches are trivial. P018 `56:0:fermat_midpoint_offsets` scans 11
relations with rank 11 and no dependency threshold.

W02 Packaging: `P036-W02-rank-threshold-appendix-note` converts the W01 report
into `APPENDIX_NOTE.md`, `rank_threshold_appendix_table.csv`, and
`coverage_decision.json`. The coverage decision is
`close_p036_after_w02_packaging`: the bounded appendix is complete, while an
all-recorded-P018 rank replay is only future conditional work for a later
aggregate P018 claim.

Manager Closure: no new solver work order is issued. The remaining possible
all-recorded-P018 replay would be a separate CPU-local work order over already
recorded P018 rows only if a later paper needs aggregate P018 rank-threshold
coverage. Let the scheduler/researcher backlog refill the active slot.

Claim Boundary: no practical RSA break, no new relation generator, no improved
smoothness probability, no GNFS/lattice performance claim, no arbitrary
finite-list theorem, and no P018 aggregate rank-threshold claim. The closed
route is limited to finite relation-matrix rank thresholds for supplied or
deterministically replayed toy relation rows.
