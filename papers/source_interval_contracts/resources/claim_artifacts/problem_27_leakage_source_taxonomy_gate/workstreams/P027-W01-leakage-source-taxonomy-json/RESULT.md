# P027-W01 Result

## Work Order

`P027-W01-leakage-source-taxonomy-json`

## Artifact

- Checker: `leakage_source_taxonomy.py`
- Report: `leakage_source_taxonomy_report.json`
- Note: `TAXONOMY_NOTE.md`

The checker emits a compact JSON report with the required row schema:
`name`, `origin_problem`, `source_model`, `declared_public_symbols`,
`declared_external_sources`, `rsa_semiprime_relevance`, `taxonomy_class`,
`recommended_baseline`, `stop_rule`, `evidence_paths`, `expected_class`,
`observed_class`, `matches_expected`, and `claim_boundary`.

## Result

The default run classifies 40 named templates with zero mismatches. It includes
all 23 P020-W01 source-independence rows, plus P001 no-leak/public-rewrite
rows, P010 exact and truncated symmetric leak rows, P012 mixed-radix residue
rows, and P019 reciprocal/quotient interval rows.

Class counts in the report:

- `crt_direct_enumeration`: 3
- `declared_independent_source`: 5
- `direct_interval_enumeration`: 10
- `exact_factor_certificate`: 8
- `explicit_leak_system`: 1
- `overlapping_or_redundant_leak`: 6
- `public_product_rewrite`: 7

## Verification

Commands run:

```bash
python3 problem_27_leakage_source_taxonomy_gate/workstreams/P027-W01-leakage-source-taxonomy-json/leakage_source_taxonomy.py --self-test
python3 problem_27_leakage_source_taxonomy_gate/workstreams/P027-W01-leakage-source-taxonomy-json/leakage_source_taxonomy.py --update-manifest
python3 -m json.tool problem_27_leakage_source_taxonomy_gate/workstreams/P027-W01-leakage-source-taxonomy-json/leakage_source_taxonomy_report.json >/dev/null
python3 -m json.tool problem_27_leakage_source_taxonomy_gate/artifacts/manifest.json >/dev/null
```

The self-test checked that public product rewrites are rejected, exact
symmetric leaks are certificates rather than public information, reciprocal and
quotient leaks route to direct interval enumeration, mixed-radix residues route
to CRT/direct enumeration unless explicitly declared independent, redundant
low-bit/gap overlaps are not independent sources, all rows have evidence paths,
recommended baselines, stop rules, and claim boundaries, and the mismatch count
is zero.

## Claim Boundary

This result supports taxonomy and baseline selection only. It does not support
a new factoring algorithm, lattice success, Coppersmith recovery theorem,
ordinary-RSA leakage claim, asymptotic speedup, or practical RSA break.

## Paper Effect

W01 reduces reviewer risk around manual leakage-source triage and supplies the
taxonomy table source for a methods appendix. The recommended next step is one
narrow writeup/claim-ledger follow-up that integrates the JSON table into
`WORKING_PAPER.md`; no new verifier is needed for W01 unless the manager wants
a schema-only regression check.
