# Paper Plan

## Target Shape

Appendix potential: factor-certificate minimality publication rollup. A non-specialist abstract can say factor certificates are accepted only when they carry public endpoint evidence, while private/control/source-only certificate metadata is denied by a source-union guard.

## Core Claim

Checked by W01: in the named P285 mutation table, all 42 factor-certificate
mutation rows join exactly once to row-level P272 source-union guard verdicts
and P290 source-union coverage labels, with 39 rows remaining
`not_public_factor_evidence`, 3 positive-control rows remaining
`public_certificate_payload`, and zero unsupported/control promotions to public
factor evidence.

## Baseline

P285 minimality table/report, P262 independent verifier, P272 source-union
guard table/report/Lean guard, and P290 dictionary/source-union coverage matrix.

## Figure/Table/Theorem Plan

Table: one row per P285 mutation id, carrying P285 minimality class,
publication rollup bucket, P272 mapped constructor and guard verdict, P290
coverage reason, accepted/denied status, fail-closed reason, and evidence path
digest summary.

Summary table: P285 class counts, P285 publication bucket counts, P272
allowed/denied counts over the joined rows, P290 coverage counters, and zero
promotion/drift counters. W01 emits this table in
`workstreams/P299-W01-publication-rollup-source-union-table/p299_publication_rollup_source_union_summary.md`.

## Reviewer Risks

The rollup is citation packaging, not a new factoring method. It must not imply
that public certificate payload controls factor any public RSA modulus, and it
must fail closed on row-id drift, invented joins, or missing P272/P290 coverage.

## Publication Disposition

Use as appendix or footnote support for factor-certificate source-boundary
claims. No further P299 solver order is needed: the table/report already supply
the finite citation package, and broader prose integration belongs in a
separate publication assembly track.
