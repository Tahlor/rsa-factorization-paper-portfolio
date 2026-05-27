# P036-W01 Result

## Status

Pass. The workstream contains a deterministic CPU-local replay script, JSON
report, and this result note.

## Commands Run

```bash
python3 problem_36_relation_matrix_rank_threshold_gate/workstreams/P036-W01-relation-rank-threshold-replay/relation_rank_threshold_replay.py --self-test
python3 problem_36_relation_matrix_rank_threshold_gate/workstreams/P036-W01-relation-rank-threshold-replay/relation_rank_threshold_replay.py
python3 -m json.tool problem_36_relation_matrix_rank_threshold_gate/workstreams/P036-W01-relation-rank-threshold-replay/relation_rank_threshold_report.json >/dev/null
```

After this note was written, the replay was rerun with `--update-manifest` so
`artifacts/manifest.json` records the script, report, and result digests.

## Artifact

- Script: `relation_rank_threshold_replay.py`
- Report: `relation_rank_threshold_report.json`

The replay copies only the narrow deterministic helper logic needed from the
cited P014 and P018 workstreams. It does not change those source workstreams and
does not run a larger sweep than the cited source budgets.

## Checked Rows

| source | row | dimension | relations scanned | final rank | first dependency index | first source index | dependency size | certificate status |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| P014-W02/W04 CFRAC | `32-0` | 26 | 22836 | 11 | 8 | 31 | 2 | nontrivial gcd certificate |
| P018-W01/W02 public candidate | `32:0:uniform_residue_blake2b` | 56 | 235 | 54 | 32 | 2269 | 4 | square-congruent but gcd-trivial |
| P018-W01/W02 public candidate | `56:0:fermat_midpoint_offsets` | 56 | 11 | 11 | null | null | null | no dependency threshold |

For the P014 `32-0` row, the first dependency independently verifies
`x^2 == y^2 (mod N)`, `1 < gcd < N`, and
`47609 * 50129 == 2386591561`.

For the P018 32-bit public row, the first dependency independently verifies the
square congruence but both gcd branches are trivial. This is a threshold
crossing without a nontrivial certificate.

For the P018 56-bit public row, the selected source-budget replay scans 11
relations and ends with rank 11, so no dependency threshold is reached.

## Claim Boundaries

This artifact supports only finite, named toy-row rank-threshold statements and
the one checked P014 nontrivial certificate row. It does not support practical
RSA breakage, a new relation generator, asymptotic speed-up, GNFS or lattice
performance, or arbitrary finite-list Lean generality.

## Paper Impact

W01 adds the first table-sized evidence for the planned finite relation-matrix
appendix. P036 should proceed to paper packaging only as a bounded note about
rank-threshold gating and certificate separation; it should not close on W01
alone because the artifact is a finite empirical table rather than a full paper
draft.
