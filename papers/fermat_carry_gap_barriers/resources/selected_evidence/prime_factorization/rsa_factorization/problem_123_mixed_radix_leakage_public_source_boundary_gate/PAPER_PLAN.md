# Paper Plan

## Target Shape

Section potential: a source-boundary note explaining that exact reconstruction from supplied digits is not the same as discovering those digits from the modulus.

## Core Claim

Checked W01 claim: retained mixed-radix, supplied p-bit, and mixed p-bit/phi
rows are finite source-boundary cases, not evidence that ordinary public RSA
moduli disclose independent Coppersmith hints.

## Baseline

P012 mixed-radix threshold and semantics rows, P020 source-independence classes,
P043 supplied-prime-bit boundary rows, P071 supplied-bit interval replay, and
P096 mixed p-bit/phi direct-intersection catalogue.

## Figure/Table/Theorem Plan

- Table: W01 verdict counts by origin report and source family.
- Table: W01 rows classified as supplied residue, supplied bit interval,
  phi-intersection side information, independent explicit channel, or rejected
  public-handoff.
- Short proof note after W01: a source-defined candidate intersection is not a
  public-N leakage theorem.

## Reviewer Risks

- Overclaim risk: supplied residues, supplied p bits, and supplied phi intervals
  must not be described as discovered from `N`.
- Join risk: rows that cannot be mapped to stable source fields must be reported
  as fail-closed blockers, not silently dropped.
- Scope risk: no LLL/BKZ, Coppersmith recovery theorem, GNFS relevance, or
  practical RSA-break claim follows from this gate.

## Manager Disposition

W01 is enough for a source-boundary paper section. No P123 W02 is opened:
the checked verdict table already establishes the finite rejection rule at this
problem's claim boundary, and a broader proof-note package should be handled by
a later synthesis track if needed.
