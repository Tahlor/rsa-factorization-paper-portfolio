# Paper Plan

## Target Shape

A finite side-information table showing when approximate phi intervals are only direct enumeration and when exact rows recover factors.

## Core Claim

W01 and W02 support a finite, explicitly supplied approximate-`phi(N)`
side-information catalogue: 122 rows have exact interval arithmetic,
discriminant-square recovery accounting, direct factor-interval baselines, and
an explicit 10x verdict. W02 independently replays the direct factor interval,
candidate-space size, and 10x verdict from W01 row fields with zero mismatches.
The evidence includes 25 finite generated toy rows in named families that beat
direct factor-interval candidate-space size by the predeclared 10x metric.

## Baseline

Primary baseline: direct enumeration over the factor interval induced by the
same supplied `phi` interval. Source comparison baselines are P030 exact
supplied-phi bridge, P015 exact-D recovery, and P019 direct interval
enumeration accounting.

## Figure/Table/Theorem Plan

- W01 catalogue table: 122 approximate-phi rows, zero generated
  interval-arithmetic mismatches, exact-phi acceptance rows, discriminant-square
  candidate counts, direct factor-enumeration counts, and the 10x baseline
  verdict.
- Boundary note: exact `phi(N)` rows recover by the P030/P015-style supplied
  certificate path; approximate intervals remain finite side-information rows
  unless W01 records a sharper certified boundary.
- Follow-up table: isolate the 25 finite generated rows in
  `generated_b32_s1`, `generated_b32_s2`, `generated_b64_s1`, and
  `generated_b64_s2` that clear the 10x accounting metric, and state why this
  remains supplied-side-information evidence only.
- W02 derivation note: completed in
  `workstreams/P048-W02-direct-baseline-derivation-table/DIRECT_BASELINE_NOTE.md`.
  It derives the exact direct factor-interval bounds from the W01 `s` interval
  fields, replays all 122 W01 rows, and maps the displayed 25-row compact table
  to W01 and W02 evidence paths.

## Reviewer Risks

- Mistaking supplied approximate `phi(N)` intervals for ordinary RSA leakage.
- Counting discriminant-square candidates with a different search space than
  direct factor-interval enumeration.
- Overstating toy/sample evidence as a practical RSA break or asymptotic
  speed-up.
- Letting widened intervals become a generic leakage survey instead of the
  declared direct-baseline gate.

## Next Thread To Tug

Route closed by manager review 2026-05-22T07:32:04Z. The W01/W02 evidence is
the complete finite supplied-side-information table for this problem. Any
future work should be external paper assembly using the existing artifacts, not
a new Problem 48 solver order. Do not broaden into ordinary leakage,
side-channel collection, Coppersmith/lattice work, GNFS, Lean formalization,
GPU/remote work, private credentials, or practical-break claims.
