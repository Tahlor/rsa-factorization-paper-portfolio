# P084-W02 Result

## Status

Pass. The W02 workstream packages the P084-W01 two-row denominator-endpoint
bridge as a paper-facing appendix note and machine-readable appendix table. The
table verifies against the W01 report with exactly two rows and zero mismatches.

## Commands Run

- `python3 -m json.tool problem_84_cfrac_denominator_endpoint_bridge_gate/workstreams/P084-W01-denominator-endpoint-bridge-gate/p084_denominator_endpoint_bridge_report.json >/dev/null`
- `python3 problem_84_cfrac_denominator_endpoint_bridge_gate/workstreams/P084-W02-denominator-endpoint-appendix-package/verify_p084_w02_appendix_table.py --write`
- `python3 problem_84_cfrac_denominator_endpoint_bridge_gate/workstreams/P084-W02-denominator-endpoint-appendix-package/verify_p084_w02_appendix_table.py`
- `rg -n "s[o]rry|adm[i]t|ax[i]om|uns[a]fe" problem_84_cfrac_denominator_endpoint_bridge_gate/workstreams/P084-W02-denominator-endpoint-appendix-package`
- `python3 -m json.tool problem_84_cfrac_denominator_endpoint_bridge_gate/workstreams/P084-W02-denominator-endpoint-appendix-package/p084_w02_appendix_table.json >/dev/null`
- `python3 -m json.tool problem_84_cfrac_denominator_endpoint_bridge_gate/artifacts/manifest.json >/dev/null`

## Artifacts

- Appendix note:
  `problem_84_cfrac_denominator_endpoint_bridge_gate/workstreams/P084-W02-denominator-endpoint-appendix-package/APPENDIX_NOTE.md`
- Machine-readable table:
  `problem_84_cfrac_denominator_endpoint_bridge_gate/workstreams/P084-W02-denominator-endpoint-appendix-package/p084_w02_appendix_table.json`
- Table verifier:
  `problem_84_cfrac_denominator_endpoint_bridge_gate/workstreams/P084-W02-denominator-endpoint-appendix-package/verify_p084_w02_appendix_table.py`
- Import-composition decision:
  `problem_84_cfrac_denominator_endpoint_bridge_gate/workstreams/P084-W02-denominator-endpoint-appendix-package/LEAN_IMPORT_DECISION.md`

## Table-Verifier Status

Pass. The verifier fails closed if the W01 report is missing, invalid JSON, no
longer has exactly two rows, no longer has zero mismatches, or if any appendix
table field disagrees with the W01-derived value. The checked table records:

- `w04_compact_repair_32-0_factor_recovery_sample_0`: valid square congruence,
  `x^2 mod N = y^2 mod N = 489482672`, minus gcd `47609`, plus gcd `50129`,
  selected branch `minus`, reason `selected_branch_nontrivial_factor`, mismatch
  count `0`.
- `w03_original_malformed_32-0_factor_recovery_sample_0`: square-congruence
  mismatch, `x^2 mod N = 489482672`, `y^2 mod N = 2375084726`, reason
  `SQUARE_CONGRUENCE_MISMATCH`, mismatch count `0`.

## Lean Import Decision

No W02 Lean file was added and no new W02 theorem names are promoted. W01
already checks the finite supplied-fixture bridge theorem names
`p084_w01_denominator_free_square_congruence`,
`p084_w01_denominator_free_minus_nontrivial_endpoint`, and
`p084_w01_denominator_free_minus_nontrivial_factor`. A W02 cross-problem import
composition would only duplicate the W01 standalone finite theorem and would
not add a distinct bridge theorem.

## Manifest Status

The problem manifest includes the W02 appendix note, appendix table, verifier
script, import decision note, and result note with source paths, commands,
parameters, and SHA256 digests. JSON validation passes.

## Claim Boundary

The bridge starts from supplied denominator-free CFRAC aggregate rows and checks
endpoint classification. It does not generate relations, discover dependencies,
improve smoothness yield, tune GNFS, or claim practical RSA breakage. Claims are
limited to the two named supplied toy RSA-style CFRAC fixtures over
`N=2386591561` and the W01 checked theorem fragments.

## Recommendation

Close P084 after manager review as a bounded appendix package, unless a future
manager identifies a distinct theorem beyond W01's checked finite bridge.
