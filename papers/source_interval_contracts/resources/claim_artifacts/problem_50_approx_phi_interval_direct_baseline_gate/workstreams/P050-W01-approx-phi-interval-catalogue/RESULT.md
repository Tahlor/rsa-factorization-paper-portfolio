# P050-W01 Result: Approximate Phi Interval Catalogue

## Artifact

- Script: `approx_phi_interval_catalogue.py`
- JSON result: `approx_phi_interval_catalogue.json`
- Manifest: `../../artifacts/manifest.json`

Commands run:

```bash
python3 problem_50_approx_phi_interval_direct_baseline_gate/workstreams/P050-W01-approx-phi-interval-catalogue/approx_phi_interval_catalogue.py --self-test
python3 problem_50_approx_phi_interval_direct_baseline_gate/workstreams/P050-W01-approx-phi-interval-catalogue/approx_phi_interval_catalogue.py --samples-per-bits 3
python3 -m json.tool problem_50_approx_phi_interval_direct_baseline_gate/workstreams/P050-W01-approx-phi-interval-catalogue/approx_phi_interval_catalogue.json >/dev/null
python3 -m json.tool problem_50_approx_phi_interval_direct_baseline_gate/artifacts/manifest.json >/dev/null
```

## Counting Semantics

For each supplied interval `[L, U] = [phi_hat - E, phi_hat + E]`, the harness
uses the induced closed interval
`[s_low, s_high] = [N - U + 1, N - L + 1]`.

The `s` side counts every integer `s_candidate` in this closed interval and
tests `D = s_candidate^2 - 4N` for nonnegative square discriminant, compatible
parity, and recovered factors multiplying back to `N`.

The direct baseline counts integers `2 <= p <= floor(sqrt(N))` whose real value
`p + N/p` lies in `[s_low, s_high]`. The implementation evaluates this exactly
as:

```text
s_low * p <= p*p + N <= s_high * p
```

It finds the contiguous integer interval by binary search on the monotone
function over `p <= sqrt(N)`. Trial divisibility enumeration is separately
recorded and capped at 100000 candidates; no generated row exceeded the cap.

## Result Summary

- Generated balanced semiprime samples: 15, with 3 samples each for bit sizes
  32, 48, 64, 80, and 96.
- Generated approximate-phi rows: 120, using `E` in
  `{0, 1, 2, 4, 8, 16, 64, 256}`.
- P030 exact-phi sanity rows: 4, with P030 accepted/rejected disposition
  preserved for all rows.
- Generated interval-arithmetic mismatch count: 0.
- Direct enumeration cap exceeded count: 0.
- All generated rows had true `phi` in the supplied interval, true `s` in the
  induced interval, and the expected generated factor in the direct baseline.
- Discriminant recovery found the expected generated factorization on all 120
  generated rows.

The predeclared row metric
`direct_p_candidate_count >= 10 * s_candidate_count` cleared on 22 generated
rows. Cleared row families were:

```text
bit_size=32,E=1
bit_size=32,E=2
bit_size=32,E=4
bit_size=32,E=8
bit_size=32,E=16
bit_size=32,E=64
bit_size=64,E=1
bit_size=64,E=2
bit_size=64,E=4
bit_size=64,E=8
bit_size=64,E=16
bit_size=64,E=64
bit_size=64,E=256
bit_size=96,E=2
bit_size=96,E=4
bit_size=96,E=8
bit_size=96,E=16
bit_size=96,E=64
bit_size=96,E=256
```

The largest observed ratio was approximately 18.715 on
`bit_size=64, sample_id=b64_s1, E=256`, with
`direct_p_candidate_count=9601` and `s_candidate_count=513`.

## Claim Boundary

This artifact studies explicitly supplied approximate `phi(N)` side information
only. It does not show that ordinary public RSA moduli leak approximate
`phi(N)`, and it does not implement or justify a Coppersmith, GNFS,
side-channel, GPU, remote-compute, or practical-break claim.

The 10x-cleared rows do represent a sharper finite certificate boundary under
the supplied-phi model: checking the induced `s` interval can require at least
10x fewer integer candidates than direct `p` enumeration for the same supplied
record. This is not evidence of an attack without the supplied interval.

## Recommendation

Continue with a narrow proof/certificate note. The next step should formalize
the interval mapping and direct-baseline comparison around the recorded finite
rows, while preserving the explicit side-information boundary.
