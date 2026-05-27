# P034-W01 Result

Completed: 2026-05-22T06:18:00Z

## Artifact

- `factor_pair_offset_transfer.lean`
- `replay_p017_multiplier_offsets.py`
- `p017_multiplier_offset_replay.json`

## Commands

```bash
lean problem_34_multiplier_fermat_offset_transfer_barrier/workstreams/P034-W01-factor-pair-offset-transfer/factor_pair_offset_transfer.lean
rg -n "s[o]rry|adm[i]t|ax[i]om|uns[a]fe" problem_34_multiplier_fermat_offset_transfer_barrier/workstreams/P034-W01-factor-pair-offset-transfer
python3 problem_34_multiplier_fermat_offset_transfer_barrier/workstreams/P034-W01-factor-pair-offset-transfer/replay_p017_multiplier_offsets.py --write-json
python3 -m json.tool problem_34_multiplier_fermat_offset_transfer_barrier/workstreams/P034-W01-factor-pair-offset-transfer/p017_multiplier_offset_replay.json >/dev/null
python3 -m json.tool problem_34_multiplier_fermat_offset_transfer_barrier/artifacts/manifest.json >/dev/null
```

## Lean Certificate

The Lean file checks locally with Lean 4.29.1 and passes the placeholder-token
regex gate. It proves these bounded theorem names:

- `factor_pair_midpoint_square_gap`: an explicit same-parity factor pair of
  `T`, encoded by `T = u*v`, `v = u + 2*B`, and midpoint `A = u+B`, gives the
  Fermat square row `A*A = T + B*B`.
- `supplied_pair_midpoint_after_ceil_sqrt`: for a ceil-square-root witness
  `s`, the supplied pair midpoint satisfies `s <= A`.
- `supplied_pair_offset_square_gap`: when `s <= A`, the pair is seen at scan
  offset `A - s`.
- `first_success_from_no_earlier_square`: with an explicit
  `NoEarlierFermatSquare T s A` premise, `A - s` is the first Fermat success
  offset for that supplied factor-pair row.
- `square_gap_induces_factor_pair`: every square-gap row with `b <= a`
  induces the factorization `(a-b)*(a+b)=T`.

The first-success boundary is therefore checked in the explicit-no-earlier-row
form, not as a quantified minimum over all same-parity factor pairs.

## P017 Replay

The replay script reads
`problem_17_public_multiplier_near_square_bias_barrier/artifacts/public_near_square_multiplier_results.json`
and recomputes only the 240 retained P017 multiplier rows. It does not rerun
or broaden the public multiplier search.

Summary from `p017_multiplier_offset_replay.json`:

| metric | value |
| --- | ---: |
| retained rows replayed | 240 |
| square-found rows | 51 |
| `kN == 2 mod 4` skipped rows | 70 |
| gcd-recovery rows | 51 |
| near-square score mismatches | 0 |
| first-offset mismatches | 0 |
| gcd-branch mismatches | 0 |
| mod-4 disposition mismatches | 0 |
| pair-explanation mismatches | 0 |
| first mismatch | none |

For each square-found row, the JSON records a compact factor-pair explanation:
`u = a-b`, `v = a+b`, midpoint `A`, half-gap `B`, the offset
`A - ceil_sqrt(kN)`, the identity `A*A - kN = B*B`, and the two gcd branches
against `N`. For each skipped `kN == 2 mod 4` row, the replay verifies the
mod-4 obstruction that a difference of two squares is never congruent to `2`
modulo `4`.

## Claim Boundary

This result supports only an exact supplied-target Fermat offset transfer
boundary and a zero-mismatch replay of the existing P017 retained rows. It does
not claim that useful public multipliers are easy to find, does not claim an
asymptotic speed-up, and does not claim any practical RSA break.

## Paper Effect

W01 strengthens the paper route by turning the P017 negative multiplier rows
into a reusable checked boundary: Fermat on supplied `kN` is controlled by the
first same-parity factor-pair midpoint that yields a square row and by whether
the gcd branches recover a nontrivial factor of `N`. The useful content is
adjacent to P025 and P028 but not only a restatement: P025 gives a balanced-gap
lower bound and P028 transfers supplied square congruences, while this W01
artifact ties supplied multiplier rows to exact factor-pair scan offsets.

Recommended manager action: close P034 as a reusable bounded barrier once the
paper files are packaged around these checked theorem names and replay counts;
do not open a new multiplier-search order from this result.
