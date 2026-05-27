# P054-W01 Result

## Artifact

Created a pure-Python exact-integer generator/checker and compact JSON
catalogue:

- `approx_phi_interval_catalogue.py`
- `approx_phi_interval_catalogue.json`

The generated catalogue contains 135 supplied approximate-`phi(N)` interval
rows from 15 deterministic balanced RSA-style semiprime samples: three samples
each at bit sizes 32, 48, 64, 80, and 96 with seed `20260522`.  Each sample was
run at radii `E in {0,1,2,4,8,16,32,64,128}` around `phi_exact`.

The catalogue also imports four P030 exact supplied-`phi` controls.  These rows
are labeled `p030_exact_supplied_phi_control` and
`control_only_not_approx_speedup_row`; they are not counted as approximate
interval speed-up evidence.

## Commands

```bash
python3 problem_54_approx_phi_interval_direct_baseline_gate/workstreams/P054-W01-approx-phi-interval-baseline-catalogue/approx_phi_interval_catalogue.py --self-test
python3 problem_54_approx_phi_interval_direct_baseline_gate/workstreams/P054-W01-approx-phi-interval-baseline-catalogue/approx_phi_interval_catalogue.py --update-manifest
python3 -m json.tool problem_54_approx_phi_interval_direct_baseline_gate/workstreams/P054-W01-approx-phi-interval-baseline-catalogue/approx_phi_interval_catalogue.json >/dev/null
python3 -m json.tool problem_54_approx_phi_interval_direct_baseline_gate/artifacts/manifest.json >/dev/null
```

## Pass/Fail Criteria

Pass criteria from the work order are met in the checked JSON:

- 135 generated approximate-`phi` interval rows, exceeding the 120-row minimum.
- 4 exact P030 controls, clearly marked as controls.
- 0 interval-arithmetic mismatches.
- 0 direct enumeration caps.
- Every generated row contains the true `phi` and true factor in the induced
  intervals.
- Accepted discriminant-square factor candidates agree with divisibility-checked
  direct `p` candidates on every generated row.

## 10x Gate

The predeclared metric implemented by the artifact is:

```text
direct_p_candidate_space_size >= 10 * discriminant_candidate_count
```

Four finite generated rows clear this metric, all in one 96-bit sample family:

| family | sample id | E | direct p candidates | discriminant candidates | ratio |
| --- | ---: | ---: | ---: | ---: | ---: |
| `bits_96_radius_16` | 1 | 16 | 331 | 33 | 10.030303030303031 |
| `bits_96_radius_32` | 1 | 32 | 661 | 65 | 10.169230769230769 |
| `bits_96_radius_64` | 1 | 64 | 1323 | 129 | 10.255813953488373 |
| `bits_96_radius_128` | 1 | 128 | 2645 | 257 | 10.29182879377432 |

No other generated row clears the 10x gate.

## Claim Boundary

This result is limited to explicitly supplied approximate-`phi(N)` intervals on
finite CPU-local generated rows.  It does not claim that public `N` leaks
`phi(N)`, approximate `phi(N)`, `p+q`, or factors.  It does not support a
practical RSA break, private-key recovery, Coppersmith/lattice result,
side-channel claim, GNFS claim, GPU result, or remote-compute result.

## Paper Effect

W01 adds a finite baseline table and reduces reviewer risk around the direct
enumeration comparison.  Because named finite row families clear the 10x count
gate with zero mismatches, P054 should continue only with one narrower
certificate/proof-note order that formalizes the supplied-interval accounting
and the exact relationship between `phi` intervals, `s` intervals,
discriminant-square checks, and direct `p` interval enumeration.  W01 does not
justify a follow-up solver order.
