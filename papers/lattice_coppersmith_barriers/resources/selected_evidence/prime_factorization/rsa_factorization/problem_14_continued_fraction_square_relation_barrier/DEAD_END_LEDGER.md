# Dead-End Ledger

Record failed pivots, negative results, blockers, and whether each item is a
useful paper result or only an execution obstacle.

## 2026-05-21T22:37:24Z - W01 Default Run Timeout

- Item: `P014-W01-continued-fraction-relation-benchmark`.
- Evidence: worker turn `20260521T193209Z_problem_14_worker_1` timed out after
  starting the default 2-sample-per-size, 100k-convergent run. Manager reran
  the script self-test successfully and observed the default command still did
  not complete promptly; it was terminated by the manager. A 1k-convergent
  probe completed and wrote only run-local evidence under `.agent_runs/`.
- Decision basis: this is an execution obstacle in the dependency verification
  path, likely from replaying prior relation combinations repeatedly. It is not
  a negative result for the continued-fraction relation source.
- Disposition: leave W01 failed and queue W02 with an optimized exact
  dependency accumulator. No claim is promoted from the probe.

## 2026-05-21T22:54:21Z - W03 Compact Recovery Certificate Mismatch

- Item: `P014-W03-cfrac-certificate-check`.
- Evidence:
  `workstreams/P014-W03-cfrac-certificate-check/cfrac_certificate_result.json`
  and `RESULT.md`.
- Verified: W03 reproduces the W02 declared parameters, regenerated public
  moduli, continued-fraction recurrence, smooth signed residual relation
  counts, dependency counts, aggregate relation yields, and adjacent-bit 3x
  gate.
- Mismatch: all four compact W02 `factor_recovery_sample` entries fail
  `x^2 == y^2 (mod N)`. The mismatch rows are
  `32-0:factor_recovery_sample[0]`,
  `32-0:factor_recovery_sample[1]`,
  `32-0:factor_recovery_sample[2]`, and
  `32-1:factor_recovery_sample[0]`.
- Claim impact: keep the relation-yield/gate claim, but downgrade the compact
  factor-recovery claim. These records are not valid square-congruence
  factor-recovery certificates.
- Disposition: useful negative evidence for the certificate path. A future
  order, if any, should narrowly correct or exclude the dependency-to-`y`
  construction rather than widen the benchmark.

## 2026-05-21T23:02:00Z - W04 Corrected y Construction

- Item: `P014-W04-cfrac-y-construction-correction`.
- Evidence:
  `workstreams/P014-W04-cfrac-y-construction-correction/cfrac_y_correction_result.json`
  and `RESULT.md`.
- Verified: the corrected no-denominator formula
  `x = prod(p_k) mod N`, `y = sqrt(prod(r_k)) mod N` preserves the W02/W03
  relation-yield rows with zero drift and emits square-congruence-valid
  nontrivial-gcd certificates on the deterministic toy grid.
- Compact-record disposition: two of the four W02 compact recovery samples are
  repairable by replacing `y`; two yield only trivial gcds under the corrected
  formula and remain excluded.
- Claim impact: the W03 mismatch was a real defect in the original compact
  certificate construction, but it was not a blocker for corrected toy-grid
  certificates. The corrected claim remains bounded to the W02 deterministic
  32-56 bit grid.

## 2026-05-21T23:24:59Z - Route Closed After W05 Appendix Extraction

- Item: `P014-W05-certificate-appendix-table` and manager closure.
- Evidence:
  `workstreams/P014-W05-certificate-appendix-table/cfrac_certificate_appendix_summary.json`,
  `cfrac_certificate_appendix.md`, `RESULT.md`, and manager review
  `manager_reviews/20260521T232459Z_manager_closure.md`.
- Verified: W05 reports `status=passed`, zero mismatch records, and validation
  of all 19772 W04 corrected nontrivial-gcd certificates. It preserves the
  W03/W04 relation-yield table and separates relation-yield evidence from
  corrected factor-recovery evidence.
- Decision basis: the bounded toy-grid success metric is met and paper-ready
  appendix extraction is complete. Additional work inside this route would
  require widening into larger sweeps, GNFS, lattice/Coppersmith pivots,
  hidden-factor parameter selection, Lean work, asymptotic claims, or practical
  RSA-breaking claims.
- Disposition: close Problem 14. Let the scheduler/researcher backlog refill
  the active slot.
