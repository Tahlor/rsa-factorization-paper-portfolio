# Paper Plan

## Target Shape

A formal appendix boundary for supplied-prime-bit Coppersmith intake: supplied bit predicates first reduce to exact direct p-interval baselines.

## Core Claim

Supported at W01 scope: Lean 4 checks compact predicates showing that supplied
high bits give a half-open high-prefix interval and supplied low bits give a
quotient/residue enumeration predicate. The W01 replay covers three named
finite supplied-bit rows with zero direct-baseline mismatches against the
machine-readable width/count fields and recorded symbolic formulas.

## Baseline

Source/accounting baselines:

- P038-W01 supplied-prime-bit boundary audit: 14-row finite table, zero
  mismatch count, 10 nonpublic supplied-bit rows, no baseline-beating
  follow-up target.
- P043-W01 supplied-prime-bit boundary audit: 12-row finite table, zero
  expected-boundary mismatches, seven supplied-bit rows, five public-rewrite
  controls rejected before lattice work.
- P042-W01 supplied-prime-bit boundary audit: 14-row toy semiprime table with
  zero expected-boundary mismatches and direct baselines for all nonpublic rows.
- P024/P020 source classifiers for public-N rewrite rejection and redundant
  low-bit overlap handling.

## Figure/Table/Theorem Plan

- Theorem target: `p` satisfying supplied high bits lies in the corresponding
  half-open/high-prefix interval, represented as an inclusive integer range for
  enumeration.
- Theorem target: `p` satisfying supplied low bits lies in an arithmetic
  progression modulo `2^k`, with direct enumeration over the quotient variable.
- Theorem target: supplied high plus low bits intersect the high-prefix
  interval with the low-bit residue class, giving a middle-block enumeration
  baseline.
- Table: three-row replay selecting one high-bit, one low-bit, and one mixed
  row from P038/P043, with row name, source fields, direct baseline count, and
  interval/residue mismatch count.

W01 checked theorem names:

- `P071.highBits_from_suffix`
- `P071.lowBits_from_quotient`
- `P071.mixedBits_intro`

W01 replay table source:
`workstreams/P071-W01-supplied-bit-interval-formal-gate/supplied_bit_replay_report.json`.

Completed W02 bridge:

- Row-instantiated Lean fixtures for the selected P038 high-bit row, P043
  low-bit row, and P038 same-prime mixed row, using concrete width parameters
  and symbolic supplied bit values where source reports do not retain values.
- Compact appendix table tying each selected row to its source report, direct
  baseline count formula/exact count, checked theorem fixture, and boundary
  limitation.

W02 checked theorem names:

- `P071.W02.P038_supplied_p_high_256_bits_fixture`
- `P071.W02.P043_supplied_low_bits_p_univariate_fixture`
- `P071.W02.P043_supplied_low_bits_p_univariate_direct_count`
- `P071.W02.P038_supplied_p_high_256_low_256_mixed_bits_fixture`

W02 appendix table source:
`workstreams/P071-W02-row-instantiated-appendix-bridge/appendix_bridge_table.md`.

## Reviewer Risks

- Do not present supplied prime bits as ordinary RSA public information.
- Do not infer LLL/BKZ feasibility, root recovery, Coppersmith success, or
  practical factorization from interval predicates.
- Keep public-N rewrite controls out of supplied-bit interval theorems unless
  they are rejected controls.
- If a row only records prose formulas without enough machine-readable bit
  fields, record that as a formalization blocker instead of inventing hidden
  values.

## Next Thread To Tug

Closed by manager review 2026-05-22T10:02:47Z. The bounded appendix gate is
supported by W01 and W02; stronger claims would require a distinct theorem
target and are not supported by the current artifacts.
