# Working Paper

## P751 Guard-Cutset Surface

The W01 artifact links each of the 30 P750 composite non-evidence closure
states to a concrete row-local guard cutset from the six P742 package-integrity
guards. Each CSV row records the P750 closure state, transition family path,
blocking guard cutset, P743 witness ids, and exact P744 omitted-guard subset
ids.

The checked claim is finite and artifact-local: every composed non-evidence
path in the P750 table is blocked by at least one explicit P742 guard cutset,
and the bridge records zero inferred identities, invented fields, predecessor
rows promoted as new factor evidence, solver/search execution, or unsupported
factor claims. The Lean surface `P679CompositeGuardCutset.lean` checks the
three theorem labels `composite_cutset_blocks_admission`,
`no_summary_metadata_cutset_identity`, and `no_cutset_factor_claim`.

This section does not claim certificate discovery, factor recovery, leakage
discovery, Coppersmith/lattice/GNFS progress, asymptotic speed-up, or practical
RSA breakage.
