# P254-W01 Result: P219/P241 Independent Verifier

## Status

Pass. The workstream contains a rerunnable CPU-local verifier that parses the
saved P219/P241 JSON and CSV artifacts directly, without importing the P219 or
P241 worker scripts.

## Commands Run

```bash
python3 problem_254_multiplier_payload_source_independent_verifier/workstreams/P254-W01-p219-p241-independent-verifier/p254_p219_p241_independent_verifier.py --verify
python3 problem_254_multiplier_payload_source_independent_verifier/workstreams/P254-W01-p219-p241-independent-verifier/p254_p219_p241_independent_verifier.py --verify --update-manifest
```

Validation commands:

```bash
python3 -m json.tool problem_254_multiplier_payload_source_independent_verifier/workstreams/P254-W01-p219-p241-independent-verifier/p254_p219_p241_independent_verification_report.json >/dev/null
python3 -m json.tool problem_254_multiplier_payload_source_independent_verifier/artifacts/manifest.json >/dev/null
```

## Checked Paths

- `problem_219_multiplier_certificate_transfer_payload_mutation_suite/workstreams/P219-W01-p204-payload-source-mutation-suite/p219_payload_source_mutation_report.json`
- `problem_219_multiplier_certificate_transfer_payload_mutation_suite/workstreams/P219-W01-p204-payload-source-mutation-suite/p219_payload_source_mutation_table.csv`
- `problem_241_multiplier_payload_source_mutation_lean_guard/workstreams/P241-W01-multiplier-payload-source-lean-guard/p241_multiplier_payload_source_guard_report.json`
- `problem_241_multiplier_payload_source_mutation_lean_guard/workstreams/P241-W01-multiplier-payload-source-lean-guard/p241_multiplier_payload_source_mapping.csv`
- `problem_241_multiplier_payload_source_mutation_lean_guard/artifacts/manifest.json`

## Report/Table Agreement

P219 JSON and CSV agree on 160 stable mutation ids, eight mutation families
with 20 rows each, verdict counts, endpoint-promotion flags, and row payloads
after parsing the CSV JSON cells.

P241 report and mapping CSV agree on the P219 family counts, P241 evidence
counts, P241 permission counts, and retained endpoint support counts for the
P219 rows.

## Count Agreement

P219 recomputed counts:

| count | value |
| --- | ---: |
| mutation rows | 160 |
| CSV rows | 160 |
| mutation families | 8 families x 20 rows |
| expected/actual mismatches | 0 |
| endpoint promotions | 0 |
| transfer-only acceptances | 0 |
| source-policy-only acceptances | 0 |
| inherited P204 drift indicators | 0 |

P241 recomputed permission counts:

| permission | rows |
| --- | ---: |
| `deny_payload_or_certificate_missing` | 60 |
| `deny_source_policy_only` | 30 |
| `deny_transfer_source_only` | 40 |
| `deny_unsupported_multiplier_claim` | 30 |

P241 guard counters:

| guard | value |
| --- | ---: |
| `p219_rows_mapped` | 160 |
| `inherited_drift` | 0 |
| `unmapped_label_count` | 0 |
| `endpoint_promotions_without_retained_endpoint_support` | 0 |
| `unsupported_multiplier_claim_promotions` | 0 |

## Digest And Manifest Status

The verifier recomputed SHA256 digests for the four checked inputs and matched
every corresponding digest recorded in the P241 manifest. The P219 report and
table digests also match the P241 report input records. Problem 254
`artifacts/manifest.json` was updated and validates as JSON; its W01 entry
records input/output paths, commands, SHA256 digests, count summaries, guard
counters, digest comparison status, and manifest consistency status.

## Claim Boundary

The supported claim is limited to finite source-independent verification of
the named local P219/P241 multiplier payload/source bookkeeping artifacts. It
does not assert multiplier search, certificate discovery, relation generation,
factor recovery, public leakage, asymptotic speed-up, Coppersmith/lattice/GNFS
progress, GPU or remote compute relevance, paid API use, private credentials,
bounties, leaderboards, or practical RSA breakage.

## Paper Effect And Recommendation

This reduces reviewer circularity risk by making the P219/P241 agreement and
zero-promotion guard counters reproducible without predecessor worker code.
Recommendation: use as appendix or footnote evidence for the multiplier
payload/source control boundary.
