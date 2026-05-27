# P222-W01 Result

## Status

Pass. The workstream contains a rerunnable CPU-local replay script, compact
JSON report, compact CSV constructor table, Std-only Lean bridge, and this
result note.

## Commands Run

- `lean problem_222_supplied_bit_mixed_radix_permission_compaction/workstreams/P222-W01-supplied-bit-mixed-radix-permission-lean-bridge/p222_permission_bridge.lean`
- `python3 problem_222_supplied_bit_mixed_radix_permission_compaction/workstreams/P222-W01-supplied-bit-mixed-radix-permission-lean-bridge/replay_bridge.py --self-test`
- `python3 problem_222_supplied_bit_mixed_radix_permission_compaction/workstreams/P222-W01-supplied-bit-mixed-radix-permission-lean-bridge/replay_bridge.py --self-test --update-manifest`
- `rg -n "s[o]rry|adm[i]t|ax[i]om|uns[a]fe" problem_222_supplied_bit_mixed_radix_permission_compaction/workstreams/P222-W01-supplied-bit-mixed-radix-permission-lean-bridge`
- `python3 -m json.tool problem_222_supplied_bit_mixed_radix_permission_compaction/workstreams/P222-W01-supplied-bit-mixed-radix-permission-lean-bridge/p222_bridge_report.json >/dev/null`
- `python3 -m json.tool problem_222_supplied_bit_mixed_radix_permission_compaction/artifacts/manifest.json >/dev/null`

## Inputs

- `problem_12_independent_mixed_radix_leakage_thresholds/workstreams/P012-W01-independent-mixed-radix-threshold-catalogue/mixed_radix_threshold_results.json`
- `problem_12_independent_mixed_radix_leakage_thresholds/workstreams/P012-W02-mixed-radix-residue-semantics-barrier/mixed_radix_semantics_check.json`
- `problem_146_mixed_radix_public_source_formal_permission_gate/workstreams/P146-W01-mixed-radix-public-source-formal-permission-gate/mixed_radix_permission_report.json`
- `problem_146_mixed_radix_public_source_formal_permission_gate/workstreams/P146-W01-mixed-radix-public-source-formal-permission-gate/mixed_radix_permission_gate.lean`
- `problem_172_supplied_prime_bit_source_permission_matrix/workstreams/P172-W01-supplied-source-permission-matrix/supplied_source_permission_matrix.json`
- `problem_172_supplied_prime_bit_source_permission_matrix/workstreams/P172-W02-reviewer-facing-appendix-table/reviewer_appendix_derivation_summary.json`
- `problem_190_supplied_prime_bit_endpoint_permission_compaction/workstreams/P190-W01-supplied-source-endpoint-compaction/endpoint_permission_compaction_report.json`

## Inherited Coverage

- P012 semantics: 1,125 rows, zero mismatches, and exact source type coverage
  for `gap_mod_m`, `p_mod_m_control`, and `sum_mod_m`.
- P146 replay: 1,253 rows, zero blocker rows, zero silent drops, and retained
  P012 mixed-radix backing.
- P172 source matrix: 2,641 rows, exact predecessor row counts, and all
  predecessor drift gates passing.
- P190 endpoint compaction: 42 endpoint groups representing 2,641 P172 rows,
  zero silent drops, zero inherited drift, and 90 endpoint-allowed singleton
  direct-divisibility rows.

## Constructor Counts

The bridge emits only the closed constructor vocabulary:

- `mixed_radix_source`: 4,520 count-backed row memberships.
- `supplied_prime_bits`: 79 count-backed row memberships.
- `public_source_only`: 46 count-backed row memberships.
- `independent_source_denied`: 4,816 count-backed row memberships.
- `singleton_direct_divisibility`: 90 count-backed row memberships.
- `endpoint_payload_present`: 90 count-backed row memberships.
- `unsupported_supplied_bit_endpoint`: 6 count-backed row memberships.

The memberships include P012, P146, and P190 bridge groups, so they are not a
deduplicated predecessor-row total.

## Guard Counters

- Endpoint-allowed rows: 90.
- Endpoint-allowed rows without singleton direct evidence: 0.
- Endpoint-allowed rows without endpoint payload or predecessor witness: 0.
- Public-source-only rows promoted: 0.
- Independent-denied rows promoted: 0.
- Unsupported rows promoted: 0.
- P190 silent drops: 0.
- P190 inherited drift: 0.
- Fail-closed blocker rows: 184 positive-width rows, retained as explicit
  blocker rows rather than mapped to endpoint permission.

## Lean Bridge

The Lean file imports only `Std` and checks locally. The theorem names are:

- `endpoint_permission_requires_singleton_and_payload`
- `public_source_only_denied`
- `independent_source_denied_denied`
- `mixed_radix_source_without_endpoint_payload_denied`
- `supplied_prime_bits_without_endpoint_payload_denied`
- `unsupported_supplied_bit_endpoint_denied`

## Manifest

`artifacts/manifest.json` is updated by the self-test with input paths, output
paths, commands, predecessor count checks, constructor counts, guard counters,
Lean theorem names, and SHA256 digests.

## Claim Boundary

This artifact supports only a finite source/endpoint-permission compaction over
the named local RSA-style semiprime artifacts. It does not assert public-N
leakage, hidden bit discovery, Coppersmith/lattice/GNFS progress, root
recovery, factor search success, practical RSA breakage, GPU or remote compute
relevance, paid API use, private credentials, bounties, leaderboards, routine
parameter tuning, or broader asymptotic claims.

## Recommendation

Close W01 as section/appendix material. Continue only if a manager wants a
prose reviewer table derived from the same CSV; no new factoring experiment is
indicated by this artifact.
