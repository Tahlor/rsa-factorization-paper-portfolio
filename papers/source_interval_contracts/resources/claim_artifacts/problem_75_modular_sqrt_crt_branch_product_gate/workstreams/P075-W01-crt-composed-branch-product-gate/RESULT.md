# P075-W01 Result

## Status

Pass. The CPU replay reports zero mismatches against the selected P016/P062
source rows, and Lean checks a finite product-modulus nonunique
public-predicate theorem for `N = 3803090353` and product modulus `62208`.

## Commands Run

```sh
python3 problem_75_modular_sqrt_crt_branch_product_gate/workstreams/P075-W01-crt-composed-branch-product-gate/replay_crt_composed_branch_product_gate.py --self-test
lean problem_75_modular_sqrt_crt_branch_product_gate/workstreams/P075-W01-crt-composed-branch-product-gate/crt_composed_branch_product_gate.lean
rg -n "s[o]rry|adm[i]t|ax[i]om|uns[a]fe" problem_75_modular_sqrt_crt_branch_product_gate/workstreams/P075-W01-crt-composed-branch-product-gate
python3 -m json.tool problem_75_modular_sqrt_crt_branch_product_gate/workstreams/P075-W01-crt-composed-branch-product-gate/crt_composed_branch_product_replay.json >/dev/null
```

The `rg` placeholder scan exited with status 1 because it found no placeholder
matches.

## Source Replay

The replay script searched the P016 certificate by `source_row_index` and
checked P062 row references against the P062 coverage table, replay summary,
and Lean theorem text.

Mismatch count: `0`.

Selected rows checked:

| label | P016 source row | P062 row | M | true r | witness r | true square | witness square |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: |
| row_a | 7 | `row_00_pow2_to_2_pow_8_bits32_sample0` | 256 | 57 | 31 | 0 | 16 |
| row_b | 22 | `row_02_pow3_to_3_pow_5_bits32_sample0` | 243 | 31 | 4 | 90 | 117 |

## Product-Modulus Gate

The composed predicate is the P062-style finite public predicate:

`PublicPredicate N M r := IsSquareMod M ((r * r + M - (N % M)) % M)`.

CRT branch residues modulo `62208`:

| branch | residue | mod 256 | mod 243 | public square residue | square-root witness |
| --- | ---: | ---: | ---: | ---: | ---: |
| true_true | 61753 | 57 | 31 | 16128 | 624 |
| true_witness | 13369 | 57 | 4 | 2304 | 48 |
| witness_true | 31 | 31 | 31 | 58896 | 348 |
| witness_witness | 13855 | 31 | 4 | 45072 | 924 |

All four branch residues are distinct modulo `62208`, and all four satisfy
`PublicPredicate 3803090353 62208 r` in the CPU replay.

## Lean

Lean file:
`problem_75_modular_sqrt_crt_branch_product_gate/workstreams/P075-W01-crt-composed-branch-product-gate/crt_composed_branch_product_gate.lean`.

Checked theorem names:

- `P075W01.true_true_public_predicate`
- `P075W01.true_witness_public_predicate`
- `P075W01.witness_true_public_predicate`
- `P075W01.witness_witness_public_predicate`
- `P075W01.branch_product_public_predicate_nonunique`
- `P075W01.all_four_branch_residues_distinct_mod`

The Lean file and workstream contain no placeholder matches under the required
scan.

## Claim Boundary

This work verifies only the named finite public modular-square-root
compatibility rows and the CRT product modulus `62208`. It does not support
factor recovery, hidden leakage, practical RSA breakage, asymptotic speed-up,
or validity beyond these source rows.

## Recommendation

Continue P075. The first artifact supports a narrow finite theorem-shaped CRT
composition claim; the next manager turn can decide whether to generalize the
CRT composition lemma or keep the note as a finite barrier artifact.
