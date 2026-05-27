# P078-W01 Result

## Summary

Completed. This workstream adds a standalone Lean recurrence bridge and an
exact CPU replay of the P055 close-prime square-method report.

The checked Lean theorem
`p078_recurrence_first_success_from_fermat_first_success` proves that, for
`D_k = (s + k) * (s + k) - N`, if `s` is an explicit ceil-square-root witness,
`A * A = N + B * B`, `s <= A`, and no smaller `a` in `[s, A)` has a Fermat
square-gap witness, then `D_(A-s)` is `B * B` and no earlier recurrence term is
a square. The file also includes
`p078_recurrence_first_success_from_p013_shape`, which packages the same direct
recurrence theorem from a P013-style first-success hypothesis shape. The direct
P078 theorem is the cleaner local boundary because it names the recurrence
being replayed by P055 instead of promoting a broader factor-pair statement.

The replay covers all five P055 deterministic close-prime toy-family rows and
reports zero mismatches against P055 `ceil_sqrt_N`, `fermat_offset`,
`recurrence_candidates`, `certificate_ok`, `recurrence_decision`, and
`strict_reduction_over_fermat` fields.

## Commands Run

```bash
lean problem_78_close_prime_square_method_first_success_lean_gate/workstreams/P078-W01-close-prime-first-success-lean-replay/close_prime_recurrence_first_success.lean
python3 problem_78_close_prime_square_method_first_success_lean_gate/workstreams/P078-W01-close-prime-first-success-lean-replay/replay_p055_close_prime_square_gate.py --write-json
rg -n "s[o]rry|adm[i]t|ax[i]om|uns[a]fe" problem_78_close_prime_square_method_first_success_lean_gate/workstreams/P078-W01-close-prime-first-success-lean-replay
python3 -m json.tool problem_78_close_prime_square_method_first_success_lean_gate/workstreams/P078-W01-close-prime-first-success-lean-replay/p055_replay_report.json >/dev/null
python3 -m json.tool problem_78_close_prime_square_method_first_success_lean_gate/artifacts/manifest.json >/dev/null
```

The `rg` command exited with status 1 because it found no matches.

## Pass/Fail Status

Passed:

- Lean checked the standalone recurrence bridge with `import Std` only.
- Placeholder scan found no forbidden proof/declaration tokens in the
  workstream.
- P055 replay row count: 5.
- P055 replay mismatch count: 0.
- Replay JSON validates with `python3 -m json.tool`.

## Replay Table

| family | first-square offset | recurrence candidates | mismatch count |
| --- | ---: | ---: | ---: |
| constant_half_gap | 0 | 1 | 0 |
| logarithmic_half_gap | 0 | 1 | 0 |
| power_of_two_half_gap | 8 | 9 | 0 |
| square_root_scale_toy_half_gap | 18 | 19 | 0 |
| fixed_bit_window_half_gap | 32 | 33 | 0 |

## Claim Boundary

This artifact supports only a finite recurrence bridge for the P055 toy-family
rows and the checked local Lean theorem under its explicit hypotheses. It does
not support practical RSA breakage, average-case behavior, public close-prime
detection, prime-distribution facts, leakage, GNFS relevance,
Coppersmith/lattice speed-up, GPU work, or remote-compute results.

## Paper Effect And Recommendation

The artifact reduces reviewer risk by turning the P055 recurrence description
into a checked first-success theorem and a zero-mismatch replay table. It adds a
P078-local recurrence bridge beyond the P013/P025 baselines because the checked
statement explicitly proves first success for `D_k`. It does not create a new
factorization method. A manager can close P078 as a completed narrow
formalization/finite-replay gate unless a paper-packaging turn is desired.
