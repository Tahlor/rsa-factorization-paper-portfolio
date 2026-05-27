# Working Paper

This draft is intentionally sparse until `CLAIMS.yaml` contains checked
evidence. Do not promote claims here unless they are tied to evidence or marked
as conjectural/work-in-progress.

## Scope Note

P042 is intended as a methods note about source boundaries for supplied
prime-bit RSA Coppersmith templates. The first artifact should be a finite JSON
audit, not a lattice experiment. Public-N rewrites are controls; supplied
high/low/mixed prime bits are explicit external-source rows that must be
compared with direct enumeration over the induced candidate class.

## W01 Evidence Summary

`P042-W01-supplied-prime-bit-boundary-audit` generated a 14-row JSON audit over
a fixed tiny RSA-style sample. The rows include supplied top bits of `p`,
supplied low bits of `p`, supplied top bits of `q`, supplied low bits of `q`,
mixed top-plus-low bits of one prime, redundant low bits of both primes, top
bits plus a gap residue, inherited public-N rewrite controls, and a rejected
no-source residue-lift control.

The supported claim is source/accounting only: W01 records zero
expected-boundary mismatches, direct enumeration counts for every nonpublic row,
and rejection witnesses for public rewrite rows. It does not claim lattice
success, Coppersmith recovery, root recovery, RSA factorization, ordinary-RSA
leakage, or a practical RSA break.

## Closure Note

Manager review 2026-05-22T06:49:42Z closes P042 as a completed supplied-bit
boundary note. The JSON audit meets the recorded success metric and identifies
no baseline-beating supplied-prime-bit template, so the paper value is the
source/accounting boundary rather than a solver route.
