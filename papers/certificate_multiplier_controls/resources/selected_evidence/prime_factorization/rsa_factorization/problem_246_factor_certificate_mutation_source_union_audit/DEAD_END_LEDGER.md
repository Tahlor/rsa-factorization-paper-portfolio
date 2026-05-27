# Dead-End Ledger

Record failed pivots, negative results, blockers, and whether each item is a
useful paper result or only an execution obstacle.

## W01 Granularity Boundary

W01 found no execution blocker. It records a useful granularity limitation:
P216/P232 and P224 expose deterministic P216 mutation row keys, but P227/P236
represent P216 as aggregate verdict buckets. The W01 artifact therefore
reconciles P227/P236 at bucket granularity and does not infer row-level joins for
those aggregate sources.
