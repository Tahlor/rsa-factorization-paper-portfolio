# P054-W02 Result

## Artifact

Created a CPU-local exact-integer supplied-interval accounting proof note and
checker:

- `SUPPLIED_INTERVAL_ACCOUNTING_PROOF_NOTE.md`
- `supplied_interval_accounting_checker.py`
- `supplied_interval_accounting_audit.json`

The checker audits the W01 JSON row format for the exact map from a supplied
closed `phi` interval `[phi_min, phi_max]` to the closed interval
`[N - phi_max + 1, N - phi_min + 1]` for `s = p + q`, then compares accepted
discriminant-square candidates with fully enumerated, divisibility-checked
direct `p` candidates.

## Commands

```bash
python3 problem_54_approx_phi_interval_direct_baseline_gate/workstreams/P054-W02-supplied-interval-accounting-proof-note/supplied_interval_accounting_checker.py --audit-w01 --write-audit
python3 problem_54_approx_phi_interval_direct_baseline_gate/workstreams/P054-W02-supplied-interval-accounting-proof-note/supplied_interval_accounting_checker.py --update-manifest
python3 -m json.tool problem_54_approx_phi_interval_direct_baseline_gate/workstreams/P054-W02-supplied-interval-accounting-proof-note/supplied_interval_accounting_audit.json >/dev/null
python3 -m json.tool problem_54_approx_phi_interval_direct_baseline_gate/artifacts/manifest.json >/dev/null
```

## Pass/Fail Criteria

Pass criteria from the work order are met:

- The workstream contains this `RESULT.md`, a proof note, a deterministic
  exact-integer checker, and a compact audit JSON.
- The checker reports that the supplied-interval accounting equivalence holds
  for all 135 W01 generated approximate-`phi` rows.
- The four P030 exact supplied-`phi` rows are labeled controls and remain
  excluded from approximate-interval speed-up evidence.
- No W01 generated row or P030 control row violates a checked theorem
  hypothesis; no mismatch was added to `DEAD_END_LEDGER.md`.

## Audit Summary

| Row class | Rows | Violating rows | Result |
| --- | ---: | ---: | --- |
| Generated approximate-`phi` rows | 135 | 0 | Holds |
| P030 exact supplied-`phi` controls | 4 | 0 | Holds as controls |

The W01 finite 10x count-gate rows remain:

| Row id | Direct `p` candidate space | Discriminant candidates | Ratio |
| --- | ---: | ---: | ---: |
| `bits_96_radius_16/sample_1/radius_16` | 331 | 33 | 10.030303030303031 |
| `bits_96_radius_32/sample_1/radius_32` | 661 | 65 | 10.169230769230769 |
| `bits_96_radius_64/sample_1/radius_64` | 1323 | 129 | 10.255813953488373 |
| `bits_96_radius_128/sample_1/radius_128` | 2645 | 257 | 10.29182879377432 |

## Claim Boundary

This result is limited to exact integer accounting for explicitly supplied
`phi(N)` intervals on the W01 row format. It does not claim ordinary public
`N` leakage, practical RSA breakage, private-key recovery,
Coppersmith/lattice speed-up, side-channel acquisition, GNFS progress, GPU
result, remote-compute result, or solver progress.

## Paper Effect

W02 strengthens the paper state by adding a theorem/proof-note artifact and a
machine-checkable row audit for the W01 supplied-interval accounting. It
supports a bounded exact integer accounting lemma and keeps the finite W01 10x
rows framed as candidate-space counts, not attacks.
