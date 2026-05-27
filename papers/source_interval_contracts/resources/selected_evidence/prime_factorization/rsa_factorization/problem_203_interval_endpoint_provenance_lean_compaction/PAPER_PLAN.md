# Paper Plan

## Target Shape

Section potential: an interval endpoint provenance theorem. A non-specialist abstract can say externally supplied intervals or bit constraints narrow where RSA factors could be, but a factor claim starts only when the retained evidence collapses to a singleton or direct-divisibility endpoint with clear provenance.

## Core Claim

Supported section claim: positive-width interval/source-only provenance rows do
not justify endpoint permission for RSA factor claims unless the retained
evidence includes singleton direct-divisibility evidence or an equivalent
endpoint payload/provenance witness.

## Baseline

P112 interval/source-family normal form, P134 singleton endpoint bridge, P163
endpoint normal-form Lean kernel, P169 row-level interval endpoint provenance
regression, and P190 supplied-source endpoint compaction.

## Figure/Table/Theorem Plan

- Compact constructor table joining P163/P169/P190 labels to the P203 Lean
  constructors.
- Std-only Lean theorem family denying positive-width, source-only,
  unsupported, missing-payload, and unjoined constructors.
- Acceptance theorem for singleton direct-divisibility or retained endpoint
  payload/provenance constructors only.

## Reviewer Risks

- Duplicating P190: mitigated because P190 is empirical supplied-source
  compaction and lacks the combined Lean theorem target.
- Invented joins: W01 must fail closed on missing stable provenance rather than
  synthesizing row identities.
- Overclaiming: no hidden leakage, interval search, prime enumeration,
  Coppersmith/lattice/GNFS handoff, or practical RSA break is in scope.

## Disposition

Closed as section material after W01. The remaining work, if any, is
prose/table packaging for a paper draft, not solver work. Do not open a new
solver order unless it names a new finite retained-evidence proof obligation.
