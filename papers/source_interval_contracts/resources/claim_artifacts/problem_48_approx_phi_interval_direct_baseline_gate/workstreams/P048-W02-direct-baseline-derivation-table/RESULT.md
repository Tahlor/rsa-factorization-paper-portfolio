# P048-W02 Direct Baseline Derivation Table Result

## Artifact

This workstream replays the W01 direct factor-interval baseline from W01 row
fields and writes a compact reviewer-facing table for the rows marked
`beats_direct_10x`.

- Replay script: `replay_direct_baseline_table.py`
- Compact table: `direct_baseline_10x_table.json`
- Derivation note: `DIRECT_BASELINE_NOTE.md`
- Work order: `P048-W02-direct-baseline-derivation-table`

## Commands

```bash
python3 problem_48_approx_phi_interval_direct_baseline_gate/workstreams/P048-W02-direct-baseline-derivation-table/replay_direct_baseline_table.py
python3 -m json.tool problem_48_approx_phi_interval_direct_baseline_gate/workstreams/P048-W02-direct-baseline-derivation-table/direct_baseline_10x_table.json >/dev/null
python3 -m json.tool problem_48_approx_phi_interval_direct_baseline_gate/artifacts/manifest.json >/dev/null
```

All commands passed on this CPU-only host.

## Replay Check

The replay loads W01's
`workstreams/P048-W01-approx-phi-interval-catalogue/approx_phi_interval_catalogue.json`
and recomputes, for every W01 row, the direct factor interval from `N`,
`s_low`, and `s_high`. It then recomputes direct candidate-space size and
the W01 `beats_direct_10x` verdict.

Result:

| field | value |
| --- | ---: |
| W01 rows replayed | 122 |
| first mismatch | none |
| mismatch count | 0 |
| compact 10x rows | 25 |

The 25 compact-table rows occur only in `generated_b32_s1`,
`generated_b32_s2`, `generated_b64_s1`, and `generated_b64_s2`. One compact
row has `direct_cap_exceeded = true`, matching W01's cap-status field.

## Claim Boundary

W02 supports only this checked statement: W01's recorded direct interval,
direct candidate-space size, and 10x verdict are reproducible from the W01
row fields for all 122 explicitly supplied approximate-`phi(N)` interval
records, and the compact table is exactly the W01 `beats_direct_10x = true`
subset.

This is finite supplied-side-information accounting. It does not claim
ordinary public-`N` leakage, side-channel acquisition, Coppersmith/lattice
speed-up, GNFS relevance, GPU or remote-compute evidence, private credential
use, private-key recovery, or a practical RSA break.

## Paper Effect

W02 adds the derivation and table planned after W01. It reduces the reviewer
risk that the discriminant-square rows were compared against an unclear direct
baseline, because the baseline interval is now derived explicitly and replayed
against every W01 row.
