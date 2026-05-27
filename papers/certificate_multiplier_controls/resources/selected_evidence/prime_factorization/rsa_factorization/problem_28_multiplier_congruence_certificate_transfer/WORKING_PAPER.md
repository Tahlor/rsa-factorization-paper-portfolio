# Working Paper

This draft is intentionally sparse until `CLAIMS.yaml` contains checked
evidence. Do not promote claims here unless they are tied to evidence or marked
as conjectural/work-in-progress.

## W01 Checked Boundary

The W01 artifact proves a supplied-certificate transfer endpoint in Lean. In
the direct `Nat` `%` formulation, an equality of square residues modulo `k*N`
descends to the equality of square residues modulo `N`; the transferred
congruence can then feed the copied P011-style minus or plus gcd endpoint when
the selected branch gcd is explicitly bounded between `1` and `N`.

This is only a verifier statement. It assumes the `k*N` square congruence is
supplied and does not claim that useful public multipliers are discoverable or
that relation generation is faster.

## Fixture Dispositions

The W01 validator covers exactly three tiny CPU fixtures: one accepted transfer
with a nontrivial gcd branch for `N = 15`, one accepted transfer whose gcd
branches remain trivial, and one rejected case where the congruence holds modulo
`N` but not modulo `k*N`. These fixtures are sanity evidence for the side
conditions only; the Lean theorem is the proof artifact.

## W02 Paper Package

The W02 package
`workstreams/P028-W02-paper-transfer-packaging/w01_transfer_paper_note.md`
collects the W01 theorem names, exact `squareCongruence (k * N) x y`
transfer premise, explicit minus/plus gcd branch premises, the three fixture
dispositions, W01 verification commands, and W01 manifest digests for paper
use.

This package is an audit aid, not new mathematical evidence. It preserves the
boundary that W01 verifies supplied certificates only and does not claim public
multiplier discovery, relation generation, practical RSA factorization power, or
asymptotic speed-up.
