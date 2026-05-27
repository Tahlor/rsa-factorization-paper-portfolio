# Status

Current State: closed as goal achieved on 2026-05-23T21:40:32Z. W01 produced
the deterministic CPU-local coverage audit joining P216 mutation labels, P236
P216 buckets, P247 endpoint-dictionary rows, and the P272 source-union guard
vocabulary.

Latest Manager Review: 2026-05-23T21:32:27Z initial review. The manager opened
`P290-W01-source-union-coverage-matrix` as the first and only current worker
order. The order is CPU-local and asks for a coverage matrix, not new factors,
new certificates, relation generation, arithmetic search, or Lean checking.

Evidence Baseline:

- P216 W01 has 42 deterministic mutation rows with verdict counts 3
  `public_discovery`, 3 `rejected_endpoint_payload_missing`, 6
  `rejected_private_seeded_only`, 27 `rejected_schema_invalid`, and 3
  `rejected_unsupported_public_claim`.
- P247 W01 has 48 dictionary rows representing 8,005 source rows; 9 rows allow
  retained positive endpoint evidence and 39 deny retained positive endpoint
  evidence.
- P236 W01 has P216 constructor buckets `P236-W01:bucket:0144` through
  `P236-W01:bucket:0148` for the factor-certificate mutation controls.
- P272 W01 has 47 source-union records: 42 P216/P246 row records and five
  P216/P236 bucket records, with 4 allowed and 43 denied guard verdicts and
  zero unmapped certificate labels in its own replay.

Latest Worker Result: `P290-W01-source-union-coverage-matrix` passed. The
workstream contains a standard-library verifier, compact JSON report, compact
CSV matrix, manifest update, and `RESULT.md`. The report records 47 P272
source-union records, 42 P216 mutation-label mappings, five P236 bucket
mappings, and 48 classified P247 dictionary rows. All required success counters
are zero: unmapped P216 labels, unmapped P236 buckets, unmapped P247
certificate/source-union-relevant labels, unsupported public-discovery
promotions, P272 accepted-or-denied gaps, P272 verdict mismatches, invented
source paths, invented joins, and source digest mismatches.

Claim State: `P290-W01-C1` is checked and bounded to the finite retained local
P216/P236/P247/P272 coverage audit.

Publication Triage: closed with stop category `goal_achieved`, recommendation
`appendix_or_footnote`, evidence kind `empirical_evaluation`.

Latest Manager Decision: close P290 as goal achieved. W01 met the declared
finite coverage-matrix success metric, and a follow-up polishing task would be
manuscript packaging rather than a distinct claim-bounded RSA-factorization
solver route.

Open Work Order: none. The W01 work order is marked complete.

Next Action: none inside P290. Let the scheduler/researcher backlog refill the
active slot. Reopen only if a future manager identifies a distinct
RSA-specific proof or replay gap beyond prose packaging and keeps it CPU-local
or explicitly Lean-checkable.

Blocker: none. The route is closed because the finite artifact is complete.
