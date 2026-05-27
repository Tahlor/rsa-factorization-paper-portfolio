# Working Paper

## Motivation

Prime-lattice and CVP-based factoring claims recur because they seem to move
integer factorization into lattice optimization. The important question is not
whether tiny examples can be made to work, but which implication fails as
balanced semiprime size grows.

## First Question

Can a small CPU implementation reproduce relation-to-factor recovery in a way
that beats a simple random or smooth-relation baseline under equal budget?

## Evidence Standard

The first artifact must record:

- semiprime generation seeds;
- prime basis and dimension;
- target vector or objective;
- approximation/refinement method;
- candidate relation;
- gcd check result;
- comparison to a simple baseline.

## Smoothness-Bottleneck Barrier

The current strongest evidence is negative for the bounded prime-product
multiplier proxy. The P003-W02 sweep found relation yield collapsing from 9.670
per 100k candidates at 32 bits to 1.128 at 40 bits, 0.174 at 48 bits, and 0 at
56 bits. The P003-W04 barrier note records that this is a relation-generation
failure before it is a certificate failure: without enough smooth relations,
there is no dependency or square-congruence candidate for the checked gcd
certificate to validate.

The Lean artifact `artifacts/square_congruence_certificate.lean` supports only
the downstream verifier boundary: if a square-congruence candidate yields a gcd
strictly between `1` and `N`, then that gcd is a nontrivial divisor of `N`.
This is useful for a paper because it separates a sound final certificate step
from the failed relation-generation mechanism.
