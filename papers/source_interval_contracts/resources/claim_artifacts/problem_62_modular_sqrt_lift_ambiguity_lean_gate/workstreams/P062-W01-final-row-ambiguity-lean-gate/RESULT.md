# P062-W01 Result

## Status

Pass. The P016-W02 final-row ambiguity certificate was replayed CPU-locally with
zero fixture mismatches, and the generated Lean file checked locally with no
forbidden proof placeholders.

## Commands Run

```bash
python3 problem_62_modular_sqrt_lift_ambiguity_lean_gate/workstreams/P062-W01-final-row-ambiguity-lean-gate/replay_emit_final_row_ambiguity.py --self-test
lean problem_62_modular_sqrt_lift_ambiguity_lean_gate/workstreams/P062-W01-final-row-ambiguity-lean-gate/final_row_public_predicate_witnesses.lean
rg -n "s[o]rry|adm[i]t|ax[i]om|uns[a]fe" problem_62_modular_sqrt_lift_ambiguity_lean_gate/workstreams/P062-W01-final-row-ambiguity-lean-gate
```

The `rg` command exited 1 because it found no matches.

## Replay Coverage

- Source: `problem_16_modular_square_root_lift_gate/workstreams/P016-W02-final-row-ambiguity-certificate/final_row_ambiguity_certificate.json`
- Rows replayed: 30
- Modulus families: `mixed_3^3_5^2`, `pow2_to_2^10`, `pow2_to_2^8`, `pow3_to_3^5`, `pow5_to_5^4`
- Sample grid: `(32,0)`, `(32,1)`, `(48,0)`, `(48,1)`, `(64,0)`, `(64,1)`
- Verification flags: every recorded per-row flag remained true
- Fixture mismatches: 0

The compact coverage table is `coverage_table.md`; the machine-readable replay
summary is `replay_summary.json`.

## Lean Artifact

`final_row_public_predicate_witnesses.lean` defines:

```lean
def IsSquareMod (M x : Nat) : Prop :=
  exists y : Nat, y < M /\ (y * y) % M = x % M

def PublicPredicate (N M r : Nat) : Prop :=
  IsSquareMod M ((r * r + M - (N % M)) % M)
```

This keeps the theorem core public: it uses `N`, `M`, residue values, and square
witnesses only. It does not import `p`, `q`, `a`, or `g`.

The smallest source row is checked by:

- `P062W01.row_00_pow2_to_2_pow_8_bits32_sample0_true_public_predicate`
- `P062W01.row_00_pow2_to_2_pow_8_bits32_sample0_witness_public_predicate`
- `P062W01.row_00_pow2_to_2_pow_8_bits32_sample0_public_predicate_nonunique`

The nonunique theorem has the requested public shape:

```lean
PublicPredicate 3803090353 256 57 /\
PublicPredicate 3803090353 256 31 /\
57 % 256 != 31 % 256
```

The generated file also checks theorem-shaped examples for all 30 P016-W02 rows:
one true-residue predicate theorem, one witness-residue predicate theorem, and
one public non-singleton theorem per row.

## Claim Boundary

Supported claims are finite and limited to named P016-W02 rows. This artifact
does not claim factor recovery, a practical RSA break, asymptotic speedup,
hidden leakage, interval leakage, Coppersmith applicability, GNFS relevance,
new modulus families, GPU results, or remote-compute results.

## Route Disposition

W01 achieves the scoped Lean gate. The P062 route should not widen into a new
search; a manager can either close this narrow artifact track as complete or use
the checked finite gate only for bounded paper-polish work.
