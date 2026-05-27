# Handoff

Read `PROBLEM.yaml` first. P042 is closed by manager review
2026-05-22T06:49:42Z. The first worker order,
`work_orders/P042-W01-supplied-prime-bit-boundary-audit.yaml`, is complete and
no P042-W02 is open.

The W01 artifact is
`workstreams/P042-W01-supplied-prime-bit-boundary-audit/supplied_prime_bit_boundary_report.json`.
It contains 14 supplied-bit and public-rewrite control rows with zero
expected-boundary mismatches.

Use P020/P024/P027 as boundary evidence, not as proof of a stronger P042 claim:

- P020-W01 supplies source-independence classes and public-rewrite witnesses.
- P024-W01 supplies the generic audit-table schema and closed no-lattice
  decision.
- P027-W01 supplies leakage taxonomy classes and recommended direct baselines.

Also read `PAPER_PLAN.md`, `WORKING_PAPER.md`, and `DEAD_END_LEDGER.md`.
Keep this file short. Put run logs in `.agent_runs/`, not here.

Recommended action: no solver action inside P042. Reopen only for a distinct
RSA-specific supplied-bit source boundary or proof obligation not already
covered by P042-W01/P020/P024/P027. Do not start lattice work from W01.
