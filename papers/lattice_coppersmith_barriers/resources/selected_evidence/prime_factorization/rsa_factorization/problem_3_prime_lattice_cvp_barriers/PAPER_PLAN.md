# Paper Plan

Working title: Prime-Lattice CVP Factoring: Small Replications and Barriers

Target contribution:

- A minimal, reproducible CPU harness for prime-lattice/CVP relation generation.
- Exact certificates showing when a recovered relation does or does not yield a
  nontrivial gcd factor.
- A measured barrier tying failure to smoothness probability, approximation
  quality, dimension, or relation extraction.

Claim boundary:

This project must not amplify RSA-breaking claims. It should report only what
the harness verifies, with named parameter ranges and exact semiprime samples.

Current disposition:

The active route is closed as a bounded negative-result/barrier track. A paper
note should center P003-W04: the multiplier proxy runs out of smooth relations
before the Lean-checked gcd certificate boundary can matter. Do not present the
artifact as an analysis of Schnorr's full lattice or a practical RSA break.
