# P227-W01 Result

Status: pass.

## Commands

- `python3 problem_227_cross_family_endpoint_evidence_triage_refresh/workstreams/P227-W01-cross-family-endpoint-evidence-refresh-matrix/build_cross_family_endpoint_evidence_refresh_matrix.py --self-test`
- `python3 problem_227_cross_family_endpoint_evidence_triage_refresh/workstreams/P227-W01-cross-family-endpoint-evidence-refresh-matrix/build_cross_family_endpoint_evidence_refresh_matrix.py --self-test --update-manifest`
- `python3 -m json.tool problem_227_cross_family_endpoint_evidence_triage_refresh/workstreams/P227-W01-cross-family-endpoint-evidence-refresh-matrix/p227_cross_family_endpoint_evidence_refresh_report.json >/dev/null`
- `python3 -m json.tool problem_227_cross_family_endpoint_evidence_triage_refresh/artifacts/manifest.json >/dev/null`

## Artifact

The workstream contains a deterministic CPU-local script,
`build_cross_family_endpoint_evidence_refresh_matrix.py`, plus:

- `p227_cross_family_endpoint_evidence_refresh_report.json`
- `p227_cross_family_endpoint_evidence_refresh_matrix.csv`
- `RESULT.md`

The script loads only the five named local source artifacts and fails closed on
missing files, invalid JSON, unexpected top-level shapes, source-count drift, or
closed-vocabulary drift.

## Source Count Conservation

- P208 matrix rows: 42.
- P214 CFRAC boundary rows: 117.
- P216 factor-certificate mutation rows: 42.
- P217 approximate-phi mutation rows: 45.
- P219 multiplier payload-source mutation rows: 160 over 20 retained P204 rows.

## Family Counts

The refreshed matrix has 28 compact rows:

- P208 baseline families: 5 rows.
- P214 CFRAC endpoint retention source families: 2 rows.
- P216 factor-certificate mutation verdict classes: 5 rows.
- P217 approximate-phi mutation labels: 10 rows.
- P219 multiplier payload-source replay verdicts: 6 rows.

Aggregate denied rows across the summarized source classes: 381.
Aggregate allowed control rows: 25. These controls are retained separately from
public discovery or endpoint-promotion claims.

## Guard Totals

- P214 reports zero inherited drift, count drift, invented provenance, silent
  drops, invalid JSON, missing inputs, unknown labels/verdicts, and retained-row
  promotions beyond P201.
- P216 reports all guard totals zero: invented factor evidence, private-seeded
  public discovery, public claims without endpoint payload, schema-invalid
  acceptances, silent drops, unknown taxonomy labels, and unsupported public
  claims accepted.
- P217 reports zero inherited drift and zero silent drops; endpoint permission
  counts are false=30 and true=15.
- P219 reports zero endpoint promotions, zero expected/actual mismatches, zero
  transfer-only acceptances, zero source-policy-only acceptances, and inherited
  P204 silent_drops=0.

## Blocker Coverage

Every matrix row with a nonzero denied count has a nonempty `blocker_reason`
tied to retained source fields or source verdicts, including missing endpoint
payload, recurrence not retained, private-seeded-only control, schema invalid,
source/provenance only, transfer only, unsupported endpoint, and unjoined
fail-closed classes.

## Unsupported Claim Boundary

`unsupported_factor_claim_promoted_count` is exactly 0. Unsupported endpoint or
unsupported public-claim source classes are counted as blocked evidence only;
none is labeled as supported public factor discovery, endpoint promotion, new
factor recovery, public leakage, asymptotic speed-up, or practical RSA
breakage.

## Manifest Status

The `--self-test --update-manifest` path updates
`problem_227_cross_family_endpoint_evidence_triage_refresh/artifacts/manifest.json`
with source paths, output paths, command lines, exact source counts, matrix row
counts, aggregate guard totals, zero unsupported-claim promotions, and SHA256
digests. The self-test verifies the manifest entry when `--update-manifest` is
used.

## Paper Effect

This strengthens P227 as section or appendix material: the artifact gives a
checkable cross-family map showing that retained source, recurrence, residue,
policy, or mutation evidence is not promoted unless the local row retains the
endpoint payload/control required by the source report. It does not support a
new factorization method or RSA break claim.

Recommendation: close W01 as complete and treat the artifact as section or
appendix evidence for the endpoint-payload barrier.
