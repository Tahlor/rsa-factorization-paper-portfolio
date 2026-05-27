# RESULT

Work order: `P383-W02-independent-join-replay-review`
Status: `passed`

## Commands

- `python3 problem_383_cross_family_public_private_positive_control_join_audit/workstreams/P383-W02-independent-join-replay-review/p383_w02_independent_join_replay_review.py --self-test`
- `python3 problem_383_cross_family_public_private_positive_control_join_audit/workstreams/P383-W02-independent-join-replay-review/p383_w02_independent_join_replay_review.py --self-test --update-manifest`

## Evidence

- Script: `problem_383_cross_family_public_private_positive_control_join_audit/workstreams/P383-W02-independent-join-replay-review/p383_w02_independent_join_replay_review.py`
- JSON summary: `problem_383_cross_family_public_private_positive_control_join_audit/workstreams/P383-W02-independent-join-replay-review/p383_w02_independent_join_replay_review_summary.json`
- Reviewer-risk table: `problem_383_cross_family_public_private_positive_control_join_audit/workstreams/P383-W02-independent-join-replay-review/p383_w02_reviewer_risk_table.md`
- Manifest: `problem_383_cross_family_public_private_positive_control_join_audit/artifacts/manifest.json`

## Recomputed W01 CSV Facts

Rows=143; P376 rows=101; source-union rows=42; public payload ids=mut_006,mut_017,mut_028; P314 allowed=3; P314 denied=39; duplicate positive-control identity keys=0; unsupported promotion rows=0; inferred cross-family identity rows=0; missing source-family keys=0.

## Pass/Fail Criteria

The self-test passes only when the recomputed W01 CSV counters match the W01 report, the W01 manifest entry, and compact counters from the named predecessor reports/CSVs. Any drift is fail-closed and leaves the claim unpromoted.

## Drift Checks

Passed=113; failed=0.

## Claim Boundary

Finite CPU-local independent replay of W01 bookkeeping over named local P383/P376/P377/P360/P319/P330 artifacts only; no endpoint discovery, factor recovery, hidden leakage, relation generation, public-N factor recovery, Coppersmith/lattice/GNFS progress, asymptotic speed-up, GPU or remote compute relevance, paid API use, private credentials, bounties, leaderboards, routine tuning, or practical RSA breakage is claimed.

## Paper Effect

W02 reduces reviewer risk for the appendix/barrier claim by replaying W01's finite bookkeeping independently and tabulating why inherited controls, supplied/private rows, ambiguous/missing attachments, and unsupported public-search promotions are not public RSA factoring evidence.
