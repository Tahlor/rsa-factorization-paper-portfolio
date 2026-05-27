# Paper Plan

## Target Shape

A short formalization note describing a reusable Lean kernel for verifying RSA semiprime factor certificates from proposed relation mechanisms.

## Core Claim

Supported by P011-W01: a small standalone Lean kernel can verify supplied RSA
semiprime factor certificates from square-congruence gcd artifacts and direct
divisor-product witnesses without trusting the relation generator.

## Baseline

The baseline is P003-W03:
`problem_3_prime_lattice_cvp_barriers/artifacts/square_congruence_certificate.lean`.
It checks that either `gcd (x - y) N` or `gcd (x + y) N`, when strictly between
`1` and `N`, is a nontrivial divisor of `N`.

## Figure/Table/Theorem Plan

- Theorem block: `NontrivialFactor N d` and certificate validators for supplied
  gcd and direct product witnesses.
- Toy examples: two small RSA semiprimes, including one square-congruence gcd
  certificate and one exact divisor-product certificate.
- Boundary table: generator output trusted by Lean versus generator behavior
  left unproved.
- Format appendix: completed in P011-W02 as `p011-factor-certificate-v1`, with
  exactly three variants, accepted toy fixtures, and one precise rejected
  fixture.
- Bridge artifact: completed in P011-W03 as a deterministic JSON-to-Lean
  fixture emitter plus a generated Lean file that checks all three W02 valid
  fixtures against the W01 kernel boundary.

## Reviewer Risks

- The first artifact may be only a repackaging of P003 unless it adds at least
  one second relation format with checked examples.
- A proof-carrying verifier is not a factor generator and must not be framed as
  an RSA break.
- Lean import friction may dominate; if so, the publishable value depends on a
  minimal standalone kernel and a precise blocker note.

## Next Thread To Tug

P011 is closed as a completed certificate-kernel note. The paper-ready artifact
section should fold in W01-W03 and keep the CPU-local W02 validator and W03
emitter separate from the generated Lean proof-carrying fixture. Future
relation-generator tracks can cite `p011-factor-certificate-v1` as their
required output format, but that integration is outside this closed P011 route.
