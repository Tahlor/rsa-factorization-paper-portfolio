# Working Paper

This draft is intentionally sparse until `CLAIMS.yaml` contains checked
evidence. Do not promote claims here unless they are tied to evidence or marked
as conjectural/work-in-progress.

## Working Scope

Problem 6 studies Fermat square-gap filters for RSA-style odd semiprimes
`N = p*q`, where candidates are consecutive integers
`a >= ceil(sqrt(N))` and the target satisfies `a^2 - N = b^2`.

The predecessor P002 result covers only fixed predicates determined by
`a mod M`. The open question here is whether bounded adaptive transcripts of
residue observations can produce reproducible excess pruning without rejecting
the true Fermat candidate, or whether the tested adaptive class is just another
periodic predicate with the same density-style barrier.

## P006-W01 Empirical Benchmark

P006-W01 adds a deterministic CPU-local benchmark for close and balanced-random
RSA-style odd semiprime samples from 40 through 160 bits. The tested policies
use QR observation masks modulo squarefree products in `{105, 1155, 15015}` and
transcript lengths `t in {0,1,2,4}`.

The supported empirical claim is bounded: among the named policies, no
zero-false-negative adaptive selector beats the P002 fixed modulus-product QR
baseline by `10x`. The selector policies retained every tested true Fermat
candidate but retained at least as many candidates as the fixed full-modulus
predicate. The stricter veto policies pruned more only while rejecting true
candidates. All 504 periodicity audits verified period `M` after transcript
warmup.

Evidence:

- `artifacts/adaptive_transcript_benchmark.py`
- `artifacts/adaptive_transcript_results.json`
- `artifacts/adaptive_transcript_summary.md`
- `workstreams/P006-W01-adaptive-transcript-benchmark/RESULT.md`

This does not prove a theorem about all adaptive filters and does not support
an RSA speed-up claim.

## P006-W02 Proof Target

P006-W02 completes this abstract proof target in Lean. Observations determined
by `a mod M` are periodic, and a finite last-`t` transcript of a periodic stream
is periodic after warmup. Therefore any adaptive decision rule that sees only
the current observation and that transcript is a fixed periodic predicate after
the warmup prefix. On the scan shifted by `t`, the checked theorem also supplies
the P002-style complete-period survivor count and arbitrary-interval endpoint
bound.

Evidence:

- `workstreams/P006-W02-periodic-transcript-lean-barrier/periodic_transcript_barrier.lean`
- `workstreams/P006-W02-periodic-transcript-lean-barrier/RESULT.md`

For the P006-W01 QR-mask policies, the proof note connection is that for fixed
`N` and fixed squarefree modulus product `M`, each mask bit for prime `p | M`
is determined by `a mod p`, so the combined mask is determined by `a mod M`.
The Lean artifact itself does not formalize QR masks, CRT, squarefree products,
or Fermat soundness.

## Manager Closure

Manager review 2026-05-21T18:10:24Z closes the active P006 route. The current
paper output is a bounded negative note: the tested adaptive selectors did not
improve on the fixed QR baseline, and the checked periodic-transcript theorem
explains the bounded class as a fixed periodic predicate after warmup. No claim
is made about adaptive filters with non-periodic observations, trained/oracle
state, unbounded memory, or practical RSA factorization.
