# Status

Current State: deprecated as superseded before first worker launch. Manager
review on 2026-05-23T05:59:57Z found that P198 already covers the proposed
mask/provenance/payload audit.

Latest Evidence: P198-W01 replays 345 retained P184 rows against P165/P166/P184
with zero inherited drift, zero silent drops, and zero invented provenance rows.
Its Lean theorem `allowedPublicDiscoveryPayloadEndpointHasEvidence` requires
retained dependency/replay evidence, endpoint payload, accepted nontrivial
endpoint status, exact join provenance, predecessor endpoint permission,
public-discovery provenance, and drift-free status for every allowed
public-discovery payload endpoint. P198 also denies supplied masks,
aggregate-only rows, endpoint-payload-only rows, replayable-but-not-public
controls, unsupported endpoints, drifted rows, and missing-public-provenance
rows.

Decision: do not open a P223 solver order. The route is a duplicate of the
checked P198 bridge and should be archived so the scheduler can refill the
active slot from the researcher backlog.

Next Action: none for P223. Cite P198 if the paper needs this audit point.

Blocker: none recorded.
