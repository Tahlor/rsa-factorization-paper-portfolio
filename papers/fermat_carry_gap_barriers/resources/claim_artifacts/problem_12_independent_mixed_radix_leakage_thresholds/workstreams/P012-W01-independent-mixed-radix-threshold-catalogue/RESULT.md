# P012-W01 Result: Independent Mixed-Radix Threshold Catalogue

## Artifact

This workstream adds a deterministic CPU-local harness and compact JSON result:

- `mixed_radix_threshold_catalogue.py`
- `mixed_radix_threshold_results.json`
- `mixed_radix_threshold_selftest.json`

The default run generated 1,125 rows: 5 semiprime bit sizes (`32, 48, 64, 80,
96`) x 3 samples per bit size x 5 low-bit sizes x 5 odd moduli x 3 source
types.

## Commands

```bash
python3 problem_12_independent_mixed_radix_leakage_thresholds/workstreams/P012-W01-independent-mixed-radix-threshold-catalogue/mixed_radix_threshold_catalogue.py --self-test
python3 problem_12_independent_mixed_radix_leakage_thresholds/workstreams/P012-W01-independent-mixed-radix-threshold-catalogue/mixed_radix_threshold_catalogue.py --samples-per-bits 3
python3 -m json.tool problem_12_independent_mixed_radix_leakage_thresholds/workstreams/P012-W01-independent-mixed-radix-threshold-catalogue/mixed_radix_threshold_results.json >/dev/null
```

## Assumptions and Method

The benchmark assumes an explicitly supplied independent odd-modulus leakage
channel. It does not claim that ordinary RSA supplies this channel.

For each balanced semiprime sample, the harness evaluates:

- `gap_mod_m`: supplied `q-p mod m`, classified as an explicit independent
  channel.
- `sum_mod_m`: supplied `p+q mod m`, classified as an explicit independent
  channel.
- `p_mod_m_control`: supplied `p mod m`, classified as factor-equivalent direct
  precision in `p mod lcm(2^k,m)`.

Candidate spaces are counted exactly over the balanced `p` interval using CRT
residue classes consistent with `p mod 2^k` and the odd-modulus source. Recovery
uses exact divisibility checks `N % candidate == 0`. Rows with more than 200,000
candidate tests are intentionally capped and record a cap lower bound while also
retaining the exact candidate-space count.

The Coppersmith fields are metadata only: variables, root bounds, missing-bit
count, residue modulus, and a boolean indicating whether a follow-up
shift-synthesis order is justified. No LLL, BKZ, GPU, remote accelerator, paid
API, or external factor database was used.

## Results

Summary from `mixed_radix_threshold_results.json`:

- Rows: 1,125.
- Exhaustive rows: 836.
- Capped rows: 289.
- Recovered rows: 851, including rows where the true factor appeared before the
  cap.
- Source rows: 375 each for `gap_mod_m`, `sum_mod_m`, and
  `p_mod_m_control`.
- Odd moduli present: `3, 5, 17, 257, 65537`.
- Bit sizes present: `32, 48, 64, 80, 96`.
- Largest exact candidate space recorded: 73,866,208,070,128.
- Coppersmith follow-up justified rows: 0.

The capped rows were concentrated in the larger instances: 27 rows at 48 bits,
63 at 64 bits, 82 at 80 bits, and 117 at 96 bits. No 32-bit row hit the cap.

## Pass/Fail Criteria

Pass:

- The workstream contains a script, compact JSON result, and this `RESULT.md`.
- The JSON records every required row field: bit size, sample id, `N`, source
  type, `k`, odd modulus `m`, low-bit leak, odd-residue leak, candidate-space
  size or cap lower bound, candidates tested, runtime, recovery status, source
  classification, direct-enumeration baseline, and Coppersmith proxy metadata.
- The grid includes the three required source types, five odd moduli, five bit
  sizes from 32 through 96, and three samples per bit size.
- The control rows are classified as factor-equivalent.
- No recommendation for Coppersmith follow-up is made without the predeclared
  at-least-10x advantage over direct enumeration.

## Claim Boundary

This artifact supports only a bounded small-sample statement: in the tested
CPU-local grid, explicit independent `gap_mod_m` and `sum_mod_m` residue
sources did not produce a Coppersmith accounting proxy with a reproducible
at-least-10x advantage over exact direct enumeration.

It does not prove an asymptotic barrier, does not implement a Coppersmith attack,
does not factor practical RSA moduli, and does not identify an ordinary-RSA
leakage source.

## Paper Impact

This weakens the first P012 route as a Coppersmith follow-up candidate. The
appropriate next paper step is a short proof-semantics/barrier note explaining
why the tested explicit mixed-radix residues reduce to direct candidate
enumeration in this benchmark, or closure of P012 as a mixed-radix leakage
catalogue if no stronger mechanism is proposed.
