# Working Paper

This draft is intentionally sparse until `CLAIMS.yaml` contains checked
evidence. Do not promote claims here unless they are tied to evidence or marked
as conjectural/work-in-progress.

## P059-W01 Fixture Gate

The first checked artifact is a finite supplied-certificate linter replay over
16 named P014/P011 fixture rows. The replay accepts six rows and rejects ten
rows with zero expected-vs-observed reason-code mismatches. The accepted rows
are two P014-W04 repairable compact records and four additional P014-W04
corrected certificates sampled from bit sizes 32, 40, 48, and 56. The rejected
rows are four P014-W03 original malformed compact records, two P014-W04
corrected-but-trivial compact records, and four deliberate malformed dependency
rows covering missing field, bad branch, declared gcd mismatch, and strict
nontrivial-bounds failures.

This supports only finite supplied square-congruence certificate hygiene for the
named fixture rows. It does not certify relation generation, CFRAC speed,
asymptotic behavior, GNFS behavior, practical RSA breakage, or Lean proof
checking.

## P059-W02 Lean Predicate Gate

The second checked artifact is a standalone Lean predicate skeleton for accepted
supplied CFRAC square-congruence certificates over natural-number fields `N`,
`x`, `y`, branch, and declared `d`. The predicate requires residue equality
modulo `N`, P011-style branch gcd recomputation, equality between the
recomputed branch gcd and declared `d`, and strict nontrivial bounds
`1 < d < N`.

The checked Lean examples cover all six W01 accepted Lean-ready rows:
two corrected compact repairs and four corrected-certificate samples from bit
sizes 32, 40, 48, and 56. Representative checked reject examples cover
square-congruence mismatch, strict-bounds failure, and declared-gcd mismatch.
The W01 missing-field and bad-branch rows remain schema-boundary evidence
rather than compact Lean predicate examples because the Lean predicate is typed
over present natural-number fields and a two-branch type.

This supports only finite supplied-certificate validation for the named toy
RSA-style semiprime fixture rows. It does not certify relation generation,
dependency discovery, CFRAC speed, asymptotic behavior, GNFS behavior,
practical RSA breakage, or rows outside the finite P059-W01/P059-W02 artifacts.

## Closure Note

Manager review 2026-05-22T08:12:11Z closed P059 after re-running the W01
self-test, W02 Lean check, W02 placeholder-token scan, W02 fixture coverage
self-test, and manifest JSON validation. The route is complete as a finite
certificate hygiene appendix; any future work must introduce a distinct
claim-bounded artifact rather than extending P059 into relation generation,
CFRAC performance, or arbitrary certificate generality.
