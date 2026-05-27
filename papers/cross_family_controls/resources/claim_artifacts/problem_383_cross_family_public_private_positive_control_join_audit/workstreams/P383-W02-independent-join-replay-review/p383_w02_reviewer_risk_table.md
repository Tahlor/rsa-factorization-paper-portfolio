# P383 W02 Reviewer-Risk Table

| Risk class | Supporting artifact/counter | Fail-closed rule |
|---|---|---|
| inherited positive-control identity | W01 CSV positive_control_identity_key duplicates=0; P376 ledger rows=101; inferred_cross_family_identity_rows=0 | Only exact positive-control identity keys count; duplicate or inferred cross-family identity rows fail the replay. |
| supplied/private source-union row | W01/P377/P360 source-union rows=42; P314 denied=39 | Denied, private, invalid, deleted, or unsupported mutation rows remain non-public and are not promoted. |
| public payload row | public payload ids=mut_006,mut_017,mut_028 | Only the named mutation ids with public payload permission are public payload rows; this is not factor evidence. |
| ambiguous publication-spine attachment | P330 ambiguous attachment counter=8 | Ambiguous publication-spine attachments are recorded as ambiguous_fail_closed and never exact joins. |
| missing publication-spine attachment | P330 fail-closed missing attachment counter=104 | Missing attachment cells are missing_fail_closed and are not used to infer source-family identity. |
| unsupported public-search promotion | W01 unsupported_public_search_promotion rows=0; P377 unsupported_public_search_promotions=0 | Any unsupported public-search or factor-evidence promotion drift fails W02 instead of promoting a claim. |
