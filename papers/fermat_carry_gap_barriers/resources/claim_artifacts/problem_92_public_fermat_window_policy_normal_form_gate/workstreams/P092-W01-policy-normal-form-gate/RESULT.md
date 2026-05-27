# P092-W01 Result

## Summary

Completed. The workstream adds a deterministic CPU-local endpoint-policy
normal-form replay for Problem 92. It consumes the passed P090 report as the
fail-closed source baseline, normalizes all 25 P090 records into policy specs,
and adds 20 deterministic generated policy specs from the five stored baseline
rows.

The replay report records zero endpoint-source mismatches and zero public-only
strict-reduction flags. Supplied-window reductions are recorded as side
information, not public recovery from `N`; factor-seeded policies are rejected
from supported public claims.

## Commands Run

```bash
python3 problem_92_public_fermat_window_policy_normal_form_gate/workstreams/P092-W01-policy-normal-form-gate/policy_normal_form_gate.py --self-test
python3 -m json.tool problem_92_public_fermat_window_policy_normal_form_gate/workstreams/P092-W01-policy-normal-form-gate/policy_specs.json >/dev/null
python3 -m json.tool problem_92_public_fermat_window_policy_normal_form_gate/workstreams/P092-W01-policy-normal-form-gate/policy_normal_form_replay_report.json >/dev/null
lean problem_92_public_fermat_window_policy_normal_form_gate/workstreams/P092-W01-policy-normal-form-gate/policy_normal_form.lean
rg -n "s[o]rry|adm[i]t|ax[i]om|uns[a]fe" problem_92_public_fermat_window_policy_normal_form_gate/workstreams/P092-W01-policy-normal-form-gate
python3 problem_92_public_fermat_window_policy_normal_form_gate/workstreams/P092-W01-policy-normal-form-gate/policy_normal_form_gate.py --self-test --update-manifest
python3 -m json.tool problem_92_public_fermat_window_policy_normal_form_gate/artifacts/manifest.json >/dev/null
```

The `rg` scan emitted no matches; its nonzero shell status is the expected
no-match status.

## Pass/Fail Status

Passed.

| quantity | count |
| --- | ---: |
| P090 records replayed | 25 |
| P090 baseline rows | 5 |
| P090 controls | 20 |
| generated policy specs | 20 |
| total policy specs | 45 |
| endpoint-source mismatches | 0 |
| public strict-reduction flags | 0 |
| supplied strict-reduction flags | 6 |
| supplied public-recovery records | 0 |
| factor-seeded policies | 10 |
| factor-seeded rejected policies | 10 |
| factor-seeded supported public claims | 0 |

Total label counts:

| source class | count |
| --- | ---: |
| `factor_seeded` | 10 |
| `inclusive_fermat_equivalent` | 15 |
| `public_predeclared` | 10 |
| `supplied_gap_window` | 10 |

## Source-Label Definitions

- `public_predeclared`: endpoints use only `N`, public row metadata, and a
  predeclared endpoint rule. These policies record no strict reduction over
  inclusive Fermat.
- `inclusive_fermat_equivalent`: endpoints are the inclusive Fermat replay
  prefix through the first square. Candidate count equals inclusive Fermat
  accounting.
- `supplied_gap_window`: endpoints require an explicitly supplied
  gap/window/offset input. Narrower searches are side-information accounting,
  not public recovery from `N`.
- `factor_seeded`: endpoints require `p`, `q`, midpoint, or equivalent factor
  data. These policies are rejected from supported public claims.

## Lean Check

Lean file:
`workstreams/P092-W01-policy-normal-form-gate/policy_normal_form.lean`.

Checked theorem:
`inclusive_fermat_prefix_not_strict_reduction`.

The theorem is a local interval-count normal-form lemma: a window that is
exactly the inclusive Fermat prefix from candidate 0 through the first square
does not have a smaller candidate count than inclusive Fermat accounting. It
does not state or imply a factoring method.

## Manifest Status

`artifacts/manifest.json` was updated after `RESULT.md` existed. It records
the script, policy-spec JSON, compact report, Lean file, result note, command
lines, input paths, parameters, and SHA256 digests.

## Claim Boundary

The checked P092 claim is finite: all 25 P090 records and 20 deterministic
generated policy specs have explicit endpoint-source labels, zero
endpoint-source mismatches, and zero public-only strict-reduction flags.

This artifact does not support practical RSA breakage, a public close-prime
detector, average-case RSA behavior, asymptotic speed-up, GNFS tuning,
Coppersmith/lattice work, GPU workflows, remote accelerators, or validity
beyond the named finite records and generated policy specs.

## Paper Effect

This strengthens the paper route from a row-level P090 source-label gate into a
reusable endpoint-policy normal form with a checked finite replay table and a
small local Lean lemma. It reduces reviewer risk around hidden supplied
gap/window knowledge being counted as public recovery from `N`.

## Recommendation

Continue with manager review. A next order, if any, should package the normal
form into the working paper or test a newly specified public endpoint policy;
it should not broaden into benchmarking, factor databases, or accelerator
workflows.

