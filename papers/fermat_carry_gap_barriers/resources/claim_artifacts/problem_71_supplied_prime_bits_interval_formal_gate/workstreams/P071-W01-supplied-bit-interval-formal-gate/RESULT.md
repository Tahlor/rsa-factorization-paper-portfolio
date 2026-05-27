# P071-W01 Result

Status: complete.

## Selected Rows

- High-bit `p` row: P038 `supplied_p_high_256_bits`.
- Low-bit `p` row: P043 `supplied_low_bits_p_univariate`.
- Mixed high/low same-prime `p` row: P038 `supplied_p_high_256_low_256_mixed_bits`.

P043 mixed rows are across-prime rows, so the same-prime mixed row was selected
from P038.

## Lean Gate

Lean file:
`problem_71_supplied_prime_bits_interval_formal_gate/workstreams/P071-W01-supplied-bit-interval-formal-gate/supplied_bit_interval_gate.lean`

Checked theorem names:

- `P071.highBits_from_suffix`
- `P071.lowBits_from_quotient`
- `P071.mixedBits_intro`

The checked predicates cover high-bit interval containment, low-bit
quotient/residue enumeration, and the mixed high/low predicate as the
intersection of those two conditions.

Formalization blocker: none for this compact gate.

## Replay

Replay script:
`problem_71_supplied_prime_bits_interval_formal_gate/workstreams/P071-W01-supplied-bit-interval-formal-gate/replay_supplied_bit_rows.py`

Replay report:
`problem_71_supplied_prime_bits_interval_formal_gate/workstreams/P071-W01-supplied-bit-interval-formal-gate/supplied_bit_replay_report.json`

Result: three selected rows, zero direct-baseline mismatches, zero missing-field
blockers.

For P038 rows, the source reports machine-readable unknown widths and prose
symbolic formulas rather than exact integer counts; the replay recomputes the
symbolic counts from the width fields and checks that the recorded formulas
contain the same `2^k` count. For the P043 low-bit row, the replay checks both
`count_bits = 16` and `exact_count = 65536`.

## Commands Run

```sh
lean problem_71_supplied_prime_bits_interval_formal_gate/workstreams/P071-W01-supplied-bit-interval-formal-gate/supplied_bit_interval_gate.lean
python3 problem_71_supplied_prime_bits_interval_formal_gate/workstreams/P071-W01-supplied-bit-interval-formal-gate/replay_supplied_bit_rows.py --write-json
rg -n "s[o]rry|adm[i]t|ax[i]om|uns[a]fe" problem_71_supplied_prime_bits_interval_formal_gate/workstreams/P071-W01-supplied-bit-interval-formal-gate
python3 -m json.tool problem_71_supplied_prime_bits_interval_formal_gate/workstreams/P071-W01-supplied-bit-interval-formal-gate/supplied_bit_replay_report.json >/dev/null
python3 -m json.tool problem_71_supplied_prime_bits_interval_formal_gate/artifacts/manifest.json >/dev/null
```

The `rg` scan returned no matches.

## Claim Boundary

This result supports only explicitly supplied prime-bit interval/residue
baselines for the three named finite audit rows, plus the listed checked Lean
theorem names. It does not support an RSA break, ordinary-RSA leakage,
public-`N`-only leakage, lattice/Coppersmith recovery, root recovery, practical
factorization, or asymptotic speed-up.

## Close Recommendation

Do not close P071 solely because W01 completed. The first formal gate is
checkable and not merely row-format copying, so the manager should decide
whether to extend this into row-instantiated theorem fixtures or paper-ready
appendix text.
