# Paper Plan

## Target Shape

Section potential: a readable certificate-manifest theorem explaining that retained toy factor evidence is only admitted when a bridge emits P011-compatible fixtures and records zero search or unsupported-claim counters across the main RSA-semiprime mechanism families.

## Core Claim

Supported bounded claim: over exactly the completed local retained bridge reports
P615/P616/P617/P618/P619/P621/P622/P623, every normalized bridge row must expose
retained certificate payload evidence, emit P011-compatible fixture output, and
record zero search, unsupported-factor-claim, invented-counter, and invalid
fixture-output counters. W01 supports this with a checked JSON report, an
eight-row CSV, local P011 validator counts, and a Std-only Lean skeleton. This
is not a claim of a new factoring method.

## Baseline

Baseline is the P011 proof-carrying factor-certificate kernel plus the eight
per-family bridge artifacts. P632 is a related cross-family mutation invariant,
but it does not normalize the retained bridge reports themselves into a
bridge-manifest soundness theorem.

## Figure/Table/Theorem Plan

- Table: one normalized row per bridge family, including problem id, bridge
  report path, fixture JSON path, fixture family/count, retained payload field
  evidence, P011 validator status, forbidden counters, and blocker verdict.
- Theorem skeleton: finite constants from the normalized manifest proving all
  eight bridge rows satisfy the retained-payload, P011-output, and zero-forbidden
  counter predicate. Completed in
  `workstreams/P642-W01-retained-bridge-manifest-soundness-theorem/RetainedBridgeManifestSoundness.lean`.
- Appendix note: explain duplicate boundary against per-family bridge replay and
  P632 mutation-suite invariants.

## Reviewer Risks

- Reports use family-specific field names, so W01 must fail closed on missing
  required counters instead of inventing zeros.
- The contribution is a manifest theorem over local toy reports, not public-N
  factor recovery or a practical RSA break.
- A result that only summarizes P615/P616/P617/P618/P619/P621/P622/P623 prose
  or repeats P632 mutation invariants is duplicate packaging.

## Next Thread To Tug

W01 is complete and the manager closed the solver route as goal achieved. If
used, this belongs as a compact certificate-contract section in publication
assembly; do not create another P642 worker to replay bridge or mutation rows.
