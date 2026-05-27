# P174-W01 Result

Status: passed.

## Commands

- `python3 problem_174_fermat_window_endpoint_normal_form_kernel/workstreams/P174-W01-fermat-endpoint-normal-form-lean-bridge/fermat_endpoint_normal_form_replay.py --self-test`
- `python3 problem_174_fermat_window_endpoint_normal_form_kernel/workstreams/P174-W01-fermat-endpoint-normal-form-lean-bridge/fermat_endpoint_normal_form_replay.py --self-test --update-manifest`
- `python3 -m json.tool problem_174_fermat_window_endpoint_normal_form_kernel/workstreams/P174-W01-fermat-endpoint-normal-form-lean-bridge/fermat_endpoint_normal_form_report.json >/dev/null`
- `python3 -m json.tool problem_174_fermat_window_endpoint_normal_form_kernel/artifacts/manifest.json >/dev/null`
- `lean problem_174_fermat_window_endpoint_normal_form_kernel/workstreams/P174-W01-fermat-endpoint-normal-form-lean-bridge/fermat_endpoint_normal_form_bridge.lean`
- `rg -n "s[o]rry|adm[i]t|ax[i]om|uns[a]fe" problem_174_fermat_window_endpoint_normal_form_kernel/workstreams/P174-W01-fermat-endpoint-normal-form-lean-bridge`

## Input Coverage

- P078: all 5 retained replay rows from `p055_replay_report.json`.
- P090: all 25 retained source records from `public_window_source_classifier_report.json`.
- P111: one retained aggregate rounding-policy report row from `rounding_endpoint_linter_report.json`, representing 405 generated endpoint-rounding variants in the predecessor report.
- Guard rows: one balanced-gap lower-bound-only guard tied to the P025 Lean fixture and one unsupported endpoint-claim guard.

P111 generated variants are consumed as an aggregate because the P111 report exposes the checked aggregate counts and source-mismatch counters, not every generated variant as a standalone source row.

## Counts

| constructor | multiplicity |
|---|---:|
| `exact_close_prime_endpoint` | 5 |
| `first_success_certificate` | 10 |
| `balanced_gap_lower_bound` | 1 |
| `public_window_only` | 5 |
| `rounding_policy_only` | 405 |
| `adaptive_source_only` | 10 |
| `unsupported_fermat_endpoint_claim` | 1 |

| verdict | multiplicity |
|---|---:|
| `allow_exact_close_prime_first_success` | 15 |
| `deny_balanced_gap_lower_bound_only` | 1 |
| `deny_public_window_only` | 5 |
| `deny_rounding_policy_only` | 405 |
| `deny_adaptive_source_only` | 10 |
| `deny_unsupported_fermat_endpoint_claim` | 1 |

Inherited drift counters are zero for P078 mismatches, P090 recurrence mismatches, and P111 endpoint-source mismatches.

## Lean Bridge

Lean artifact: `fermat_endpoint_normal_form_bridge.lean`.

Checked theorem names:

- `endpointPermission_iff_exact_close_prime_first_success_evidence`
- `exact_close_prime_endpoint_permitted`
- `first_success_certificate_permitted`
- `balanced_gap_lower_bound_only_denied`
- `public_window_only_denied`
- `rounding_policy_only_denied`
- `adaptive_source_only_denied`
- `unsupported_fermat_endpoint_claim_denied`

The bridge imports only `Std`, defines the finite P174 constructor and verdict types, proves endpoint permission is equivalent to retained exact close-prime first-success evidence, and proves denial theorems for the non-permitted constructors.

## Claim Boundary

This artifact supports a finite normal-form claim only: over the retained P078/P090/P111 predecessor artifacts and two fail-closed guard constructors, endpoint permission is allowed only for rows cross-checked to exact close-prime first-success evidence. It does not claim public close-prime detection, broad Fermat scanning, asymptotic speed-up, Coppersmith/lattice/GNFS progress, or practical RSA breakage.

## Recommendation

Continue as section or appendix material. The artifact is strong enough to cite as a checked finite endpoint-permission normal form, while the P111 aggregate-row limitation should stay explicit in any paper text.
