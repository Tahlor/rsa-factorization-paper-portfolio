# Paper Plan

## Target Shape

Section potential: Coppersmith witness minimality guard. A non-specialist abstract can say a Coppersmith-style public rewrite or template source is not a factorization result; the route needs an explicit retained root witness or endpoint payload, and deleting that evidence makes every tested row fail closed.

## Core Claim

Checked W01 claim: a finite Lean guard over the named local Coppersmith
evidence denies no-leak rewrites, template/source declarations,
monomial-budget-only rows, witness-source declarations, explicit witness
deletions, endpoint-payload deletions, and unsupported public Coppersmith claims
as endpoint/root-recovery evidence unless explicit endpoint-certificate and
root-recovery-ready witness evidence remains.

## Baseline

P168 no-leak normal form, P176 witness-support minimality matrix, P192 Lean
denial ladder, and P243 witness/payload deletion controls. W01 must check exact
predecessor counters before any claim is promoted.

## Figure/Table/Theorem Plan

- Table: predecessor coverage and zero-drift checks for P168/P176/P192/P243.
- Table: mapped label counts for denial labels and positive-control labels.
- Theorem: denied minimality labels are not endpoint/root-recovery evidence.
- Theorem: allowed evidence requires explicit endpoint certificate and
  root-recovery readiness, or an equivalent retained explicit witness payload.

## Reviewer Risks

- The result is a finite guard, not a new Coppersmith attack.
- The Lean file must not overstate empirical row coverage; row coverage belongs
  in the replay report and manifest.
- If P243 labels cannot map without changing P192 meanings, the correct outcome
  is a precise fail-closed blocker rather than a widened vocabulary.

## Next Thread To Tug

No P257 solver thread remains. Package W01 as section material, or open a new
cross-family endpoint-schema integration problem if that broader paper route is
selected.
