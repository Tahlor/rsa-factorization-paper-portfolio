# P096-W02 Result

## Status

Pass. The workstream contains a Markdown proof note, this result note, and a
compact machine-readable source-set checklist.

## Commands Run

```sh
python3 -m json.tool problem_96_mixed_prime_bits_phi_interval_consistency_gate/workstreams/P096-W01-mixed-bit-phi-direct-intersection-catalogue/mixed_bit_phi_catalogue_report.json >/dev/null
python3 - <<'PY'
import json
p = 'problem_96_mixed_prime_bits_phi_interval_consistency_gate/workstreams/P096-W01-mixed-bit-phi-direct-intersection-catalogue/mixed_bit_phi_catalogue_report.json'
with open(p) as f:
    d = json.load(f)
print(json.dumps(d['aggregate_counts'], indent=2, sort_keys=True))
print(json.dumps(d['deterministic_parameters'], indent=2, sort_keys=True))
PY
python3 -m json.tool problem_96_mixed_prime_bits_phi_interval_consistency_gate/workstreams/P096-W02-source-set-proof-note/source_set_checklist.json >/dev/null
python3 -m json.tool problem_96_mixed_prime_bits_phi_interval_consistency_gate/artifacts/manifest.json >/dev/null
```

## Outputs

- `PROOF_NOTE.md`
- `source_set_checklist.json`
- `RESULT.md`
- `../../artifacts/manifest.json`

## W01 Counts Recorded

- row count: 90
- predicate family counts: `high_p` 30, `low_p` 30,
  `same_prime_high_low_p` 30
- phi radius counts: radius `0` 30, radius `1` 30, radius `4` 30
- true-factor containment failures: 0
- bit-only singleton count: 0
- phi-only singleton count: 90
- mixed singleton count: 90
- rows where mixed width is less than both single-source widths: 0
- rows claiming improvement beyond direct intersection: 0
- accepted singleton divisibility certificate count: 90
- overclaim without singleton certificate count: 0
- reason code counts: `mixed_direct_intersection_only` 90,
  `accepted_singleton_divisibility_certificate` 90

## Checklist Result

The proof note passed the W01 terminology checklist:

- `B` is defined as `bit_only_candidates`, the finite set of odd p-bit
  candidates satisfying the supplied p-bit predicate label.
- `F` is defined as `phi_only_candidates`, the finite set obtained by scanning
  the supplied closed phi(N) interval, setting `s = N - phi + 1`, requiring a
  square discriminant, and checking `p*q=N`.
- `M` is defined as `mixed_direct_intersection_candidates`.
- The note proves in prose by both inclusions that `M = B ∩ F`.
- A factor-recovery row is accepted only under the singleton divisibility
  certificate condition `M = {p0}` with `p0` a nontrivial divisor of `N`.

## Claim Boundary

This artifact supports a proof-note claim bounded to source-defined set
equality plus W01 finite generated-row evidence. It excludes ordinary public-N
leakage, inferred side-channel leakage, private-key recovery,
Coppersmith/lattice speed-up, GNFS relevance, large-N factoring, and practical
RSA-break claims.

Explicit exclusion phrase check: no ordinary public-N leakage, no inferred
side-channel leakage, no private-key recovery, no Coppersmith/lattice speed-up,
no GNFS relevance, no large-N factoring, and no practical RSA-break claims.

## Paper Effect

This reduces reviewer risk by separating explicitly supplied source sets from
any factoring mechanism claim. The mixed gate is stated as direct intersection
accounting; singleton recovery is accepted only with a divisibility certificate.

## Recommendation

Close W02 as complete. The manager can next decide whether the source-set note
is enough for appendix/footnote packaging or whether to assign a separate Lean
formalization work order for the definitional equality.
