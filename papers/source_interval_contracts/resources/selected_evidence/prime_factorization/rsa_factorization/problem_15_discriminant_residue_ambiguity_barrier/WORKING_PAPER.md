# Working Paper

This draft is intentionally sparse until `CLAIMS.yaml` contains checked
evidence. Do not promote claims here unless they are tied to evidence or marked
as conjectural/work-in-progress.

## P015-W01 Evidence Snapshot

The first catalogue artifact is
`workstreams/P015-W01-discriminant-residue-catalogue/discriminant_residue_catalogue_results.json`.
It generated three balanced semiprime samples each at bit sizes 32, 48, 64, 80,
and 96, and recorded 240 rows over residue, high-bit, low-bit, and exact-D
baseline models.

Within that generated sample set, all 15 exact-discriminant baseline rows
recover the original factors after the square and parity checks. The side
information rows remain candidate exact-D searches: the JSON records exact
candidate-space sizes, capped candidate testing counts, square-test counts,
direct-interval reductions, recovered-factor status, and ambiguity flags.

The catalogue records 195 fixed-sample multiple-candidate ambiguity witnesses
and 23 same-size cross-sample leakage collisions. These rows support a narrow
barrier/proof-note direction for explicit `D` side information; they do not
claim ordinary RSA moduli leak `D`, and they do not establish practical RSA
breakage.

## Proof-Skeleton Target

The next checked artifact should state the exact-D recovery theorem over
natural numbers for fixed `N`: if `D` is the verified square gap, `D+4N` is a
square sum, parity holds, and the recovered factors multiply to `N`, then the
candidate `D` recovers a factorization of `N`. The finite ambiguity side should
remain tied to P015-W01 rows: residue and bit-window leaks often leave multiple
candidate `D` values for the same sample, and some same-size generated samples
share identical leakage keys.

## P015-W02 Certificate Snapshot

The W02 certificate is
`workstreams/P015-W02-exact-d-proof-and-ambiguity-certificate/exact_d_ambiguity_certificate.json`.
It independently verifies the W01 declared summary, all 15 exact-D baseline
recoveries, and all 225 non-baseline candidate-space counts and
direct-interval reductions. It then records a compact finite ambiguity
certificate: 15 selected fixed-sample witnesses, one for each leakage model and
bit size, plus all 10 cross-sample collision examples recorded in the W01
ambiguity catalogue.

The accompanying theorem target is bounded to fixed-`N` exact-D recovery and
finite P015-W01 catalogue ambiguity. It is not a Lean-checked proof, and it does
not assert that ordinary RSA moduli reveal `D` or that residue/bit-window side
information yields a practical factoring attack.

## P015-W03 Lean Snapshot

The W03 Lean certificate is
`workstreams/P015-W03-exact-d-lean-formalization/ExactDRecovery.lean`.
It checks locally under Lean 4.29.1 and contains no proof placeholders or
prohibited declarations under the workstream-wide scan.

The checked theorem `P015.exact_d_recovers_product` packages the exact-D
certificate hypotheses for fixed `N`: `g*g = D`, `s*s = D + 4*N`, `g <= s`,
evenness of `s-g` and `s+g`, and recovered halves `p=(s-g)/2` and
`q=(s+g)/2`. From those hypotheses, Lean proves `p*q = N`. The supporting
lemma `P015.exact_d_factor_identity` derives
`4 * N = (s + g) * (s - g)` from the square hypotheses.

This strengthens only the exact-D arithmetic claim. The ambiguity side remains
the finite W02 certificate over generated P015-W01 rows.

## Route Closure

Manager review on 2026-05-21T23:13:30Z closed Problem 15 as a finite direct
candidate-enumeration barrier with a checked exact-D recovery lemma. The paper
claim should remain the combined W01/W02/W03 boundary: explicit discriminant
side information can be catalogued as exact-D candidate enumeration with
finite ambiguity witnesses, and exact D is certificate-side factor-equivalent
under the checked square/order/parity hypotheses.

Do not present the result as ordinary RSA leakage, practical factorization,
asymptotic speed-up, Coppersmith applicability, GNFS relevance, or evidence
for broader residue/bit-window sweeps.
