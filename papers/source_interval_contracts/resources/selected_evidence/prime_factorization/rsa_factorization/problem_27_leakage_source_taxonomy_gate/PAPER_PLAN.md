# Paper Plan

## Target Shape

A methods appendix for RSA factorization research triage: every proposed source model is mapped to a baseline and a conservative claim boundary.

## Core Claim

Supported by W01 evidence: a deterministic taxonomy can map common
RSA leakage-source proposals from P001, P010, P012, P019, and P020 to
conservative baselines and stop rules without claiming a new factorization
method.

## Baseline

Use the existing closed-track baselines: P001/P020 public-product rewrite and
source-independence gates; P010 exact symmetric-leak semantics for `p+q`,
`phi(N)`, `|p-q|`, and discriminant-style exact certificates; P012 finite CRT
candidate classes for mixed-radix independent leakage; and P019 direct interval
enumeration for reciprocal and quotient leaks.

## Figure/Table/Theorem Plan

- Taxonomy table: source model, class, required external symbols, recommended
  baseline, stop rule, and evidence path.
- Mismatch summary: expected class versus observed class for at least 30
  templates.
- Appendix note: decision procedure for rejecting public rewrites, redundant
  overlaps, exact certificates, and direct-enumeration equivalents.

## Reviewer Risks

- Risk: the taxonomy becomes generic source collection. Mitigation: require
  every row to cite an existing RSA-factorization artifact or an explicitly
  labeled control template.
- Risk: classification overclaims beyond prior artifacts. Mitigation: keep all
  W01 claims bounded to taxonomy and baseline recommendation.
- Risk: manual judgment. Mitigation: require a deterministic checker and zero
  mismatches against documented boundaries.

## Closure Decision

The W01 JSON table is integrated into `WORKING_PAPER.md` at methods-appendix
level and the supported claim is recorded in `CLAIMS.yaml` as `P027-C01`.
Manager review 2026-05-22T04:07:03Z closes P027 as a reusable taxonomy gate.
No further solver order is warranted inside this claim boundary; a successor
would need a new explicit RSA source model or a distinct verifier target rather
than paper packaging or generic source collection.
