# P042-W01 Result

## Artifact

Generated a deterministic CPU-local supplied-prime-bit source-boundary audit:

- `supplied_prime_bit_boundary_audit.py`
- `supplied_prime_bit_boundary_report.json`

The report contains 14 rows over the fixed sample `p=179`, `q=233`,
`N=41707`, using the prime grid `[128, 256)`. Rows cover supplied top bits of
`p`, supplied low bits of `p`, supplied top bits of `q`, supplied low bits of
`q`, mixed top-plus-low bits of one prime, redundant low bits of both primes,
top bits plus a gap residue, inherited public-N rewrite controls, and an
explicit rejected no-source residue-lift control.

## Commands

```bash
python3 problem_42_supplied_prime_bits_coppersmith_boundary/workstreams/P042-W01-supplied-prime-bit-boundary-audit/supplied_prime_bit_boundary_audit.py --self-test
python3 problem_42_supplied_prime_bits_coppersmith_boundary/workstreams/P042-W01-supplied-prime-bit-boundary-audit/supplied_prime_bit_boundary_audit.py --update-manifest
python3 -m json.tool problem_42_supplied_prime_bits_coppersmith_boundary/workstreams/P042-W01-supplied-prime-bit-boundary-audit/supplied_prime_bit_boundary_report.json >/dev/null
python3 -m json.tool problem_42_supplied_prime_bits_coppersmith_boundary/artifacts/manifest.json >/dev/null
```

## Pass/Fail Criteria

Pass:

- At least 12 rows are present.
- Every row has the required audit fields, declared source boundary, decision,
  evidence path, direct enumeration baseline, and direct enumeration count.
- Every nonpublic row has an integer direct enumeration count.
- Public rewrite rows have rejection witnesses and inherited evidence paths.
- Expected-boundary mismatch count is zero.

Observed:

- Row count: 14.
- Class counts: `explicit_prime_bit_leak=7`, `redundant_overlap=2`,
  `public_product_rewrite=4`, `declared_independent_source_control=1`.
- Expected-boundary mismatches: 0.
- Nonpublic rows missing direct baselines: 0.
- Public rewrite rows missing rejection witnesses: 0.

## Claim Boundary

This artifact supports only a finite supplied-prime-bit source/accounting audit.
It does not claim LLL/BKZ success, a Coppersmith recovery theorem, root
recovery, RSA factorization, ordinary-RSA leakage, or a practical RSA break.

## Paper Effect

The result strengthens the methods-note boundary: supplied prime bits are
handled as explicit external sources with direct enumeration baselines, while
public-N rewrites remain rejected controls. The report recommends no lattice
work because no supplied-prime-bit row beats direct enumeration under the
predeclared comparison.
