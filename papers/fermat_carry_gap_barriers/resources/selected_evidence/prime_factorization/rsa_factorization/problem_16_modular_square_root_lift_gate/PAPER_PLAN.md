# Paper Plan

## Target Shape

A precise barrier note showing when modular square-root lifting adds no semiprime-specific information beyond fixed residue density.

## Core Claim

P016-W01 supports a bounded empirical claim: for its generated 32/48/64-bit
RSA-style semiprime grid and five named nested modulus families, the public
predicate

```text
a^2 - N is a square modulo M
```

retained the true midpoint residue but left final-level ambiguity witnesses and
did not meet the 10x beyond-fixed-density branch-collapse gate. The current
paper route is therefore a finite ambiguity/density barrier, unless a later
manager creates a proof-skeleton order from the recorded rows.

## Baseline

- P002 fixed-predicate square-gap result: fixed predicates on `a mod M` give
  exact complete-period density and bounded endpoint effects, not a factoring
  shortcut.
- P007 source-gate result: public low-bit compatibility alone does not provide
  independent odd-modulus gap information.
- Direct P016 baseline: for each named modulus `M`, compute the allowed set
  `{r mod M : r^2 - N is a quadratic residue mod M}` and compare lift-tree
  counts to the density `#allowed / M`.

## Figure/Table/Theorem Plan

- Table: bit size, sample id, `N mod M`, modulus family and level, allowed
  residue count, density, parent-child branch histogram, true branch retained,
  ambiguity witness count, and any branch-collapse flag.
- Figure: observed surviving residues by lift level versus the fixed-predicate
  density prediction.
- Optional theorem target after W01: a finite compatibility/ambiguity lemma for
  the tested modulus family, stated only after the enumerator identifies the
  exact law.

## Reviewer Risks

- Risk: the lift tree is just a verbose representation of the P002 fixed
  predicate. Mitigation: require explicit density comparison and closure if no
  independent branch-collapse rule appears.
- Risk: true-branch retention is mistaken for factor recovery. Mitigation:
  require ambiguity witnesses and forbid any practical RSA-break claim without
  a named factorization or theorem.
- Risk: power-of-two and odd-prime-power behavior are conflated. Mitigation:
  report them as separate named modulus families and use CRT products only as
  recorded comparison rows.

## W02 Finite Certificate

`P016-W02-final-row-ambiguity-certificate` completed the finite certificate
thread. It independently recomputed square residues for the 30 W01 final-level
rows and verified that each row has both the true Fermat midpoint residue and a
distinct ambiguity witness satisfying the public predicate modulo the recorded
final `M`.

This sharpens the theorem target to a finite non-uniqueness statement over the
six generated W01 semiprimes and five final named moduli. It does not add a
factor-recovery, asymptotic, leakage, Coppersmith, GNFS, GPU, or remote-compute
claim.

## Closure

Manager review 2026-05-21T22:51:25Z closes P016 as a bounded fixed-density
ambiguity barrier. The finite theorem target remains available for future
formalization, but no new solver order is opened because W01/W02 already
resolve the declared route and optional Lean encoding would not add a new
RSA-factorization mechanism.

The finite theorem target is:

```text
For each generated W01 semiprime sample and each final named modulus M,
there are at least two distinct residues r mod M satisfying that r^2 - N is
a square modulo M, one of which is the true Fermat midpoint residue.
```

This is a finite barrier statement only. It should not introduce new modulus
search, interval leakage, Coppersmith accounting, or practical RSA-break
claims.
