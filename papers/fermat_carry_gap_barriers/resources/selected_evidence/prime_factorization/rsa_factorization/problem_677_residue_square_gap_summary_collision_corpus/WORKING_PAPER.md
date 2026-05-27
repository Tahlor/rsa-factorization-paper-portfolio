# Working Paper

## Residue/Square-Gap Summary Collision Corpus

The P677-W01 artifact gives a finite generated toy-semiprime counterexample
surface for summary-only certificate shortcuts. The CPU-local generator produced
4773 odd toy semiprimes up to bound 25000 and selected 48 generated pairs that
share both a public residue summary token and a public square-gap summary token.
For every selected pair, the retained CRT-lift payloads disagree and the exact
square-gap witnesses disagree, while same-row product payloads, source
provenance, and generated row identities are retained.

The artifact uses P639/P653/P659/P650/P663 only as predecessor controls and
duplicate-boundary checks. It records zero missing or unparsable predecessor
inputs, zero boundary mismatches, zero predecessor rows promoted as new P677
evidence, zero summary-only acceptances, zero invented or inferred retained
fields, and zero forbidden search/solver/execution counters.

This supports only a bounded paper claim: public residue and square-gap summary
collisions on generated toy semiprimes are not certificate evidence without the
retained row-local CRT-lift payloads and exact square-gap witnesses. It does not
claim factor recovery for public unknown RSA moduli or any practical RSA break.

Manager review 2026-05-25T03:05:37Z closed P677 as goal achieved after checking
the 2026-05-25T03:04:29Z portfolio graph and duplicate-risk report. The P677
artifact should be used as a bounded barrier section or appendix; it should not
be expanded into predecessor-row replay, P676 theorem packaging, or summary-only
factor evidence.
