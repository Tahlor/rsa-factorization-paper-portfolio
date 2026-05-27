# Paper Plan

## Target Shape

Appendix potential: a three-question Coppersmith intake checklist: source, support shape, and actual root witness.

## Core Claim

Across the named inherited Coppersmith rows and fixtures, source provenance,
support-shape accounting, direct-baseline dominance, witness payload presence,
and endpoint-certificate presence can be classified by a deterministic finite
contract without claiming lattice success or root recovery. P121-W01 covered 82
rows and found zero witness-payload fields, zero endpoint-certificate fields,
and zero source/support-only rows marked witness-ready.

## Baseline

P020 source-independence labels; P024 source audit rows; P043 supplied-prime-bit
boundary rows; P057 monomial/support and direct-baseline rows; P079 support
replay; P085 readiness verdicts; P097 fixture controls.

## Figure/Table/Theorem Plan

Table: row-level witness-contract verdicts with source, support, formal coverage,
direct-baseline, witness-payload, and endpoint-certificate columns.

Figure: small flow diagram for the three-question intake gate: source, support
shape, and actual root witness.

No theorem is planned for P121. Lean is out of scope unless a later, separate
problem creates an explicit proof-check work order.

## Reviewer Risks

- A source-only or support-only row could be mistaken for a Coppersmith success;
  W01 must fail closed unless actual witness payload and endpoint certificate
  fields are explicit.
- Existing reports use different row vocabularies; W01 must record unmatched
  retained rows instead of inventing provenance.
- Positive controls must remain controls and must not be promoted as ordinary
  public-N leakage or practical RSA breaks.

## Next Thread To Tug

None inside P121. The result is paper-facing appendix material unless a new
upstream artifact supplies explicit witness-payload or endpoint-certificate
fields.
