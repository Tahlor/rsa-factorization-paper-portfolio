# Paper Plan

## Target Shape

Superseded by P198. The section-worthy dependency-certificate
provenance/payload audit should cite P198's checked replay and Lean bridge
rather than opening a duplicate P223 artifact.

## Core Claim

No independent P223 claim. P198 already states the finite claim: public-discovery
payload permission over retained P165/P166/P184 rows requires endpoint payload,
public-discovery provenance, retained dependency/replay evidence, exact join
provenance, predecessor endpoint permission, accepted nontrivial endpoint
status, and zero drift.

## Baseline

- P198-W01: 345 retained P184 rows, 1 allowed public-discovery payload endpoint,
  344 denied rows, zero inherited drift, zero silent drops, zero invented
  provenance rows.
- P198 Lean: denial theorems for supplied masks, aggregate-only dependencies,
  endpoint-payload-missing rows, endpoint-payload-only rows,
  replayable-but-not-public rows, unsupported endpoints, drift/unknown rows, and
  aggregate-only public-discovery rows; allowed theorem requires all evidence
  bits including public-discovery provenance.

## Figure/Table/Theorem Plan

Do not add a P223 table or theorem. Reuse P198's constructor table, replay
report, and Lean theorem names in any paper draft.

## Reviewer Risks

- Duplicate-risk: P223 would restate P198 instead of adding evidence.
- Overclaim risk: the underlying result is finite certificate hygiene, not
  relation generation, dependency discovery, factor recovery, or a practical
  RSA break.

## Next Thread To Tug

None for P223. If additional paper packaging is needed, handle it in the P198
paper integration path rather than as a new solver work order here.
