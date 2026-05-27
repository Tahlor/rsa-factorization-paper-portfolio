# P021-W02 Result: Carry-Prefix Growth Note

## Commands

- `python3 -m json.tool problem_21_global_carry_chain_consistency_barrier/workstreams/P021-W01-global-carry-branch-counter/results.json >/dev/null`
- `python3 - <<'PY' ... PY` to extract `live_states_by_column` and the first non-doubling column from W01 `results.json`

## Evidence Used

- `workstreams/P021-W01-global-carry-branch-counter/global_carry_branch_counter.py`
- `workstreams/P021-W01-global-carry-branch-counter/results.json`
- `workstreams/P021-W01-global-carry-branch-counter/RESULT.md`

The W01 traversal state is a labeled tuple `(p_prefix, q_prefix, carry)` and
uses only public `N`, equal balanced factor bit-length bounds, odd low bits,
top bits, and the schoolbook carry recurrence. The generated factors appear in
W01 only for sample construction and post-run singleton agreement checks.

## Recurrence Assumptions

Let the balanced RSA-style semiprime factors have equal bit length `m`, with
unknown bits `p_i, q_i` and public constraints `p_0 = q_0 = 1` and
`p_{m-1} = q_{m-1} = 1`. For column `k`, W01 checks the public schoolbook
equation

```text
S_k + c_k == N_k (mod 2)
c_{k+1} = floor((S_k + c_k) / 2)
S_k = sum p_i q_{k-i}
```

where the sum ranges over factor-bit indices in `[0, m-1]`. For
`1 <= k <= m-2`, the newly introduced bits occur only in the two terms
`p_k q_0 + p_0 q_k = p_k + q_k`; all other terms and `c_k` are already fixed
by the live prefix state. Therefore the parity check accepts exactly two of
the four assignments to `(p_k, q_k)`: either the two assignments with equal
parity or the two assignments with opposite parity. The resulting carry is the
integer carry dictated by the same public recurrence, so W01's prefix rule has
two successors per live state during these unconstrained early columns.
Those successor carries are nonnegative integer schoolbook carries produced by
the recurrence itself; W01 does not apply any additional future carry-range
pruning before the final carry check.

Column `0` is fixed by the odd-bit constraint and leaves one live state. At
column `m-1`, the balanced top-bit constraint fixes both new bits to `1`, so
the two-successor argument no longer applies. Later columns add no new low
factor bits and can only filter existing prefixes through the remaining carry
equations. This explains why the simple prefix-doubling pattern is expected to
stop no later than the top-bit column on exact small rows.

## W01 Live-State Check

| sample | m | complete | cutoff | doubling columns | first stop/cutoff |
|---|---:|---|---|---|---|
| bits24_sample0 | 12 | true | none | columns 0-10: `1,2,4,...,1024` | column 11 has 502 live states, below `2^11` because top bits are fixed |
| bits24_sample1 | 12 | true | none | columns 0-10: `1,2,4,...,1024` | column 11 has 548 live states, below `2^11` because top bits are fixed |
| bits32_sample0 | 16 | true | none | columns 0-14: `1,2,4,...,16384` | column 15 has 8280 live states, below `2^15` because top bits are fixed |
| bits32_sample1 | 16 | true | none | columns 0-14: `1,2,4,...,16384` | column 15 has 8196 live states, below `2^15` because top bits are fixed |
| bits40_sample0 | 20 | false | `live_state_cutoff>250000` | columns 0-18: `1,2,4,...,262144` | cutoff occurs at column 18 before top-bit column 19 |
| bits40_sample1 | 20 | false | `live_state_cutoff>250000` | columns 0-18: `1,2,4,...,262144` | cutoff occurs at column 18 before top-bit column 19 |
| bits48_sample0 | 24 | false | `live_state_cutoff>250000` | columns 0-18: `1,2,4,...,262144` | cutoff occurs at column 18, before top-bit column 23 |
| bits48_sample1 | 24 | false | `live_state_cutoff>250000` | columns 0-18: `1,2,4,...,262144` | cutoff occurs at column 18, before top-bit column 23 |

For the cutoff rows, W01 also records `branch_count = 524287`, matching the
cumulative accepted-transition lower bound `1 + 2 + ... + 2^18 = 2^19 - 1`,
and `forced_bit_fraction_nonpublic = 0.000` at the cutoff.

## Bounded Outcome

W02 records a branch-growth barrier for this carry-successor route. The public
schoolbook prefix recurrence itself explains the early doubling: before the
balanced top-bit column, each live prefix has two parity-compatible assignments
for the next factor-bit pair. The 24-bit and 32-bit exact W01 rows later filter
down to the two labeled factor leaves, but the 40-bit and 48-bit rows hit the
CPU-local live-state cutoff before the top-bit or later carry equations expose
any nonpublic singleton forcing.

This does not produce a public recurrence invariant worth a Lean-check follow-up
for stable factor-bit forcing. The supported decision is to close or deprecate
the global carry-chain successor route as a branch-growth barrier, unless a
future, separately scoped work order introduces a new public pruning invariant
not present in W01/W02.

## Claim Boundary

The claim is limited to the W01 labeled carry-prefix implementation, its
deterministic generated balanced semiprime samples at 24, 32, 40, and 48 total
bits, and the public recurrence argument above. It does not claim a practical
RSA break, a general factoring theorem, a SAT/SMT result, GNFS evidence, a
Coppersmith handoff, or a theorem for all possible global carry-propagation
rules.

## Paper Effect

This weakens the core carry-successor claim and adds a precise barrier note:
W01's small-size forcing does not survive the early branch-growth behavior in
the 40/48-bit cutoff rows. It reduces reviewer risk by explaining why the
positive 24/32-bit rows should not be promoted to a scaling claim.
