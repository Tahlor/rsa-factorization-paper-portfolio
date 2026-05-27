# P113-W01 Result

Status: pass.

Commands run:

- `python3 problem_113_prime_lattice_relation_retention_failure_certificate_gate/workstreams/P113-W01-retention-failure-certificate/retention_failure_certificate.py --self-test`
- `python3 problem_113_prime_lattice_relation_retention_failure_certificate_gate/workstreams/P113-W01-retention-failure-certificate/retention_failure_certificate.py --update-manifest`
- `python3 -m json.tool problem_113_prime_lattice_relation_retention_failure_certificate_gate/workstreams/P113-W01-retention-failure-certificate/retention_failure_certificate_report.json >/dev/null`
- `python3 -m json.tool problem_113_prime_lattice_relation_retention_failure_certificate_gate/artifacts/manifest.json >/dev/null`

Assumptions:

- The certificate classifies retained fields in local P003/P035/P036/P094 artifacts only.
- P018 comparability follows the stored P035 `p018_gate` flags and parameter-mismatch notes; no new relation-generation sweep was run.
- Strict replay blockers are field-retention blockers, not mathematical impossibility claims.

Pass/fail criteria:

- P035 adapted P003 rows covered: 40 of 40.
- P036 rank-threshold rows covered: 3 of 3.
- P094 source classifications cross-checked: 5 of 5.
- Mismatches: 0.
- P018 relation-yield comparable P035 rows: 0.
- Named rank-threshold replay rows: 3.
- Strict recorded-row rank replay rows: 0.
- Strict endpoint-certificate replay rows: 0.

Source-field blockers:

- P035 rows with strict replay blockers: 40.
- P036 rows with strict replay blockers: 3.
- P094 classifications with strict replay blockers: 5.

Manifest status:

- `artifacts/manifest.json` records W01 output paths, command lines, input paths, and SHA256 digests.

Claim boundary:

The checked claim is limited to finite retained-field classification for named toy RSA-semiprime relation artifacts. The artifact does not claim relation-generation improvement, smoothness-yield improvement, dependency discovery, lattice/CVP/GNFS speedup, asymptotic factorization, or practical RSA breakage.

Close/continue recommendation:

Continue for paper integration. P094 is reused as source evidence with zero label drift, but it does not fully subsume W01 because it does not emit the 40 adapted P003/P035 rows as row-level P113 certificate records.
