# Paper Plan

## Target Shape

Appendix potential: independent verifier for factor-certificate mutation guards. A non-specialist abstract can say private-seeded controls and deleted endpoint payloads are not public factor evidence, and a second checker confirms that every tested certificate mutation obeys that rule.

## Core Claim

W01 evidence supports a bounded claim: a second, import-independent verifier
confirms that the finite 42-row factor-certificate mutation suite reconciles
exactly across P216, P232, and P246 with zero mismatch rows. It confirms that
schema-invalid, private-seeded-only, endpoint-payload-missing, and
unsupported-public-claim rows are denied in the checked artifacts, while the
three supported public-discovery controls remain the only
`allowed_positive_local_control` rows.

## Baseline

P216 factor-certificate mutation suite, P232 factor-certificate Lean guard, and
P246 source-union audit. W01 must treat those as source artifacts and check their
interfaces without importing predecessor Python logic.

## Figure/Table/Theorem Plan

- Table: 42-row W01 reconciliation CSV joining P216 mutation rows to P232
  verdicts and P246 row labels.
- Summary counters: row coverage, verdict counts, theorem-name surface, source
  label counts, and zero-mismatch guard categories from the W01 JSON report.
- Appendix note: P232 Lean theorem names checked by text/proof-surface scan,
  forbidden-token scan, and local Lean return code 0.

## Reviewer Risks

- This is finite verifier evidence, not a new factoring method or a general
  theorem.
- P246 already reconciles part of the P216/P232 interface; W01 must document
  the extra independent checks it adds, especially theorem-surface and
  P246-label reconciliation.
- Any mismatch should narrow or block the claim rather than be repaired
  silently.

## Next Thread To Tug

Closed after W01. The artifact is sufficient appendix/footnote evidence for
this scoped problem. Any remaining work belongs to manuscript integration, not
a new P262 solver order.
