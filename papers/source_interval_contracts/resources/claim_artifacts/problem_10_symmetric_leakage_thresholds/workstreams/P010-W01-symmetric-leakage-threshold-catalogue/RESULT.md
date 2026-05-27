# P010-W01 Result: Symmetric Leakage Threshold Catalogue

## Artifact

This workstream produced a deterministic CPU-local benchmark for truncated
high-bit and low-bit leakage of `p+q`, `phi(N)`, and `|p-q|` on balanced
RSA-style semiprimes.

Files:

- `symmetric_leakage_threshold_catalogue.py`: benchmark harness and self-test.
- `symmetric_leakage_threshold_results.json`: generated result table.

Run parameters recorded in the JSON:

- Seed: `20260521181313`
- Bit sizes: `32, 48, 64, 80, 96`
- Samples per bit size: `3`
- Known-bit fractions: `0, 1/4, 1/2, 3/4, full`
- Enumeration cap: `65536`

## Commands

```bash
python3 problem_10_symmetric_leakage_thresholds/workstreams/P010-W01-symmetric-leakage-threshold-catalogue/symmetric_leakage_threshold_catalogue.py --self-test
python3 problem_10_symmetric_leakage_thresholds/workstreams/P010-W01-symmetric-leakage-threshold-catalogue/symmetric_leakage_threshold_catalogue.py --samples-per-bits 3
python3 -m json.tool problem_10_symmetric_leakage_thresholds/workstreams/P010-W01-symmetric-leakage-threshold-catalogue/symmetric_leakage_threshold_results.json >/dev/null
python3 -m json.tool problem_10_symmetric_leakage_thresholds/artifacts/manifest.json >/dev/null
```

## Checks

The self-test verifies exact discriminant recovery from full `p+q`,
`phi(N)`, and `|p-q|` for both truncation encodings on a deterministic sample.
The full run generated:

- 15 semiprime samples.
- 450 leakage/truncation rows.
- 26 bounded same-size collision catalogue entries.
- 0 direct exact-discriminant baseline failures.
- 0 rows with `followup_shift_synthesis_justified=true`.

Within the `65536` direct-enumeration cap, 233 rows recovered the factors and
217 rows were recorded as capped search spaces. Capped rows are search-cost
barriers for this direct enumerator, not fixed-`N` ambiguity claims.

## Claim Boundary

For fixed `N`, the exact values of `p+q`, `phi(N)`, and `|p-q|` are treated as
factor-equivalent once tested by the corresponding discriminant identity. The
truncated rows measure direct search over exact leak candidates. Collision
witnesses are only side-channel ambiguity across distinct generated same-size
samples and do not imply multiple factorizations for one `N`.

`phi(N)` and `p+q` are tabulated separately only as leakage encodings; the JSON
records the known algebraic equivalence `phi(N)=N-(p+q)+1` when `N` is known.

## Paper Effect

This adds the first reproducible table artifact for the paper plan: sample
parameters, high-bit and low-bit threshold rows, capped direct-enumeration
barriers, collision witnesses, and accounting-only Coppersmith proxies.

The work weakens the case for an immediate Coppersmith shift-synthesis order:
no row records a verified smaller root bound than the direct exact-leak
candidate space. The next useful step is a narrow proof skeleton for exact-leak
factor equivalence and truncated candidate-space semantics, or manager closure
as a direct-enumeration barrier route.
