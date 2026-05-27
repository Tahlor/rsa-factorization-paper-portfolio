# Handoff

Read `PROBLEM.yaml` first. Problem 48 is closed by manager review
2026-05-22T07:32:04Z as a finite supplied approximate-`phi(N)`
direct-baseline table. No new worker order should be opened in this problem.

Manager review on 2026-05-22 kept the problem open and created the first
worker order:

- `work_orders/P048-W01-approx-phi-interval-catalogue.yaml`

W01 is complete. It created a deterministic JSON catalogue for supplied
intervals `phi_hat +/- E`, recording induced `s=p+q` intervals,
discriminant-square candidates, direct `p`-enumeration counts, and exact-phi
acceptance rows.

Key W01 evidence:

- `workstreams/P048-W01-approx-phi-interval-catalogue/approx_phi_interval_catalogue.py`
- `workstreams/P048-W01-approx-phi-interval-catalogue/approx_phi_interval_catalogue.json`
- `workstreams/P048-W01-approx-phi-interval-catalogue/RESULT.md`

The catalogue has 122 rows, zero generated interval mismatches, zero exact-row
recovery failures, no missing direct baselines, and 25 finite generated rows
clearing the declared 10x direct-baseline accounting metric. Keep follow-up
claims limited to explicitly supplied approximate `phi(N)` intervals and the
direct factor-interval baseline.

The 2026-05-22 follow-up manager review created one W02 work order:

- `work_orders/P048-W02-direct-baseline-derivation-table.yaml`

W02 is complete. It created:

- `workstreams/P048-W02-direct-baseline-derivation-table/replay_direct_baseline_table.py`
- `workstreams/P048-W02-direct-baseline-derivation-table/direct_baseline_10x_table.json`
- `workstreams/P048-W02-direct-baseline-derivation-table/DIRECT_BASELINE_NOTE.md`
- `workstreams/P048-W02-direct-baseline-derivation-table/RESULT.md`

The W02 replay covers all 122 W01 rows and reports zero mismatches for direct
interval, direct candidate-space size, and 10x verdict. Its compact table has
exactly 25 rows in `generated_b32_s1`, `generated_b32_s2`,
`generated_b64_s1`, and `generated_b64_s2`.

Closure basis: W01 and W02 satisfy the declared success metric and produce the
planned finite supplied-side-information table. W02 found no concrete mismatch
or ambiguity, so the 2026-05-22 follow-up review's closure condition is met.
Do not broaden into leakage acquisition, Coppersmith/lattice work, GNFS, Lean,
GPU/remote work, private credentials, or practical RSA-break claims.

Also read `PAPER_PLAN.md`, `WORKING_PAPER.md`, `DEAD_END_LEDGER.md`, and the
latest manager review. Keep this file short. Put run logs in `.agent_runs/`, not
here.
