# Working Paper

## Metadata Projection Nonpromotion

P748-W01 provides a finite metadata-shortcut negative result for the
`certificate_multiplier_controls` lane. Over the fixed local
P742/P732/P745/P746/P747 artifacts, `metadata_projection_rows.csv` enumerates
238 metadata-only projection rows across 16 projection families and 64 collision
classes. The projections cover filenames, report paths, problem/work-order ids,
schema versions, artifact-kind labels, theorem labels, predecessor labels,
paper-lane context, and schema labels.

The checked report records zero package-integrity reconstructions, zero
metadata admissions as P679 factor-certificate evidence, zero row-identity
inference, zero invented fields, zero predecessor-row promotion, zero solver or
search execution, and zero unsupported factor claims. The Lean skeleton
`P679MetadataProjectionNonpromotion.lean` records these finite counters under
the theorem labels `metadata_projection_not_certificate`,
`theorem_label_not_row_identity`, and `no_metadata_projection_factor_claim`.

This is not a factorization result. It only says that artifact metadata and
theorem labels are reproducibility context, not substitutes for same-row source,
payload, row identity, admission, validator/source, and no-inference guards.
