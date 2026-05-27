# P006-W02 Periodic Transcript Lean Barrier Result

Completed: 2026-05-21T18:05:39Z

## Objective

Turn the P006-W01 periodicity audit into a Lean-checkable barrier lemma for
last-`t` adaptive Fermat square-gap filters whose observations are functions of
`a mod M`, or record the smallest exact Lean/math blocker.

## Artifact

- `periodic_transcript_barrier.lean`

## Commands Run

```bash
lean problem_6_adaptive_square_gap_filter_barrier/workstreams/P006-W02-periodic-transcript-lean-barrier/periodic_transcript_barrier.lean
rg -n <unchecked-proof-token-regex> problem_6_adaptive_square_gap_filter_barrier/workstreams/P006-W02-periodic-transcript-lean-barrier
python3 -m json.tool problem_6_adaptive_square_gap_filter_barrier/artifacts/manifest.json >/dev/null
```

The Lean command exited successfully. The `rg` command returned exit code `1`
with no matches, which is the expected result for the unchecked-proof-token
scan.

## Checked Lemmas

The Lean file proves the following abstract bridge:

- `lastTranscript_periodic`: if `obs (n + M) = obs n` for every `n`, then the
  transcript of the previous `t` observations at `a + M` equals the transcript
  at `a` whenever `t <= a`.
- `adaptiveDecision_periodic_after_warmup`: a rule depending only on current
  observation and the previous-`t` transcript repeats with period `M` after
  warmup.
- `adaptiveDecision_shifted_fixedPredicate`: after shifting the scan origin by
  `t`, the induced adaptive rule is a fixed periodic predicate.
- `adaptiveDecision_shifted_fullPeriods_count` and
  `adaptiveDecision_shifted_interval_boundary_bound`: the shifted induced
  predicate satisfies the P002-style complete-period count and arbitrary
  interval endpoint bound.

## Connection to P006-W01 QR Masks

P006-W01 observations are QR bitmasks for fixed `N` and fixed squarefree
modulus product `M`, with one bit for each prime factor `p | M` indicating
whether `a^2 - N` is a quadratic residue modulo `p`. For fixed `N`, each bit is
determined by `a mod p`; therefore the combined mask is determined by `a mod M`
and satisfies `obs (a + M) = obs a`.

Thus the checked theorem covers the abstract periodic-observation class used by
the P006-W01 tested QR-mask policies. The Lean file does not formalize QR masks,
squarefree modulus products, CRT, Fermat soundness, or any RSA speed-up claim.

## Claim Boundary

This is a barrier for bounded last-`t` adaptive filters whose only state is the
finite transcript of observations from a stream with period `M`. It says that,
outside the first `t` warmup candidates, those filters reduce to a fixed
periodic predicate and inherit the P002 complete-period density and endpoint
count bounds on the shifted scan.

It does not cover adaptive filters with non-periodic observations,
instance-trained/oracle state, window-dependent thresholds, unbounded memory, or
state not representable as the last `t` observations. It is not a practical RSA
break and does not prove an asymptotic factoring speed-up.

## Paper Effect

This strengthens the P006 core negative claim from an empirical period audit
for named policies to a checked abstract theorem for the periodic-observation
last-`t` transcript class. It reduces the reviewer risk that the P006-W01
periodicity was only a harness artifact, while keeping the QR-mask connection as
a proof note rather than a formalized number-theory theorem.
