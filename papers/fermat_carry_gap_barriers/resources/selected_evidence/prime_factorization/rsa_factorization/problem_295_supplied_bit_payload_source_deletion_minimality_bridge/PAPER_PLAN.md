# Paper Plan

## Target Shape

Appendix potential: supplied-bit payload-source deletion minimality. A non-specialist abstract can say supplied prime-bit labels are not RSA factor evidence unless the explicit endpoint payload survives, and a Lean skeleton checks the finite mutation cases.

## Core Claim

W01 verified the finite P235/P249/P270 supplied-bit row set against a Std-only
deletion-minimality bridge in which source-only supplied-bit or mixed-radix
metadata and endpoint-payload-deleted rows are denied unless retained endpoint
payload or singleton direct-divisibility evidence remains.

## Baseline

Baselines are P235's 51-row mutation suite, P249's closed endpoint guard and
Lean theorem surface, and P270's independent reconciliation table.

## Figure/Table/Theorem Plan

- Table: one row per P270 mutation id, with P235 label, P249 mapped
  constructors, retained endpoint evidence status, bridge constructor(s), and
  denial/support verdict.
- Theorem block: Std-only Lean constructors and denial lemmas for
  `supplied_bits_only`, `mixed_radix_source_only`, `endpoint_payload_deleted`,
  and `unsupported_supplied_bit_endpoint`, plus retained endpoint positive
  controls.
- Appendix note: finite claim boundary and explicit exclusion of factor search,
  hidden leakage discovery, Coppersmith/lattice/GNFS progress, and practical
  RSA-break claims.

## Reviewer Risks

- Minimality wording risk: the bridge must say source-only or deleted payload
  evidence is insufficient for endpoint support, not that supplied bits can
  never support factoring when an endpoint payload is retained.
- Row-mapping risk: all 51 P270 rows must be conserved exactly; public,
  independent-denied, unsupported, supplied-source, mixed-radix, payload-deleted,
  and retained-control rows need explicit fail-closed handling.
- Novelty risk: if W01 finds that P249 or P270 already proves the exact
  deletion-minimality theorem, record a duplicate/supersession basis instead of
  promoting a new P295 claim.

## Next Thread To Tug

P295 is closed as appendix/footnote material. If this evidence is reused, fold
it into a broader supplied-bit barrier section alongside P235/P249/P270 rather
than opening another solver work order here.

## Closure Decision

The W01 artifact met the finite success metric: all 51 P270 rows are represented
exactly once, the verifier reports `deny=50` and `support=1`, the guard counters
record zero row drift and zero unmapped labels, and the Std-only Lean bridge
checks the deletion-minimality theorem surface. The recommendation is
appendix/footnote use, with no standalone RSA-break or factor-recovery claim.
