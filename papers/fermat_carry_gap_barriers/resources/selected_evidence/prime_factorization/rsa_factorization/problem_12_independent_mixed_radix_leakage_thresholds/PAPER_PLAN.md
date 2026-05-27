# Paper Plan

## Target Shape

A compact threshold catalogue for when independent mixed-radix RSA leakage
becomes useful, and when it is merely factor-equivalent precision in disguise.

## Core Claim

P012-W01 supports a bounded negative threshold claim: in the tested CPU-local
grid, explicitly supplied `gap_mod_m` and `sum_mod_m` residues plus `p mod 2^k`
did not produce any row whose accounting-only Coppersmith proxy beat direct
enumeration by the predeclared at-least-10x gate.

P012-W02 sharpens this into a checked proof-semantics barrier for the W01 grid:
the tested residue sources reduce to finite CRT candidate classes for `p`, and
the W02 verifier reproduced all W01 row counts with zero mismatches.

## Baseline

P001/P007 establish that public `N` plus low bits of `p` does not itself create
an independent odd-modulus source for the gap. P010 establishes that exact
symmetric leaks for fixed `N` are factor-equivalent and truncations create
candidate search spaces unless a sharper mechanism is identified.

## Figure/Table/Theorem Plan

- Table 1: per-bit-size threshold rows for `p mod 2^k` combined with odd-modulus
  source type, including candidate-space size, cap lower bound, direct tests,
  recovered status, and factor-equivalent control classification.
- Table 2: comparison against direct enumeration and Coppersmith accounting
  proxy; only rows beating direct enumeration by at least 10x should trigger a
  follow-up shift-synthesis order.
- Lemma/proof-note slot: exact semantics of each independent residue source,
  completed by `P012-W02-mixed-radix-residue-semantics-barrier`.

## Reviewer Risks

- The source may collapse to `p mod lcm(2^k,m)` or to another direct
  factor-equivalent precision measure; P012-W01 includes an explicit control to
  expose this.
- Small CPU samples may overstate threshold behavior; conclusions remain
  bounded to the tested grid unless a later proof order is opened.
- Coppersmith proxy accounting is not a completed lattice attack and must not be
  described as one.

## Next Thread To Tug

P012 is closed. Use W01/W02 as the bounded barrier result: explicit tested
mixed-radix leaks reduce to finite CRT candidate classes in the W01 grid, and
no row passed the predeclared Coppersmith follow-up gate. Do not open follow-up
work from P012 unless a new problem proposes a distinct RSA-specific leakage
mechanism with its own success metric.
