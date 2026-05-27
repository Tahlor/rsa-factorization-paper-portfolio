# Working Paper

## Extended Abstract

Relation-dependency certificates should be treated as endpoint evidence only
when replay fields and endpoint payload remain exactly joined, or when an
equivalent accepted endpoint constructor is retained. P248-W01 packages the
finite predecessor boundary from P110/P198/P234/P236 into a deterministic
replay checker and a compact Std-only Lean guard.

The checked W01 artifact validates P234's 7,672 mutation rows, preserving 959
rows in each of the eight closed mutation families. It records 36 accepted
retained replay/payload endpoint rows across the retained replay and payload
families, and zero accepted dependency endpoints for replay-field missing,
payload-join missing, dependency-mask-only, public-discovery-only,
endpoint-payload-only, unsupported dependency-claim, malformed, or drift rows.

The Lean guard states the proof-facing boundary: `ReplayPayloadGuardSupported`
holds only when the row is drift-free and retains endpoint payload evidence, or
when an accepted P236 endpoint constructor remains. The theorem set includes
support lemmas for retained endpoint payload and accepted P236 endpoint
constructors, and denial lemmas for replay deletion, payload deletion,
dependency-mask-only, public-discovery-only, endpoint-payload-only, unsupported
dependency-claim, and malformed/drift rows.

Claim boundary: this is finite replay/proof hygiene over named local artifacts.
It is not relation generation, dependency solving, factor recovery, asymptotic
speed-up, accelerator relevance, paid API use, private credential use, bounty
work, leaderboard work, or a practical RSA break.
