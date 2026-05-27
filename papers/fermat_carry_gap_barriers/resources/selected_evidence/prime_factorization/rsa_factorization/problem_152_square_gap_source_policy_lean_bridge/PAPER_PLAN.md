# Paper Plan

## Target Shape

Section material: a clear Fermat-source policy bridge. A non-specialist abstract
can state that close-prime methods factor only when their narrow-gap endpoint
holds, while adaptive transcripts or supplied balance data do not create a
public factoring shortcut.

## Core Claim

W01 supports a bounded finite claim: existing P126/P129 source-policy rows can
be normalized into a small finite constructor vocabulary, conserving all 720
P126 rows and 469 P129 rows or aggregates, and a Lean-checked fail-closed
permission rule rejects public Fermat shortcut permission unless a retained
close-prime endpoint/first-success constructor is present.

## Baseline

P126 supplies 720 source-policy rows with zero inherited drift and zero
unsupported public-speedup or close-prime public-N shortcut promotions. P129
supplies 469 source/endpoint rows or aggregates with zero inherited drift and
zero unsupported public Fermat promotions. P009 and P078 provide the local Lean
style for square-gap and first-success statements.

## Figure/Table/Theorem Plan

Table: common constructor coverage over P126 and P129, including source problem,
source row id or aggregate id, final predecessor verdict, normalized
constructor, endpoint flag, permission flag, and evidence paths.

Theorem: a Std-only Lean file defining the finite constructor vocabulary and a
public-shortcut permission predicate, then proving that public fixed predicates,
adaptive transcripts, supplied balance/ratio or phi rows, endpoint-policy
aggregates, unsupported public Fermat rows, and fail-closed rows do not receive
permission unless the retained close-prime first-success constructor is present.

## Reviewer Risks

- P126 and P129 overlap on P067/P078 but are not identical reports; W01 must not
  deduplicate across them unless an exact source identifier supports it.
- A supplied balance, phi, or endpoint certificate is not public leakage from
  `N`; W01 must not promote these rows to public shortcut evidence.
- A theorem that merely restates unchecked Python labels is only useful if the
  fixture self-test proves row conservation, closed vocabulary, and zero
  unsupported public promotions before the Lean rule is applied.

## Next Thread To Tug

P152 is closed as section-level material. The next action belongs to manuscript
packaging, using the W01 compact table, manifest, and Lean theorem as evidence.
