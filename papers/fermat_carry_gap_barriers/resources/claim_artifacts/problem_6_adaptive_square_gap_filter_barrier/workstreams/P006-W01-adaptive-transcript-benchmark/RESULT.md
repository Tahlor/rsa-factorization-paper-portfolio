# P006-W01 Adaptive Transcript Benchmark Result

Completed: 2026-05-21T17:56:21Z

## Objective

Build a reproducible CPU-local benchmark for bounded adaptive residue-transcript
Fermat square-gap filters and compare them with the P002 fixed-predicate density
baseline.

## Commands Run

```bash
python3 rsa_factorization/problem_6_adaptive_square_gap_filter_barrier/artifacts/adaptive_transcript_benchmark.py --self-test
python3 rsa_factorization/problem_6_adaptive_square_gap_filter_barrier/artifacts/adaptive_transcript_benchmark.py --bits 40,64,80,96,128,160 --max-modulus-product 15015 --max-transcript 4
python3 -m json.tool rsa_factorization/problem_6_adaptive_square_gap_filter_barrier/artifacts/adaptive_transcript_results.json >/dev/null
python3 -m json.tool rsa_factorization/problem_6_adaptive_square_gap_filter_barrier/artifacts/manifest.json >/dev/null
```

An initial self-test run failed because the test harness incorrectly required
the intentionally unsound audit-only veto policy to have a survivor in a tiny
scan. The script was corrected so fixed and selector policies are tested for
true-candidate retention, while veto policies are only audited and counted.

## Artifacts

- `problem_6_adaptive_square_gap_filter_barrier/artifacts/adaptive_transcript_benchmark.py`
- `problem_6_adaptive_square_gap_filter_barrier/artifacts/adaptive_transcript_results.json`
- `problem_6_adaptive_square_gap_filter_barrier/artifacts/adaptive_transcript_summary.md`

## Policy Family

For each squarefree modulus product `M` in `{105, 1155, 15015}`, the script
uses the prime factors of `M` from `{3,5,7,11,13}`. A candidate `a` has a QR
observation mask whose bit is one when `a^2 - N` is a quadratic residue modulo
that prime factor. The transcript is the last `t` masks from the consecutive
Fermat scan, with `t in {0,1,2,4}` and `t <= 4`.

Tested policies:

- `fixed_qr_t0`: P002 fixed quadratic-residue predicate for the same `M`.
- `adaptive_selector_t{1,2,4}`: uses transcript popcount to choose a prefix
  divisor of `M`, then accepts iff the current observation passes that divisor.
  These policies retained every tested true Fermat candidate.
- `veto_prev_all_t{1,2,4}`: audit-only stricter rule requiring current and
  previous masks to pass all factors. These policies are not claimed sound and
  reported false negatives.

## Result Summary

The full run produced 504 rows and 504 periodicity audits over deterministic
close and balanced-random semiprime samples at 40, 64, 80, 96, 128, and 160
bits, with two samples per distribution/bit cell.

Aggregate checks from `adaptive_transcript_results.json`:

- All periodicity audits verified: `true`.
- Total false negatives: `216`, all from the audit-only veto policies.
- Selector-policy false negatives: `0`.
- Selector adaptive/fixed survivor ratio min: `1.0`.
- Selector adaptive/fixed survivor ratio mean: `2.0255341315256206`.
- Observed/adaptive-period expected ratio on nontrivial scans: min `0.0`, mean
  `0.9857822521155919`, max `1.1448326055312954`.

The selector policies did not beat the P002 fixed baseline; they retained at
least as many candidates as the fixed full-modulus QR predicate, often roughly
twice as many. The stricter veto policies pruned more only while rejecting the
true Fermat candidate on all tested rows for those policies.

## Periodicity Audit

For every tested sample, modulus, and policy, the script compared decisions for
two consecutive full residue periods after transcript warmup. All 504 audits
verified period `M`, so each tested transcript rule behaved as a fixed predicate
over the expanded finite residue/transcript state for this bounded setup.

## Bounded Outcome

No named zero-false-negative adaptive selector beats the fixed P002 baseline by
`10x` on the required samples. The tested family shows no excess beyond
period-density behavior and should be considered for a Lean-ready
periodic-transcript barrier follow-up.

## Claim Boundary

This result is limited to the named deterministic transcript policies,
transcript length `t <= 4`, modulus products `<= 15015`, and the generated
close and balanced-random RSA-style odd semiprime samples. It does not claim a
practical RSA break, an asymptotic factoring speed-up, or a theorem about all
adaptive filters.
