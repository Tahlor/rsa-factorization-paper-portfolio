# Paper Plan

## Target Shape

A compact negative table for supplied sum residues, showing induced discriminant congruences still leave large direct CRT candidate sets.

## Core Claim

Supported by W01 finite evidence: in the stored P058 explicit `p+q mod M`
catalogue, a CPU-local replay covers all 165 rows over 11 moduli with zero
row-level recomputation mismatches, and the grouped lower-bound table records
zero rows beating direct CRT by the P058 metric. The claim is finite to the
P058/P015 fixture rows and explicit side information.

## Baseline

Primary baseline: P058-W01 finite catalogue over 15 P015 fixture semiprimes and
11 moduli, including direct CRT p-interval enumeration for each
`sum_mod_m` row.

Secondary baselines: P026 explicit discriminant-residue ambiguity lower bound
and P012 `sum_mod_m` CRT semantics.

## Figure/Table/Theorem Plan

Completed W01 table:

- Rows grouped by modulus, with row count, distinct induced `D mod M` classes,
  minimum/median/maximum discriminant candidate count, direct CRT p-candidate
  count range, capped discriminant-audit rows, congruence mismatches, and
  positive rows by the P058 metric.
- A highlighted large-modulus panel for `M in {105, 256, 1155}` in
  `workstreams/P064-W01-sum-residue-discriminant-lower-bound-table/RESULT.md`.
- A row-level recomputation-mismatch summary comparing formula-derived values
  with the stored P058 JSON, with zero mismatch rows and fields.

No theorem follow-up is open. Manager closure 2026-05-22T09:05:59Z found that
W01 already supplies the needed finite table, and a theorem task would add no
evidence beyond the identity `D = (p+q)^2 - 4N` plus recorded finite
candidate-count accounting.

## Reviewer Risks

- Risk: this is a repackaging of P058 rather than a distinct artifact. Mitigate
  by requiring row-level recomputation, grouped lower-bound summaries, and a
  paper-usable verdict table.
- Risk: claims could be misread as public-`N` leakage. Keep all statements
  tied to explicitly supplied `p+q mod M` side information.
- Risk: lower-bound language could overstate finite fixture data. State exact
  row counts, moduli, and candidate-count formulas.

## Next Thread To Tug

Use the W01 grouped table directly as the finite barrier section. Do not
broaden into new leakage rows, a positive transfer search, or a theorem task
that only repackages the already checked identity.
