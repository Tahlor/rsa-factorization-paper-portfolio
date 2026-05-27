# Working Paper

## Short Note: Fixed-Predicate Barriers for Square-Gap Residue Filters

### Motivation

Fermat-style factorization searches for a square gap
`a^2 - N = b^2`. For balanced RSA-style semiprimes, the true gap is usually too
far from `ceil(sqrt(N))` for naive Fermat search to be practical. Cheap residue
filters are therefore tempting, but a filter that is only a fixed predicate of
`a mod M` can at most thin the scan by its allowed-residue density, apart from
endpoint effects.

The question addressed here is deliberately narrow: do fixed residue predicates
for Fermat square-gap search provide structure beyond their one-period modular
density on the tested semiprime scans, and can that limitation be stated in a
checkable way?

### Setup

Let `N` be an RSA-style odd semiprime. Fermat search tests consecutive
candidate integers

```text
a = ceil(sqrt(N)), ceil(sqrt(N)) + 1, ...
```

until it finds `a^2 - N = b^2`. The fixed quadratic-residue filter studied in
P002-W01 keeps a candidate when `a^2 - N` is a quadratic residue modulo a
positive modulus `M`. Once `N` and `M` are fixed, this decision is determined
only by `a mod M`.

The manuscript claim is limited to filters of this fixed-predicate form. It
does not cover adaptive predicates, predicates using interval position or
history, Coppersmith-side constraints, or non-residue square-gap mechanisms.

### Theorem and Proposition Sequence

**Proposition 1: fixed-filter soundness.** For any positive natural modulus
`M`, if a candidate is a true Fermat candidate satisfying `a^2 - N = b^2`,
then the fixed quadratic-residue predicate keeps `a`, witnessed by `b`.

Supporting artifact:

- `workstreams/P002-W02-square-gap-soundness-formalization/square_gap_soundness_certificate.lean`

Verification command:

```bash
lean rsa_factorization/problem_2_square_gap_residue_filters/workstreams/P002-W02-square-gap-soundness-formalization/square_gap_soundness_certificate.lean
```

Claim boundary: this is soundness for the named fixed predicate only. It does
not show excess pruning, an RSA speed-up, or a result about other filter
families.

**Proposition 2: complete-period accounting.** For a Boolean predicate of the
form `fun a => allowed (a % M)`, scanning a whole number of complete periods
keeps exactly

```text
periods * countResidues allowed M
```

candidates. Equivalently, over complete periods the survivor density is the
one-period allowed-residue density.

Supporting artifacts:

- `workstreams/P002-W03-period-density-lean-baseline/period_density_baseline_certificate.lean`
- `workstreams/P002-W03-period-density-lean-baseline/period_density_square_gap_note.md`

Verification command:

```bash
lean rsa_factorization/problem_2_square_gap_residue_filters/workstreams/P002-W03-period-density-lean-baseline/period_density_baseline_certificate.lean
```

Square-gap specialization: for fixed `N` and `M`, take `allowed r` to be the
decision that `r^2 - N` is a quadratic residue modulo `M`. This gives the exact
baseline used by P002-W01:

```text
#{r mod M : r^2 - N is a quadratic residue mod M} / M
```

Claim boundary: the theorem covers fixed predicates over complete periods. It
does not exclude adaptive, interval-aware, Coppersmith-side, or non-residue
methods.

**Proposition 3: arbitrary-window endpoint control.** For `M > 0`, a fixed
predicate `fun a => allowed (a % M)`, and any interval `[start, start + len)`,
the actual survivor count differs from the complete-period endpoint
contribution

```text
((start + len) / M) * countResidues allowed M
  - (start / M) * countResidues allowed M
```

by at most `2 * M`.

Supporting artifacts:

- `workstreams/P002-W04-arbitrary-interval-density-bound/interval_density_bound_certificate.lean`
- `workstreams/P002-W04-arbitrary-interval-density-bound/interval_density_square_gap_note.md`

Verification command:

```bash
lean rsa_factorization/problem_2_square_gap_residue_filters/workstreams/P002-W04-arbitrary-interval-density-bound/interval_density_bound_certificate.lean
```

Fermat relevance: real Fermat scans are arbitrary intervals of consecutive
candidate `a` values beginning at `ceil(sqrt(N))`. This proposition is the
bridge from complete-period accounting to such windows, but only for predicates
determined by `a mod M`.

### Empirical Confirmation

P002-W01 benchmarked the fixed quadratic-residue predicate for moduli `105`,
`1155`, and `15015` on deterministic close-prime and balanced-random semiprime
samples from 40 to 160 bits. Across 108 benchmark rows, the true gap was never
filtered out. On nontrivial scans, observed/expected survivor ratios against
the exact period-density baseline ranged from `0.995638` to `1.056877`, with
mean `1.001779`.

Supporting artifacts:

- `artifacts/square_gap_filter_benchmark.py`
- `artifacts/square_gap_filter_results.json`
- `artifacts/square_gap_filter_summary.md`
- `artifacts/square_gap_filter_proof_note.md`
- `workstreams/P002-W01-square-gap-filter-benchmark/RESULT.md`

Verification commands:

```bash
python3 rsa_factorization/problem_2_square_gap_residue_filters/artifacts/square_gap_filter_benchmark.py --self-test
python3 -m json.tool rsa_factorization/problem_2_square_gap_residue_filters/artifacts/square_gap_filter_results.json >/dev/null
```

### Limitations

The supported result is a bounded negative result for fixed residue predicates
on `a mod M`. It is not a practical RSA break, not an asymptotic factoring
speed-up, and not a lower bound for all square-gap methods. In particular, the
artifacts do not rule out adaptive filters, interval-aware filters, predicates
depending on more than `a mod M`, Coppersmith-side use of residues, or
non-residue square-gap ideas.

### Conclusion

P002-W01 through P002-W05 support a compact barrier statement: for Fermat
square-gap filters whose decision is a fixed predicate of `a mod M`, complete
periods have exactly the one-period allowed-residue density, arbitrary Fermat
windows add endpoint error at most `2 * M`, and the tested fixed
quadratic-residue predicate retains true Fermat candidates. Within this fixed
predicate scope, the evidence supports treating further cosmetic residue
sweeps as low value unless they introduce a new theorem target or information
beyond `a mod M`.
