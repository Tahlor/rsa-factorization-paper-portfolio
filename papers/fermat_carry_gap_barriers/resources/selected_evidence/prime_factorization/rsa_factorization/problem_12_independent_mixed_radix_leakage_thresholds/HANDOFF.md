# Handoff

Read `PROBLEM.yaml` first. The first active order,
`work_orders/P012-W01-independent-mixed-radix-threshold-catalogue.yaml`, is
complete.

The completed first artifact is:

`workstreams/P012-W01-independent-mixed-radix-threshold-catalogue/RESULT.md`,
with compact JSON in `mixed_radix_threshold_results.json`. It benchmarks `k`,
odd modulus `m`, and residue source type, measuring candidate counts, direct
enumeration cost, and accounting-only Coppersmith proxy feasibility against
P001/P007/P010 baselines.

Keep the claim boundary tight: P012 assumes explicit independent leakage such
as `p mod 2^k` plus `q-p mod m` or `p+q mod m`. It must not claim anything about
ordinary RSA without that leakage channel.

Also read `PAPER_PLAN.md`, `WORKING_PAPER.md`, and `DEAD_END_LEDGER.md`.
Keep this file short. Put run logs in `.agent_runs/`, not here.

P012-W01 did not find any row family meeting the predeclared at-least-10x
Coppersmith follow-up gate.

P012-W02 is complete. It produced:

`workstreams/P012-W02-mixed-radix-residue-semantics-barrier/RESULT.md`,
`PROOF_NOTE.md`, and `mixed_radix_semantics_check.json`.

The W02 verifier reproduced all 1,125 W01 rows with zero mismatches by deriving
allowed odd residues from the formulas above and combining them with `p mod 2^k`
by CRT into candidate classes modulo `2^k*m`.

P012 is closed by manager review 2026-05-21T19:34:13Z as a checked
mixed-radix leakage barrier/catalogue. There is no open P012 work order.
Ordinary-RSA leakage claims remain out of scope, and W01/W02 do not justify
speculative Coppersmith or lattice follow-up.
