# Handoff

Problem status: closed by manager review 2026-05-21T23:24:59Z. Read
`PROBLEM.yaml` first. The initial first artifact was:

Implement a reproducible continued-fraction relation benchmark and compare relation yield per candidate and per second against P003-W02 and P004-W01 on matched 32-56 bit samples.

The completed work orders are W01 through W05. W01 timed out in the default
benchmark after passing self-test; W02 resolved that execution obstacle with
incremental dependency accumulators and produced a durable JSON benchmark
result plus `RESULT.md`; W03 independently replayed the W02 rows; W04 repaired
the certificate construction; W05 extracted the paper appendix and validated
the corrected W04 certificate set.

Keep the benchmark public-N-only after sample generation: private `p,q` may be
used to construct deterministic semiprimes and to verify recovered factors, but
not to select convergents, factor bases, parameters, or dependencies.

Also read `PAPER_PLAN.md`, `WORKING_PAPER.md`, and `DEAD_END_LEDGER.md`.
Keep this file short. Put run logs in `.agent_runs/`, not here.

W03 confirms W02 clears the predeclared adjacent-bit 3x relation-yield
continuation gate against P003-W02/P004-W01 on the local 32-56 bit grid, and
it reproduces the recorded relation and dependency counts. W03 also found that
all four compact W02 recovery samples fail `x^2 == y^2 (mod N)`, so they are
not certified square-congruence factor recoveries.

W04 tested the narrow formula correction that for
`p_k^2 - N q_k^2 = r_k`, dependency certificates use
`x = prod(p_k) mod N` and `y = sqrt(prod(r_k)) mod N`; the denominator-product
factor in `y` is excluded. It preserved the W02/W03 relation-yield rows with
zero drift and emitted 19772 corrected square-congruence-valid nontrivial-gcd
certificates. Two W02 compact records are repairable by replacing `y`; two
remain excluded because the corrected congruence yields only trivial gcds.

W05 result:

- `workstreams/P014-W05-certificate-appendix-table/extract_certificate_appendix.py`
- `workstreams/P014-W05-certificate-appendix-table/cfrac_certificate_appendix_summary.json`
- `workstreams/P014-W05-certificate-appendix-table/cfrac_certificate_appendix.md`
- `workstreams/P014-W05-certificate-appendix-table/RESULT.md`

The W05 summary reports `status=passed`, `mismatch_count=0`, and validates all
`19772` W04 corrected certificates. It also records the paper appendix table,
one deterministic certificate sample per bit size, and the four W02 compact
recovery dispositions.

Manager closure at 2026-05-21T23:24:59Z:

- Closed Problem 14 as a bounded continued-fraction relation-yield and
  corrected certificate appendix route.
- The supported paper line is W03-certified relation yields plus W04-corrected
  toy-grid square-congruence certificates, packaged by W05.
- No new solver work order is open. Reopen only for a future distinct
  RSA-specific candidate with a new mechanism and falsifiable CPU-local metric;
  do not widen this closed route into larger sweeps, GNFS, lattice/Coppersmith
  pivots, hidden-factor parameter selection, Lean work, asymptotic claims, or
  practical RSA-breaking claims.
