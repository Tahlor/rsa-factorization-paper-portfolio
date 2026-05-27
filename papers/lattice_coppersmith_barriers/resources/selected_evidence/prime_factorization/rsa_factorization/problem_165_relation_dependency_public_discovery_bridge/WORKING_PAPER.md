# Working Paper

## Relation Dependency Public-Discovery Bridge

P165-W01 adds a finite public-discovery permission layer over named P142 and
P144 predecessor rows. The checked replay maps all 61 P142 rows and all 67 P144
rows into a closed constructor vocabulary:

- 93 `aggregate_relation_only`
- 6 `replay_fields_missing`
- 4 `dependency_mask_supplied_only`
- 13 `endpoint_without_dependency_replay`
- 5 `factor_payload_present`
- 4 `replayable_dependency_endpoint`
- 3 `unsupported_discovered_relation_endpoint`
- 0 `source_drift_or_unknown`

The only public-discovery allowed rows are the four replayable dependency
endpoint rows that also carry retained replay evidence, accepted nontrivial
endpoint payload evidence, predecessor replayable-endpoint permission, and
zero inherited drift. All aggregate-only, replay-fields-missing,
supplied-mask-only, endpoint-without-replay, factor-payload-without-replay,
unsupported, and drift/unknown constructors are denied in the replay and by the
Std-only Lean constructor bridge.

This is finite evidence over named local artifacts only. It is not relation
discovery, dependency discovery, public-N factor recovery, lattice/CVP progress,
Coppersmith/GNFS progress, an asymptotic speed-up, or a practical RSA break.
