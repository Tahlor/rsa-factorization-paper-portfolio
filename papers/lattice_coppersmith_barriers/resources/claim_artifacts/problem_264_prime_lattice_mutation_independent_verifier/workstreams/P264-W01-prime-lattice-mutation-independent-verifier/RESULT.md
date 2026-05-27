# P264-W01 Result

## Status

Complete. The CPU-local standard-library verifier passed and updated the P264
artifact manifest.

## Artifacts

- `p264_independent_verifier.py`: standalone verifier that parses the named
  P228/P250/P236 JSON, CSV, and Lean text artifacts directly.
- `p264_independent_verifier_report.json`: compact machine-readable report.
- `p264_reconciliation_table.csv`: one row per P228 mutation id.
- `../../artifacts/manifest.json`: W01 input/output paths, SHA256 digests,
  counts, Lean status, and self-test status.

## Commands Run

- `python3 problem_264_prime_lattice_mutation_independent_verifier/workstreams/P264-W01-prime-lattice-mutation-independent-verifier/p264_independent_verifier.py --self-test`
  - Result: passed; deterministic output true; JSON report parseable;
    reconciliation table rows 156; Lean status checked.
- `python3 problem_264_prime_lattice_mutation_independent_verifier/workstreams/P264-W01-prime-lattice-mutation-independent-verifier/p264_independent_verifier.py --self-test --update-manifest`
  - Result: passed; manifest consistency checked.
- `python3 -m json.tool problem_264_prime_lattice_mutation_independent_verifier/workstreams/P264-W01-prime-lattice-mutation-independent-verifier/p264_independent_verifier_report.json >/dev/null`
  - Result: passed.
- `python3 -m json.tool problem_264_prime_lattice_mutation_independent_verifier/artifacts/manifest.json >/dev/null`
  - Result: passed.
- `lean problem_250_prime_lattice_mutation_lean_guard/workstreams/P250-W01-prime-lattice-mutation-lean-guard/p250_prime_lattice_mutation_guard.lean`
  - Result: exit code 0.
- `lean problem_236_cross_family_endpoint_schema_lean_core/workstreams/P236-W01-cross-family-endpoint-schema-lean-core/p236_endpoint_schema_core.lean`
  - Result: exit code 0.
- `rg -n "s[o]rry|adm[i]t|ax[i]om|const[a]nt|uns[a]fe" problem_250_prime_lattice_mutation_lean_guard/workstreams/P250-W01-prime-lattice-mutation-lean-guard/p250_prime_lattice_mutation_guard.lean problem_236_cross_family_endpoint_schema_lean_core/workstreams/P236-W01-cross-family-endpoint-schema-lean-core/p236_endpoint_schema_core.lean`
  - Result: no matches; `rg` exit code 1 because the search found no proof
    placeholder or proof-escape tokens.

## Verification Summary

- P228 row coverage: 156 rows, 156 unique mutation ids, no blockers, no unknown
  labels, no required-field gaps, and no silent row drops detected.
- Label counts: 41 `aggregate_only`, 10 `endpoint_payload_deleted`, 4
  `nontrivial_gcd_endpoint`, 8 `rank_threshold_only`, 76
  `relation_scarcity_blocker`, 8 `replay_field_missing`, 3
  `replayable_relation_endpoint`, and 6 `unsupported_lattice_endpoint`.
- Forbidden labels: zero endpoint-permission promotions and zero
  factor-certificate promotions for all six forbidden labels.
- Positive controls: `nontrivial_gcd_endpoint` has 4/4 endpoint/factor
  promotions and `replayable_relation_endpoint` has 3/3 endpoint/factor
  promotions, recorded only as finite predecessor controls.
- P250 reconciliation: row count, unique-id count, required row fields, label
  counts, forbidden-promotion counters, positive-control counters, P228 source
  hashes, empty blockers, proof-placeholder scan, and theorem names all agree.
- P236 support check: report status is passed, accepted constructors match the
  expected five-constructor vocabulary, the
  `P229.nonunit_gcd_endpoint -> P236.nontrivial_gcd_endpoint` alias is present,
  denied buckets with accepted constructors are empty, unsupported-only public
  factor promotions are empty, and no row-level P228/P236 join was inferred.

## Claim Boundary

This result supports only a finite local reconciliation claim over the named
P228/P250/P236 artifacts. It does not assert factor discovery, relation
generation, dependency discovery, public-N factor recovery, Coppersmith,
lattice reduction, GNFS progress, asymptotic speed-up, GPU or remote-compute
relevance, paid API use, private credentials, bounty/leaderboard progress, or
practical RSA breakage.
