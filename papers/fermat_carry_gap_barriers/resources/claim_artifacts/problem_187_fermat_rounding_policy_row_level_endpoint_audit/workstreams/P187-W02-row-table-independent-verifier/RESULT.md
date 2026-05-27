# P187-W02 Row/Table Independent Verifier Result

Status: passed.

## Artifacts

- Verifier script: `p187_w02_independent_verifier.py`
- JSON verification report: `p187_w02_verification_report.json`
- Manifest: `../../artifacts/manifest.json`

## Commands

```bash
python3 problem_187_fermat_rounding_policy_row_level_endpoint_audit/workstreams/P187-W02-row-table-independent-verifier/p187_w02_independent_verifier.py --self-test
python3 problem_187_fermat_rounding_policy_row_level_endpoint_audit/workstreams/P187-W02-row-table-independent-verifier/p187_w02_independent_verifier.py --self-test --update-manifest
python3 -m json.tool problem_187_fermat_rounding_policy_row_level_endpoint_audit/workstreams/P187-W02-row-table-independent-verifier/p187_w02_verification_report.json >/dev/null
python3 -m json.tool problem_187_fermat_rounding_policy_row_level_endpoint_audit/artifacts/manifest.json >/dev/null
```

## Checks Performed

- Recomputed SHA256 digests for every W01 input and output path recorded in
  `artifacts/manifest.json`; all matched the W01 manifest, and W01 input paths
  also matched `p187_w01_row_level_endpoint_audit_report.json`.
- Recomputed W01 row counters directly from `rows`: 2,972 normalized rows,
  endpoint label counts, endpoint verdict counts, P111 source-class counts,
  P111 variant-family counts, P174 verdict counts, P179 verdict counts, and
  required zero guard counters.
- Parsed the compact Markdown audit table and checked its coverage,
  endpoint-label, verdict, and guard-counter tables against the W01 JSON row
  payloads and summary fields.
- Parsed predecessor JSON reports directly and checked stable boundaries: 405
  unique P111 variant ids, 33 retained P174 rows with one P111 aggregate
  cross-check of multiplicity 405, 2,534 retained P179 rows or aggregate-only
  units, 11 P179 aggregate-only units, and inherited zero drift or unsupported
  public-speedup counters.
- Checked endpoint policy directly from W01 rows: only
  `exact_first_success_endpoint`, `exact_square_witness_endpoint`, and
  `retained_factor_payload_endpoint` rows have endpoint permission; public
  window, rounding policy, balance, source, residue density, unsupported,
  aggregate-only, and unjoined fail-closed rows are not promoted.

## Mismatch Counters

| counter | value |
| --- | ---: |
| verifier failures | 0 |
| W01 hash paths checked | 8 |
| normalized rows checked | 2,972 |
| non-endpoint label promotions | 0 |
| aggregate-only promotions | 0 |
| unjoined fail-closed policy mismatches | 0 |

## Manifest Status

`artifacts/manifest.json` was updated with the W02 verifier artifact, command,
input paths, output paths, pass/fail counters, verification status, and SHA256
digests for the W02 script/report/result plus the W01 and predecessor inputs
used by the verifier. The manifest file itself is parsed but is not included in
the W02 SHA256 map to avoid a self-referential digest.

## Claim Boundary

This is verifier-only evidence over named local P111, P174, P179, and P187-W01
artifacts. It does not run new close-prime scans, broad Fermat searches,
semiprime sampling, Coppersmith/lattice/GNFS experiments, GPU work, remote
accelerators, paid APIs, private credentials, factor databases, leaderboards,
or bounty workflows.

The supported claim is bounded to finite retained close-prime and square-gap
rows from the named local artifacts. It does not assert practical RSA breakage,
public-N factor recovery, a public close-prime detector, average-case RSA
behavior, asymptotic speed-up, or validity beyond those artifacts.

## Recommendation

Close P187 as appendix evidence if the manager accepts verifier-only support
for W01's row-level replay and compact table consistency. If not closed, the
next action should be a paper/writeup integration task, not a broader Fermat
search.
