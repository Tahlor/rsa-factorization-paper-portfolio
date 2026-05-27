# Paper Plan

## Target Shape

A methods note distinguishing supplied-bit RSA Coppersmith examples from public-N algebraic rewrites, with direct baselines for each source model.

## Core Claim

Supported W01 claim: a finite audit separates supplied prime-bit Coppersmith
examples from public-N rewrites by requiring each row to name its source
boundary, direct enumeration baseline, decision, and evidence path before any
small-root interpretation.

## Baseline

P020 source-independence normal form, P024 Coppersmith template source audit,
P027 leakage taxonomy, and direct enumeration over the supplied prime-bit
candidate class for each nonpublic source.

## Figure/Table/Theorem Plan

- Table 1: W01 supplied top-bit, bottom-bit, mixed-bit, redundant, and
  public-rewrite templates with source class, polynomial shape, root bounds,
  direct enumeration count, and decision.
- Appendix note: public-rewrite rows inherit P020/P024 rejection witnesses and
  are not independent small-root inputs.

## Reviewer Risks

- Confusing supplied prime bits with ordinary public RSA information.
- Overclaiming source accounting as Coppersmith success or as a practical RSA
  break.
- Counting redundant low-bit information from both primes as independent when
  public `N` and one low-bit residue already determine the other residue modulo
  the same power of two.

## Next Thread To Tug

None inside P042. The route is closed as a supplied-bit boundary note. Future
work should enter only as a distinct RSA-specific supplied-bit source boundary
or proof obligation not already covered by P042-W01 and P020/P024/P027.
