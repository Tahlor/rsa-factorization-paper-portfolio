# Paper Plan

## Target Shape

Appendix or short section for certificate_multiplier_controls: a non-specialist reader can see that certificate evidence is closed under the documented fail-closed controls. The result rules out a plausible reviewer shortcut where individually denied transformations are chained until a row appears admissible; it is a composed-transition barrier, not an RSA break.

## Core Claim

Checked W01 claim: finite compositions of the completed P733/P735-P749 P679
non-evidence transformations, as represented by the P750 transition-closure
artifact, create zero admissible P679/P011 factor-certificate states without
row-local package-integrity guards required by P742/P732.

## Baseline

P733 required-field deletion; P735 denied-source splice; P736 accepted-source
swap; P737 accepted-payload swap; P738 denied-payload splice; P739 denied
full-package graft; P740 accepted full-package graft identity; P741 two-donor
mixed-package graft; P742 package-integrity iff theorem; P743 guard
irredundancy; P744 guard subset lattice; P745 digest alias; P746 aggregate-count
signature; P747 pairwise summary reconstruction; P748 metadata projection; P749
metadata-augmented summary reconstruction.

## Figure/Table/Theorem Plan

- Table: `composite_non_evidence_closure_rows.csv`, one row per reachable
  composed non-evidence state/path family with guard reconstruction, admission,
  inference, invented-field, and solver/search counters.
- Report: `report.json` with parsed input counts, transition-family counts,
  closure/path counts, zero-admission counters, and fail-closed blockers.
- Theorem skeleton: `P679CompositeNonEvidenceClosure.lean` with
  `composite_non_evidence_not_certificate`,
  `summary_metadata_closure_not_row_identity`, and
  `no_composite_factor_claim`.

## Reviewer Risks

- High duplicate pressure: W01 must not reprint P733/P735-P749 one-step tables
  as a new result.
- Identity risk: row identity, source, payload, validator/source, and
  no-inference guards may not be inferred from graph adjacency, theorem labels,
  filenames, hashes, row order, aggregate counts, metadata, or paper-lane
  context.
- Scope risk: no certificate discovery, factor search, Coppersmith/lattice/GNFS
  execution, remote/GPU work, or practical RSA-break prose.

## Next Thread To Tug

W01 is complete. The next action is manager consolidation or closure under the
assigned `certificate_multiplier_controls` paper lane; do not open W02 unless a
future graph refresh records a new nonduplicate row-local artifact gap beyond
composite non-evidence closure.
