# Paper Plan

## Target Shape

A certificate appendix boundary for square-congruence relation matrices:
supplied dependencies factor only after mask validity and optional minimality
are checked separately.

## Core Claim

W01-supported target claim: for named finite RSA-style square-relation fixtures,
supplied dependency-mask validity and supplied prefix minimality are separate
certificate obligations. The P036/P014 `32-0` mask `[6, 8]` and the P036/P018
`32:0:uniform_residue_blake2b` mask `[0, 14, 23, 32]` pass the W01 finite gate;
a deterministic toy mask is valid but rejected as nonminimal. A minimal mask may
then be passed to the P061 finite-list aggregate square-congruence kernel and
the P011 gcd endpoint, but W01 itself only checks the finite supplied fixtures.

## Baseline

P036 W01 supplies finite rank-threshold rows and first-dependency masks. P036
W02 packages the bounded appendix and closes the rank-threshold route. P061
supplies the checked finite-list dependency kernel for supplied rows but does
not check minimality. P011 supplies the proof-carrying gcd endpoint.

## Figure/Table/Theorem Plan

- Table: selected P036 masks, expected minimality result, replay result, and
  certificate branch. W01 supplies the first rows for this table.
- Theorem/predicate: finite supplied-mask prefix minimality over supplied
  parity-vector candidate lists. W01 checks `supplied_mask_minimality.lean`.
- Appendix note: boundary separating relation-stream threshold crossing,
  supplied-mask validity, optional minimality, and nontrivial gcd endpoint.

## Reviewer Risks

- Minimality is not a factoring speed-up. It is only certificate hygiene for
  supplied finite masks.
- A Lean predicate without a concrete replay fixture is not enough for the
  intended appendix claim; W01 pairs the predicate with named fixture replay.
- W01's Lean predicate checks supplied finite candidate lists. A broader theorem
  over indexed relation rows would require a future narrow bridge.

## Final Disposition

W02 connects the W01 finite minimality gate to the P061/P011 appendix boundary
as prose plus a compact table. The checked Lean bridge states only a narrow
composition lemma: minimality is a supplied side condition that may accompany,
but does not replace, a P061-style aggregate square-congruence certificate and
P011-style gcd endpoint. Manager review 2026-05-22T09:52:16Z closed P073 as a
completed bounded appendix route; any future work should be a distinct
RSA-specific candidate, not an expansion of this supplied-mask claim boundary.
