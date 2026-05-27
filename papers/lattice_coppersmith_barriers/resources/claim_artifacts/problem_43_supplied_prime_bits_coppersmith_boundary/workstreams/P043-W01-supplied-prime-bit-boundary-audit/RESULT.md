# P043-W01 Result: Supplied Prime-Bit Boundary Audit

## Artifact

This workstream adds a deterministic CPU-local generator and compact JSON report:

- `build_supplied_prime_bit_boundary_audit.py`
- `supplied_prime_bit_boundary_audit_report.json`

The report contains 12 rows under the requested schema fields, including supplied high bits of one prime, supplied low bits of one prime, supplied high bits of both primes, supplied low bits of both primes, mixed high/low bits across primes, a redundant low-bit overlap inherited from P020/P024, and five public-N rewrite controls inherited from P020/P024.

## Commands

```bash
python3 problem_43_supplied_prime_bits_coppersmith_boundary/workstreams/P043-W01-supplied-prime-bit-boundary-audit/build_supplied_prime_bit_boundary_audit.py --self-test
python3 problem_43_supplied_prime_bits_coppersmith_boundary/workstreams/P043-W01-supplied-prime-bit-boundary-audit/build_supplied_prime_bit_boundary_audit.py --update-manifest
python3 -m json.tool problem_43_supplied_prime_bits_coppersmith_boundary/workstreams/P043-W01-supplied-prime-bit-boundary-audit/supplied_prime_bit_boundary_audit_report.json >/dev/null
python3 -m json.tool problem_43_supplied_prime_bits_coppersmith_boundary/artifacts/manifest.json >/dev/null
```

## Pass/Fail Criteria

The generator fails closed unless:

- P020-W01, P024-W01, and P027-W01 predecessor files exist and parse as JSON.
- P020-W01 and P027-W01 report zero mismatch counts and all inherited rows match expected classes.
- P024-W01 inherited P020 rows preserve expected-class agreement.
- The P043 report has at least 12 rows and at least four public-N rewrite controls.
- Every nonpublic supplied-bit row has a direct enumeration baseline naming the enumerated unknowns and the symbolic/exact count.

## Result

The self-test passed with 12 rows:

- `explicit_leak_system`: 5
- `overlapping_or_redundant_leak`: 2
- `public_product_rewrite`: 5

The report has zero expected-boundary mismatches. The seven supplied-bit/nonpublic rows all include direct-enumeration baselines from declared unknown bit widths. The five public-N rewrite controls are rejected as controls and are not counted as supplied prime-bit leakage.

## Claim Boundary

This is finite source/accounting audit evidence only. It does not claim LLL/BKZ success, a Coppersmith recovery theorem, root recovery, RSA factorization, public-N-only leakage, or any practical RSA break.

## Paper Effect

The artifact adds the planned Table 1 evidence for P043. It keeps the supplied-bit boundary distinct from P024's 9-row predecessor table, while recording that every observed class is already expressible in the P027 taxonomy. Manager review should decide whether that taxonomy subsumption is enough to close the problem rather than starting lattice work.
