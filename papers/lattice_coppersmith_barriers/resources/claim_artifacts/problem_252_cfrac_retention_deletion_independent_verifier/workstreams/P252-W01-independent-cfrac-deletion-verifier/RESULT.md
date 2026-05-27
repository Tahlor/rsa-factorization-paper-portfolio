# P252 W01 Result

Status: PASS

## Commands

- `python3 problem_252_cfrac_retention_deletion_independent_verifier/workstreams/P252-W01-independent-cfrac-deletion-verifier/p252_independent_cfrac_deletion_verifier.py --self-test`
- `python3 problem_252_cfrac_retention_deletion_independent_verifier/workstreams/P252-W01-independent-cfrac-deletion-verifier/p252_independent_cfrac_deletion_verifier.py --self-test --update-manifest`
- `python3 -m json.tool problem_252_cfrac_retention_deletion_independent_verifier/workstreams/P252-W01-independent-cfrac-deletion-verifier/p252_independent_cfrac_deletion_report.json >/dev/null`
- `python3 -m json.tool problem_252_cfrac_retention_deletion_independent_verifier/artifacts/manifest.json >/dev/null`
- `lean problem_240_cfrac_retention_deletion_lean_guard/workstreams/P240-W01-cfrac-retention-deletion-lean-guard/p240_cfrac_retention_deletion_guard.lean`
- `rg -n "s[o]rry|adm[i]t|ax[i]om|const[a]nt|uns[a]fe" problem_240_cfrac_retention_deletion_lean_guard/workstreams/P240-W01-cfrac-retention-deletion-lean-guard/p240_cfrac_retention_deletion_guard.lean`

## Independence Statement

This verifier parses only the named P214/P240 JSON, CSV, and Lean artifacts and
its own manifest output. It does not import or execute the P240 Python checker
implementation.

## Row Conservation And Verdict Counts

- P214 boundary rows: 117; source-family counts:
  {"P108_retained_convergent_field": 43, "P185_positive_constructor_absence": 74}.
- P214 final verdict counts:
  {"unjoined_fail_closed": 3, "unsupported_cfrac_endpoint": 114}; accepted endpoint
  predecessor rows: 0.
- P240 deletion rows: 47; mutation-kind counts:
  {"certificate_deleted": 4, "recurrence_deleted": 43}.
- Recomputed P252 final verdict counts:
  {"unsupported_cfrac_endpoint": 47}; public-claim
  supported rows: 0.

## Guard Counters

{
  "count_drift": 0,
  "deleted_row_promotions": 0,
  "deletion_implication_violations": 0,
  "invalid_json": 0,
  "json_csv_mismatches": 0,
  "lean_failed": 0,
  "lean_unavailable": 0,
  "manifest_consistency": 0,
  "missing_inputs": 0,
  "missing_p214_sources": 0,
  "proof_placeholder_hits": 0,
  "silent_drops": 0,
  "theorem_name_misses": 0,
  "unknown_labels_or_verdicts": 0,
  "unstable_row_identity": 0
}

## Lean Status

- Lean command: `lean problem_240_cfrac_retention_deletion_lean_guard/workstreams/P240-W01-cfrac-retention-deletion-lean-guard/p240_cfrac_retention_deletion_guard.lean`
- Lean status: passed
- Theorem-name check: passed;
  reported theorem count: 18.
- Placeholder scan: passed;
  placeholder hits: 0.

## Manifest Status

Manifest status in the final report: not_requested.

## Claim Boundary

The artifact supports only a finite independent replay claim over the named
P214/P240 CFRAC retention-deletion artifacts. It does not support continued-
fraction search, relation generation, dependency solving, factor recovery,
practical RSA breakage, asymptotic speed-up, Coppersmith/lattice/GNFS progress,
GPU/remote compute, paid API use, private credentials, bounties, or
leaderboards.

## Paper Effect

This strengthens the appendix-evidence route by reducing implementation-coupling
risk for the P240 deletion guard. Recommendation: keep as appendix evidence and
close W01 as a completed verifier artifact.
