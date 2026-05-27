# Status

Current State: closed by manager review 2026-05-22T07:32:04Z as a finite
supplied approximate-`phi(N)` direct-baseline table.

Latest Evidence: W01 created
`workstreams/P048-W01-approx-phi-interval-catalogue/approx_phi_interval_catalogue.py`,
`approx_phi_interval_catalogue.json`, and `RESULT.md`. The self-test passed,
the JSON parses, and the catalogue reports 122 rows: 120 generated
approximate-phi rows plus 2 valid P030 exact seed rows. It reports zero
generated interval-arithmetic mismatches, zero exact-row recovery failures, no
missing direct baselines, one direct-cap row, and 25 finite generated rows that
clear the predeclared 10x direct-baseline accounting metric.

W02 Evidence: W02 created
`workstreams/P048-W02-direct-baseline-derivation-table/replay_direct_baseline_table.py`,
`direct_baseline_10x_table.json`, `DIRECT_BASELINE_NOTE.md`, and `RESULT.md`.
The replay recomputes the direct factor interval, direct candidate-space size,
and `beats_direct_10x` verdict from W01 row fields for all 122 W01 rows and
reports zero mismatches. The compact table contains exactly 25 rows, all in
`generated_b32_s1`, `generated_b32_s2`, `generated_b64_s1`, and
`generated_b64_s2`.

Manager Closure 2026-05-22T07:32:04Z: W01 meets the declared success metric by
covering at least 120 approximate-phi rows, recording zero interval-arithmetic
mismatches, and naming whether rows beat direct factor-interval enumeration by
the predeclared 10x metric. W02 completes the planned reviewer-facing direct
baseline derivation and table replay with zero mismatches. No new solver work
order is open. Further work inside Problem 48 would be paper polish or
unsupported broadening, so the route is closed and the scheduler/researcher
backlog can refill the active slot.

Claim Boundary: supported claims are limited to explicit W01 supplied
approximate `phi(N)` interval records and their exact direct factor-interval
baseline. This is not ordinary public-N leakage, side-channel acquisition,
Coppersmith/lattice speed-up, GNFS tuning, or practical RSA-break evidence.

Stop Condition: met after W02. The route now has the finite direct-baseline
table promised by W01 follow-up, W02 found no mismatch, and further progress
would require either paper assembly outside this active problem or unsupported
new leakage/attack assumptions.

Next Action: none inside problem_48.

Blocker: none recorded. No Lean, lattice, Coppersmith, side-channel, GNFS, GPU,
remote, private-credential, or practical-break follow-up is authorized by W02.
