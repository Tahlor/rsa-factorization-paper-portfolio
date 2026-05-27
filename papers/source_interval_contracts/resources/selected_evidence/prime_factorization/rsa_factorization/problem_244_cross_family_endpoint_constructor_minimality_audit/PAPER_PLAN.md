# Paper Plan

## Target Shape

Section material: endpoint-constructor minimality audit. A non-specialist
abstract can say the paper's endpoint schema supports factor claims only
through a small set of positive evidence constructors; deleting the last such
constructor makes the claim fail in the retained finite audit.

## Core Claim

Within the fixed P236 cross-family endpoint schema, every supported
public-factor endpoint bucket has W01 deletion coverage. Deleting the last
retained positive constructor makes the row denied, while deleting one of
several positive constructors is allowed only when another retained positive
constructor remains in the same original bucket.

## Baseline

P236 endpoint schema core and constructor table, checked against P224/P227/P229.
W01 must additionally carry P224/P227 source coverage and P232/P237
guard/dictionary coverage so the constructor-minimality audit is not just a
renaming of P236.

## Figure/Table/Theorem Plan

- Table: one deletion-minimality row per P236 supported bucket and retained
  accepted constructor, plus an all-positive-constructors-deleted row per bucket.
- Summary: supported bucket counts by source artifact and accepted constructor.
- Guard panel: exact P224/P227/P232/P237 source counts, silent-drop counters,
  unsupported-promotion counters, ambiguous-positive-constructor-name counters.
- Optional proof note only if W01 explicitly chooses a Lean check; otherwise no
  Lean proof is required.

## Reviewer Risks

- P236 support already proves a positive-constructor predicate, so W01 must show
  the separate minimality/deletion question rather than restating the schema.
- P232 and P237 are guard/dictionary source families, not row-level predecessors
  of the P236 table. W01 should avoid inferred row joins and instead preserve
  exact source coverage plus explicit vocabulary mappings.
- No practical RSA break or factor-search claim is in scope.

## Next Thread To Tug

Use P236's constructor table as the spine, join P224/P227/P232/P237 evidence classes, and run one deletion check per positive-constructor bucket.

## W01 Update

W01 completed the first table target without inferring row-level joins from
P232/P237. A manager-facing next step is to decide whether the 111-row deletion
table should become a compact section table or appendix table, with the main
text using only the aggregate counts and claim boundary recorded in
`CLAIMS.yaml`.

## Closure Update

Manager review closed P244 as goal achieved. Use the aggregate counts and claim
boundary in the main text, and keep the 111-row deletion table as supporting
evidence. No new solver work order is needed inside this route.
