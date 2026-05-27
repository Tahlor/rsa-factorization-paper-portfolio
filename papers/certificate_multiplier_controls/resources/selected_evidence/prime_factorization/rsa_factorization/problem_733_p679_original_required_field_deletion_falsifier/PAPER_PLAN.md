# Paper Plan

## Target Shape

Short negative-result section for the certificate_multiplier_controls lane: validator-backed original P679 rows are not transferable summaries. A non-specialist reader can see that deleting the source, identity, payload, provenance, or validator fact destroys certificate admissibility instead of producing an RSA factor claim.

## Core Claim

Checked W01 claim: over the 136 original accepted P679/P722 rows, deleting any
one of 14 required admission fields fails closed and produces zero admissible
mutated certificate-evidence rows.

## Baseline

P722 intact accepted-witness validator replay, P729 original accepted/denied
partition, P731 extension-only required-field deletion falsifier, and P732
combined original-plus-extension admission surface.

## Figure/Table/Theorem Plan

- Table: `original_required_field_mutation_rows.csv`, one row per original
  accepted row and deleted required field.
- Report: `report.json` with original_accepted_rows=136,
  required_fields_tested=14, generated_single_field_mutations=1904,
  mutation_acceptance_count=0, P011 validator acceptance after deletion=0, and
  all invented/inferred/promoted/search/unsupported-claim counters at zero.
- Lean skeleton: `P679OriginalDeletionFalsifier.lean` with representative
  deletion-implies-denial and no-inference theorem labels.

## Reviewer Risks

- Duplicate risk: W01 must be a mutation corpus over original accepted rows,
  not a restatement of P722/P729/P732 intact-row counters.
- Identity risk: missing fields must deny or block; no value may be
  reconstructed from row id, filename, graph edge, theorem label, schema label,
  row order, hash, aggregate count, or predecessor prose.
- Scope risk: no factor search, certificate discovery, Coppersmith/lattice/GNFS
  execution, remote/GPU work, or practical RSA-break claim.

## Next Thread To Tug

W01 is complete. The next action is manager closure or paper-lane integration;
no additional P733 worker route is authorized without a future graph-backed
nonduplicate row-local delta.
