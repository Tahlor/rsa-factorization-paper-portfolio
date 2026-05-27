# P074-W01 Result

## Status

Complete. The workstream contains a standalone Lean gate, deterministic replay
script, replay JSON, and this result note.

## Selected Rows

| row id | source | disposition |
| --- | --- | --- |
| `p030_replay_valid_lambda_cofactor_65` | P045 replay of P030 `valid_lambda_cofactor_65` | accepted |
| `generated_001_small_divisor_candidate` | P045 generated finite divisor candidate | rejected with `discriminant_not_square` |

## Lean Artifact

File:
`problem_74_lambda_cofactor_divisor_set_formal_gate/workstreams/P074-W01-lambda-cofactor-divisor-set-formal-gate/LambdaCofactorGate.lean`

Checked theorem/example names:

- `P074.valid_lambda_cofactor_65_arithmetic_gate`
- `P074.valid_lambda_cofactor_65_accepts`
- `P074.generated_001_small_divisor_candidate_arithmetic_gate`
- `P074.generated_001_small_divisor_candidate_finite_divisor_gate`
- `P074.generated_001_small_divisor_candidate_rejected_discriminant`
- `P074.generated_001_small_divisor_candidate_square_check_fails`

The Lean gate is certificate-shaped over explicitly supplied natural-number
fields: `N`, supplied `lambda`, candidate cofactor, candidate phi, candidate
sum, discriminant, finite square check, parity checks, half definitions, and
product side condition. It does not infer `lambda`, candidate cofactor, `p`, or
`q` from public `N`.

## Replay Artifact

Files:

- `replay_lambda_cofactor_gate.py`
- `replay_report.json`

The replay parses P045 `catalogue.json`, extracts exactly the two selected
rows, recomputes candidate phi, candidate sum, discriminant, square/parity/
product checks where source fields permit comparison, and compares observed
outcome/reason fields with the catalogue.

Replay summary:

- rows: 2
- mismatches: 0
- missing source-field blockers: 0

## Commands Run

```sh
lean problem_74_lambda_cofactor_divisor_set_formal_gate/workstreams/P074-W01-lambda-cofactor-divisor-set-formal-gate/LambdaCofactorGate.lean
python3 problem_74_lambda_cofactor_divisor_set_formal_gate/workstreams/P074-W01-lambda-cofactor-divisor-set-formal-gate/replay_lambda_cofactor_gate.py --self-test
rg -n "s[o]rry|adm[i]t|ax[i]om|uns[a]fe" problem_74_lambda_cofactor_divisor_set_formal_gate/workstreams/P074-W01-lambda-cofactor-divisor-set-formal-gate
python3 -m json.tool problem_74_lambda_cofactor_divisor_set_formal_gate/workstreams/P074-W01-lambda-cofactor-divisor-set-formal-gate/replay_report.json >/dev/null
```

The `rg` placeholder scan exited with status 1 because it found zero matches.

## Claim Boundary

This supports only finite toy-row evidence for explicitly supplied
`lambda(N)` plus explicit candidate-cofactor records. It does not support
public-`N` factor recovery, bare-`lambda(N)` recovery, private-key recovery,
practical RSA breakage, large-`N` behavior, Coppersmith/lattice speed-up, GNFS
claims, or asymptotic claims.

## Paper Effect

W01 strengthens the core finite-gate claim: the accepted P030-style supplied
cofactor row and a rejected P045 finite divisor-candidate row are now covered
by a local Lean gate and a zero-mismatch CPU replay. P074 should continue only
if the next manager wants to turn this bounded gate into a tighter manuscript
section or a more reusable theorem; it should not broaden into bare-lambda
recovery.
