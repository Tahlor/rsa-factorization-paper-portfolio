# Working Paper

This draft remains claim-sparse until W01 produces checked P272 evidence.

## Working Abstract

Prior local artifacts distinguish public factor-certificate evidence from
private controls, deleted endpoint payloads, invalid mutations, unsupported
certificate claims, and schema-denied rows. P272 asks whether that boundary can
be stated as a reusable Std-only Lean source-union guard over the finite
P216/P232/P246/P262 mutation corpus. The intended result is a guardrail for
future RSA factor-certificate claims, not a new way to factor semiprimes.

## Current Evidence

P246 reports 42 row-level mutation records and five bucket-level source-union
records, with 3 positive local controls and 39 denied rows. P262 independently
re-parsed P216, P232, and P246, found zero reconciliation mismatches, and
checked the existing P232 Lean mutation guard.

P272 W01 adds a finite replay and Std-only Lean guard over the P246/P262
source-union evidence. The replay maps all 42 row-level records plus five
bucket-level schema records into the closed P272 constructor vocabulary with
zero silent drops, unmapped labels, invented joins, unsupported endpoint
promotions, schema-supported denied records, or guard-verdict mismatches. The
Lean file proves named denial theorems for the six negative constructors and
positive theorem coverage for `positive_local_control` and
`retained_endpoint_payload`.
