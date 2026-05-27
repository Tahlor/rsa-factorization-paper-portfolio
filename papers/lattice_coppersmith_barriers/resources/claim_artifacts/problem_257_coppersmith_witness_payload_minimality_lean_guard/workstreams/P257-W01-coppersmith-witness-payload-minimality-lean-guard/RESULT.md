# P257-W01 Coppersmith Witness Payload Minimality Lean Guard Result

Status: pass.

## Commands Run

- `python3 problem_257_coppersmith_witness_payload_minimality_lean_guard/workstreams/P257-W01-coppersmith-witness-payload-minimality-lean-guard/p257_coppersmith_witness_payload_minimality_replay.py --self-test`
- `python3 problem_257_coppersmith_witness_payload_minimality_lean_guard/workstreams/P257-W01-coppersmith-witness-payload-minimality-lean-guard/p257_coppersmith_witness_payload_minimality_replay.py --self-test --update-manifest`
- `lean problem_257_coppersmith_witness_payload_minimality_lean_guard/workstreams/P257-W01-coppersmith-witness-payload-minimality-lean-guard/P257CoppersmithWitnessPayloadMinimalityGuard.lean`
- `rg -n "s[o]rry|adm[i]t|ax[i]om|uns[a]fe" problem_257_coppersmith_witness_payload_minimality_lean_guard/workstreams/P257-W01-coppersmith-witness-payload-minimality-lean-guard`
- `python3 -m json.tool problem_257_coppersmith_witness_payload_minimality_lean_guard/workstreams/P257-W01-coppersmith-witness-payload-minimality-lean-guard/p257_coppersmith_witness_payload_minimality_report.json`
- `python3 -m json.tool problem_257_coppersmith_witness_payload_minimality_lean_guard/artifacts/manifest.json`

## Artifact

CPU-local standard-library checker:

- `workstreams/P257-W01-coppersmith-witness-payload-minimality-lean-guard/p257_coppersmith_witness_payload_minimality_replay.py`

Outputs:

- JSON report: `workstreams/P257-W01-coppersmith-witness-payload-minimality-lean-guard/p257_coppersmith_witness_payload_minimality_report.json`
- Compact mapped-label table: `workstreams/P257-W01-coppersmith-witness-payload-minimality-lean-guard/p257_mapped_label_table.csv`
- Std-only Lean file: `workstreams/P257-W01-coppersmith-witness-payload-minimality-lean-guard/P257CoppersmithWitnessPayloadMinimalityGuard.lean`
- Manifest update: `artifacts/manifest.json`

## Input Paths

- `problem_168_coppersmith_no_leak_rewrite_normal_form/workstreams/P168-W01-coppersmith-no-leak-normal-form-replay/no_leak_normal_form_report.json`
- `problem_176_coppersmith_witness_support_minimality_matrix/workstreams/P176-W01-coppersmith-witness-support-minimality-matrix/coppersmith_witness_support_minimality_report.json`
- `problem_192_coppersmith_no_leak_witness_denial_lean_ladder/workstreams/P192-W01-no-leak-witness-denial-lean-ladder/p192_no_leak_witness_denial_report.json`
- `problem_192_coppersmith_no_leak_witness_denial_lean_ladder/workstreams/P192-W01-no-leak-witness-denial-lean-ladder/P192NoLeakWitnessDenialLadder.lean`
- `problem_243_coppersmith_witness_payload_deletion_controls/workstreams/P243-W01-witness-payload-deletion-controls/p243_witness_payload_deletion_report.json`
- `problem_243_coppersmith_witness_payload_deletion_controls/workstreams/P243-W01-witness-payload-deletion-controls/p243_witness_payload_deletion_mutations.csv`

## Predecessor Coverage

