# Handoff

Read `PROBLEM.yaml` first. The route is closed as goal achieved by manager
review 2026-05-25T03:05:37Z. The initial manager review is
`manager_reviews/20260525T025011Z_initial_manager_review.md`; the close review
is `manager_reviews/20260525T030537Z_close_review.md`.

The first artifact is complete:
`workstreams/P677-W01-residue-square-gap-summary-collision-corpus/RESULT.md`.
Start there, then read `report.json`, `residue_square_gap_collision_rows.csv`,
and `ResidueSquareGapSummaryCollisionCorpus.lean`.

P677-W01 generated 4773 odd toy semiprimes up to bound 25000 and selected 48
generated semiprime pairs where public residue summary tokens and public
square-gap summary tokens collide while retained CRT-lift payloads and exact
square-gap witnesses disagree and remain required.

Keep the duplicate boundary intact if citing the artifact: this is not P639
residue-only replay, P650 retained exact-witness pairing replay, P663 held-out
collision replay, P676 theorem packaging, graph-adjacency prose, or any factor
search. P639/P653/P659/P650/P663 were parsed as controls only, with zero
predecessor rows promoted. There is no open P677 solver work order; future work
belongs in paper assembly unless a new graph-checked artifact delta is recorded.
Put run logs in `.agent_runs/`, not here.
