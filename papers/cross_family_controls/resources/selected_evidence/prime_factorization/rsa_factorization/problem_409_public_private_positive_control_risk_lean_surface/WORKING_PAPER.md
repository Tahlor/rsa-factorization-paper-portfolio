# Working Paper

## Appendix: Public/Private Positive-Control Risk Surface

P409-W01 formalizes the P383 public/private positive-control reviewer-risk
surface as finite local evidence. The checker validates the P383 W01 CSV/report
and W02 independent summary before emitting any claim. It preserves rows=143,
P376 rows=101, source-union rows=42, public payload ids
mut_006/mut_017/mut_028, P314 allowed=3, P314 denied=39, duplicate
positive-control identity keys=0, unsupported promotion rows=0, unsupported
public-search promotions=0, inferred cross-family identities=0, missing
source-family keys=0, missing/incompatible joins=0, P330 ambiguous
attachments=8, and P330 fail-closed missing attachments=104.

The six P383 W02 reviewer-risk classes are represented as inherited
positive-control identity, supplied/private source-union row, public payload row,
ambiguous publication-spine attachment, missing publication-spine attachment,
and unsupported public-search promotion. The emitted risk table assigns endpoint
and factor promotion permissions false for every class. The 143-row projection
keeps only compact row/class fields and fail-closed cell counts rather than
copying predecessor artifacts wholesale.

The Std-only Lean surface defines reviewer-risk class, source-family key
presence, public/private status, positive-control identity, ambiguous/missing
attachment status, and endpoint/factor promotion flags. It proves that valid
P409 rows cannot promote endpoint or factor evidence, ambiguous/missing
attachments remain fail-closed, and public payload permission alone is not
factor evidence.

This is appendix-scale boundary evidence only. It does not assert endpoint
discovery, factor recovery, hidden leakage, relation generation, public-N
factoring, asymptotic speed-up, Coppersmith/lattice/GNFS progress, GPU or remote
compute relevance, paid/private resource use, bounties, leaderboards, routine
tuning, or practical RSA breakage.
