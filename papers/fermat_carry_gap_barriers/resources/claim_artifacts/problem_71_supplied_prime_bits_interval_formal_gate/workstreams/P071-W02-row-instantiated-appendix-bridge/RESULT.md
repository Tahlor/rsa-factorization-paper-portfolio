# P071-W02 Result

Status: complete.

## Artifact

W02 creates a row-instantiated appendix bridge for the three selected W01
supplied-prime-bit rows:

- Lean fixture file:
  `problem_71_supplied_prime_bits_interval_formal_gate/workstreams/P071-W02-row-instantiated-appendix-bridge/row_instantiated_appendix_bridge.lean`
- Appendix table:
  `problem_71_supplied_prime_bits_interval_formal_gate/workstreams/P071-W02-row-instantiated-appendix-bridge/appendix_bridge_table.md`

## Checked Lean Fixtures

The Lean file is standalone and restates the compact W01 predicates locally.
It checks these W02 theorem names:

- `P071.W02.P038_supplied_p_high_256_bits_fixture`
- `P071.W02.P043_supplied_low_bits_p_univariate_fixture`
- `P071.W02.P043_supplied_low_bits_p_univariate_direct_count`
- `P071.W02.P038_supplied_p_high_256_low_256_mixed_bits_fixture`

The P038 high-bit fixture uses total width 1024, high width 256, and suffix
width 768. The P043 low-bit fixture uses low width 16 and checks the recorded
exact count `65536 = 2^16`. The P038 mixed fixture uses total width 1024, high
width 256, low width 256, and middle width 512, and records the same-prime
high/low evidence as an intersection predicate.

## Commands Run

```sh
lean problem_71_supplied_prime_bits_interval_formal_gate/workstreams/P071-W02-row-instantiated-appendix-bridge/row_instantiated_appendix_bridge.lean
rg -n "s[o]rry|adm[i]t|ax[i]om|uns[a]fe" problem_71_supplied_prime_bits_interval_formal_gate/workstreams/P071-W02-row-instantiated-appendix-bridge
python3 -m json.tool problem_71_supplied_prime_bits_interval_formal_gate/workstreams/P071-W01-supplied-bit-interval-formal-gate/supplied_bit_replay_report.json >/dev/null
python3 -m json.tool problem_71_supplied_prime_bits_interval_formal_gate/artifacts/manifest.json >/dev/null
```

The Lean check passed. The placeholder scan returned no matches. The W01 replay
JSON and updated manifest both parse as JSON.

## Claim Boundary

W02 supports only row-width instantiated symbolic fixtures and a compact
appendix table for the three W01-selected supplied-bit audit rows. The P038
rows remain symbolic over the supplied high/low bit values because the source
reports retain width fields and formulas but not concrete supplied values or
exact integer baseline counts. No public-`N`-only leakage, Coppersmith
recovery, lattice success, root recovery, practical factorization, or
asymptotic speed-up is claimed.

## Close Recommendation

P071 can close after W02 as a bounded formal appendix gate: W01 supplied the
generic checked gate and replay, and W02 supplies row-width checked fixtures
plus the paper-facing appendix table. Any stronger result would require a new
work order with a new theorem target; this artifact does not motivate lattice
or Coppersmith experiments.
