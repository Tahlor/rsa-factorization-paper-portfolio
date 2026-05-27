# RESULT

Work order: `P409-W01-p383-public-private-risk-lean-surface`
Status: `passed`

## Commands

- `python3 problem_409_public_private_positive_control_risk_lean_surface/workstreams/P409-W01-p383-public-private-risk-lean-surface/p409_p383_public_private_risk_surface.py --self-test`
- `python3 problem_409_public_private_positive_control_risk_lean_surface/workstreams/P409-W01-p383-public-private-risk-lean-surface/p409_p383_public_private_risk_surface.py --self-test --update-manifest`
- `lean problem_409_public_private_positive_control_risk_lean_surface/workstreams/P409-W01-p383-public-private-risk-lean-surface/P409PublicPrivateRiskSurface.lean`
- `rg -n "s[o]rry|adm[i]t|ax[i]om|const[a]nt|uns[a]fe" problem_409_public_private_positive_control_risk_lean_surface/workstreams/P409-W01-p383-public-private-risk-lean-surface`
- `python3 -m json.tool problem_409_public_private_positive_control_risk_lean_surface/workstreams/P409-W01-p383-public-private-risk-lean-surface/p409_p383_public_private_risk_surface_report.json >/dev/null`
- `python3 -m json.tool problem_409_public_private_positive_control_risk_lean_surface/artifacts/manifest.json >/dev/null`

## Evidence

- Checker: `problem_409_public_private_positive_control_risk_lean_surface/workstreams/P409-W01-p383-public-private-risk-lean-surface/p409_p383_public_private_risk_surface.py`
- JSON report: `problem_409_public_private_positive_control_risk_lean_surface/workstreams/P409-W01-p383-public-private-risk-lean-surface/p409_p383_public_private_risk_surface_report.json`
- Reviewer-risk table: `problem_409_public_private_positive_control_risk_lean_surface/workstreams/P409-W01-p383-public-private-risk-lean-surface/p409_p383_reviewer_risk_table.csv`
- 143-row projection: `problem_409_public_private_positive_control_risk_lean_surface/workstreams/P409-W01-p383-public-private-risk-lean-surface/p409_p383_row_class_projection.csv`
- Lean surface: `problem_409_public_private_positive_control_risk_lean_surface/workstreams/P409-W01-p383-public-private-risk-lean-surface/P409PublicPrivateRiskSurface.lean`
- Manifest: `problem_409_public_private_positive_control_risk_lean_surface/artifacts/manifest.json`

## Preserved P383 Counters

Rows=143; P376 rows=101; source-union rows=42; public payload ids=mut_006,mut_017,mut_028; P314 allowed=3; P314 denied=39; duplicate positive-control identity keys=0; unsupported promotion rows=0; unsupported public-search promotions=0; inferred cross-family identities=0; missing source-family keys=0; missing/incompatible joins=0; P330 ambiguous attachments=8; P330 fail-closed missing attachments=104.

## Risk Surface

The risk table has 6 classes, all with endpoint and factor promotion permissions set to false. The row projection keeps all 143 P383 W01 audit rows and records primary reviewer-risk classes plus fail-closed cell counts without copying predecessor tables wholesale.

## Lean Surface

`P409PublicPrivateRiskSurface.lean` imports only `Std` and proves that valid P409 rows cannot promote endpoint or factor evidence, ambiguous/missing attachments remain fail-closed, and public payload permission alone is not factor evidence.

## Claim Boundary

Finite local P383 public/private positive-control reviewer-risk evidence only. This result does not claim endpoint discovery, factor recovery, hidden leakage, relation generation, public-N factoring, Coppersmith/lattice/GNFS progress, remote/GPU compute relevance, paid/private resource use, bounties, leaderboards, routine tuning, or practical RSA breakage.

## Paper Effect

W01 strengthens the appendix/barrier route by making P383's reviewer-risk table and join counters citable as a checked no-overpromotion Lean surface. It reduces reviewer risk rather than creating a new factoring method.