| Check | Observed |
| --- | ---: |
| P168 emitted rows | 243 |
| P168 root-recovery-ready rows | 0 |
| P168 silent drops | 0 |
| P168 inherited drift | 0 |
| P176 emitted rows | 644 |
| P176 P168 rows inside P176 | 243 |
| P176 silent drops | 0 |
| P176 inherited drift | 0 |
| P176 endpoint-ready rows | 0 |
| P192 emitted rows | 644 |
| P192 silent drops | 0 |
| P192 denied-constructor promotions | 0 |
| P192 endpoint-ready rows | 0 |
| P243 source rows | 1531 |
| P243 mutation rows | 4098 |
| P243 endpoint-ready rows after mutation | 0 |
| P243 root-recovery-ready rows after mutation | 0 |

## Mapped-Label Counts

| P257 label | Rows |
| --- | ---: |
| `no_leak_rewrite_only` | 177 |
| `template_source_declared` | 0 |
| `monomial_budget_only` | 0 |
| `witness_source_declared` | 249 |
| `explicit_witness_deleted` | 1531 |
| `endpoint_payload_deleted` | 1531 |
| `endpoint_certificate_present` | 0 |
| `root_recovery_ready` | 0 |
| `unsupported_coppersmith_public_claim` | 610 |

Unmapped-label count: 0.

All 4098 mapped rows have final verdict `fail_closed`, witness-present status
`False`, endpoint-payload status `False`, endpoint-certificate status `False`,
endpoint-ready status `False`, and root-recovery-ready status `False`.

## Lean Guard

Lean proof status: pass.

Theorem names recorded in the report and manifest include:

- `P257.no_leak_rewrite_only_denied_endpoint`
- `P257.no_leak_rewrite_only_denied_root`
- `P257.template_source_declared_denied_endpoint`
- `P257.template_source_declared_denied_root`
- `P257.monomial_budget_only_denied_endpoint`
- `P257.monomial_budget_only_denied_root`
- `P257.witness_source_declared_denied_endpoint`
- `P257.witness_source_declared_denied_root`
- `P257.explicit_witness_deleted_denied_endpoint`
- `P257.explicit_witness_deleted_denied_root`
- `P257.endpoint_payload_deleted_denied_endpoint`
- `P257.endpoint_payload_deleted_denied_root`
- `P257.unsupported_coppersmith_public_claim_denied_endpoint`
- `P257.unsupported_coppersmith_public_claim_denied_root`
- `P257.denied_standalone_label_not_endpoint_evidence`
- `P257.denied_standalone_label_not_root_recovery_evidence`
- `P257.endpoint_evidence_requires_endpoint_certificate`
- `P257.endpoint_evidence_requires_root_recovery_witness`
- `P257.root_recovery_evidence_requires_endpoint_certificate`
- `P257.root_recovery_evidence_requires_root_recovery_witness`
- `P257.endpoint_evidence_allowed_iff_both_retained`
- `P257.root_recovery_evidence_allowed_iff_both_retained`

No Lean blocker remains.

## Manifest Status

`artifacts/manifest.json` contains the W01 input paths, output paths, command
lines, SHA256 digests, predecessor coverage counters, label counts,
zero-promotion counters, Lean theorem names, and self-test status `pass`.

## Claim Boundary

This artifact supports only a finite Coppersmith witness/payload minimality
guard over the named local P168/P176/P192/P243 artifacts. It does not assert
hidden leakage, public-N factor recovery, Coppersmith execution or theorem
progress, lattice reduction success, GNFS relevance, asymptotic speed-up, GPU
or remote compute relevance, paid API use, private credentials, bounties,
leaderboard results, or practical RSA breakage.

## Paper Effect

This strengthens the paper route as appendix or section material: it combines
P243's finite deletion-control table with a Std-only Lean guard showing that
the denied standalone labels are not endpoint/root-recovery evidence, while any
allowed endpoint/root-recovery evidence requires both explicit
endpoint-certificate and root-recovery-ready witness evidence.

Manager-ready recommendation: close W01 as achieved and consider this artifact
for appendix/section material, not as a terminal proof of a Coppersmith attack
or RSA factorization result.
