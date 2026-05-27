# Paper Plan

## Target Shape

Section potential: a supplied-bit and mixed-radix permission compaction. A non-specialist abstract can say partial prime-bit or mixed-radix information is meaningful only when its source and endpoint semantics are explicit; public-source-only rows and independent thresholds do not by themselves factor an RSA semiprime.

## Core Claim

Over the retained local P012/P146/P172/P190 rows, supplied prime-bit and
mixed-radix source facts do not become endpoint permission unless singleton
direct-divisibility evidence and endpoint payload or predecessor endpoint-witness
evidence are retained. This is a finite permission/semantics barrier, not a
factoring claim.

## Baseline

Baseline artifacts:

- P012 mixed-radix threshold catalogue and residue semantics check.
- P146 mixed-radix public-source formal permission gate.
- P172 supplied-source permission matrix and reviewer appendix table.
- P190 supplied-source endpoint permission compaction.

## Figure/Table/Theorem Plan

- Table: P012/P146/P172/P190 constructor vocabulary mapped into P222 bridge
  constructors, with row counts and evidence paths.
- Theorem: a Std-only Lean fail-closed endpoint-permission predicate that denies
  `public_source_only` and `independent_source_denied` unless the retained row
  also carries `singleton_direct_divisibility` and `endpoint_payload_present`.
- Result note: state exact predecessor coverage, drift checks, Lean theorem
  names, and any duplicate/supersession risk from P190.

## Reviewer Risks

- P190 already covers much of the endpoint-table result. W01 must therefore
  add a Lean bridge across P012/P146/P172/P190 rather than restating P190.
- The result is finite and local to retained predecessor rows; it must not be
  phrased as a public leakage theorem or practical RSA break.
- If row labels from P012 cannot be mapped exactly into P146/P172/P190
  vocabulary, W01 should fail closed with an explicit blocker instead of
  inventing a join.

## Disposition

P222-W01 completed the finite route. The material should be used as a section or
appendix bridge that cites the W01 JSON report, CSV constructor table, Lean
theorem names, manifest, and predecessor artifacts. No follow-on solver order is
open.
