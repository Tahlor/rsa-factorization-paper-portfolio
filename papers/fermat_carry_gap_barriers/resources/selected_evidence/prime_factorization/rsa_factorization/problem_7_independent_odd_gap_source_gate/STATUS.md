# Status

Current State: closed after completed source-gate barrier route. The first
source-gate artifact is complete; focused Lean proof passes completed the
public-product helper and the positive odd-modulus low-bit reachability
theorem; the bounded claim-composition note is complete; and the W01 finite
ambiguity paper table is in the working draft.

Latest Review: 2026-05-21T18:33:11Z. Close problem_7 rather than queue another
solver order. P007-W01 through P007-W05 already support the intended short
barrier note: W03 proves low-bit reachability modulo every positive odd `m`;
W02 proves public-product compatibility and row-certificate helpers; W01/W05
provide finite public-product ambiguity certificates for 38 of 40 rows with
the two `m = 3`, `N mod 3 = 1` singleton boundary rows explicit. No distinct
RSA-specific successor mechanism or general public-product theorem target is
recorded without widening beyond the current claim boundary.

Latest Review: 2026-05-21T18:24:05Z. The route is not exhausted. P007-W04
completed the bounded claim composition and confirmed that the strongest
paper claim separates the W03 general low-bit reachability theorem from the
W01 finite public-product ambiguity certificates. The remaining useful work is
presentation, not a broader theorem attempt: queue one narrow table-building
work order from the W01 JSON, keeping the two `m = 3`, `N mod 3 = 1`
singleton rows visible.

Latest Artifact: `P007-W01-source-gate-ambiguity-harness` produced a CPU-local
deterministic enumerator, result JSON, proof note, Lean statement skeleton, and
worker result. The JSON checks 40 rows across bit sizes 32, 48, 64, and 80,
`k = 8,16`, and moduli `3,5,17,257,65537`.

Strongest Supported Claim: In the checked finite sample, the true gap residue
is present in all 40 rows; 38 rows are non-unique with explicit distinct-gap
witnesses. Two rows are singleton boundary cases at `m = 3`, `N mod 3 = 1`,
for the 64-bit sample at index 0 and `k = 8,16`.

Previous Manager Decision: 2026-05-21T17:54:56Z. Keep the route active and
queue `P007-W02-lean-source-gate-proof-pass`. The route was not exhausted:
P007-W01 already supplied bounded finite evidence, but the Lean file remained
skeletal with two `sorry` warnings on the low-bit reachability lemma and the
public product compatibility lemma.

Latest Worker Result: `P007-W02-lean-source-gate-proof-pass` created a checked
Lean proof pass. Lean verifies the public-product compatibility lemma, the
finite witness non-uniqueness helper, the singleton public-product boundary
helper, and two small reachability sanity lemmas. The general positive odd-`m`
low-bit reachability theorem was blocked at W02 on a missing Nat modular
surjectivity lemma for multiplication by a coprime residue; P007-W03 has since
resolved that blocker.

Latest Manager Decision: 2026-05-21T18:03:24Z. Keep the route active and queue
`P007-W03-coprime-mul-surjectivity-lean`. The route is not exhausted because
P007-W02 reduced the remaining general source-gate proof to one named Lean
arithmetic lemma. The new work order must either prove/import that lemma and
close `low_bits_impose_no_fixed_odd_residue`, or return a minimal blocker that
justifies keeping the paper claim limited to the P007-W01 finite JSON result
plus the P007-W02 public-product Lean proof.

Latest Worker Result: `P007-W03-coprime-mul-surjectivity-lean` created a
checked Lean file proving `coprime_mul_mod_surjective`, the supporting
`pow_two_coprime_of_odd` fact, and
`low_bits_impose_no_fixed_odd_residue`. Lean verifies the file locally with no
`sorry`, `admit`, `axiom`, or `unsafe` terms in the W03 workstream.

Latest Manager Decision: 2026-05-21T18:16:39Z. Keep the route active and queue
`P007-W04-claim-composition-note`, which the scheduler has since started. The
route is not exhausted, but no further enumeration or Lean arithmetic proof is
justified until the paper claim is composed precisely from the checked low-bit
reachability theorem, the public-product helper, and the finite ambiguity
certificates.

Latest Worker Result: `P007-W04-claim-composition-note` drafted the bounded
claim-composition note. It states W03 as a general low-bit reachability theorem
for positive odd moduli, keeps public-product non-uniqueness limited to W01
finite certificates, and preserves the `m = 3`, `N mod 3 = 1` rows as
singleton boundary cases rather than failures of low-bit reachability.

Latest Manager Decision: 2026-05-21T18:24:05Z. Keep the route active and queue
`P007-W05-w01-paper-table`. Do not ask for a general public-product theorem
yet: the current defensible paper shape is a short barrier note with a checked
low-bit source-gate theorem, Lean-checked certificate helpers, and finite W01
public-product certificates.

Latest Worker Result: `P007-W05-w01-paper-table` generated a CPU-local
extractor plus Markdown and CSV table artifacts from the W01 JSON. The working
paper now includes the compact per-modulus finite ambiguity table and the two
explicit singleton boundary rows: 64-bit sample index 0, `m = 3`, `N mod 3 = 1`,
for `k = 8` and `k = 16`.

Next Action: no P007 solver action remains while the problem is closed. Use
the current working paper as the short barrier-note state. Reopen only if a
future candidate supplies a distinct independent odd-modulus source or a
general public-product non-uniqueness theorem target with CPU-local or
Lean-checkable success criteria.

Blocker: none for the W02 low-bit reachability proof gap. The remaining paper
risk is claim composition: the low-bit theorem alone does not prove
public-product non-uniqueness and must be stated separately from the sampled
singleton boundary cases.
