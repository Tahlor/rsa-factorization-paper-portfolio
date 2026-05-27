# Paper Plan

## Target Shape

Section potential: a positive-control companion for prime-lattice dependency barriers. It would show, in a small concrete setting, what complete relation evidence looks like and why rows missing the replay payload cannot be interpreted as RSA factor evidence.

## Core Claim

W01 evidence now supports a fixed CPU-local toy corpus demonstrating the
complete payload required for prime-lattice relation-dependency factor
certificates: 24 toy rows verify only when relation streams, dependency
vectors, parity/factorization payloads, square-congruence data, and gcd
endpoints are all present. The matched deletion controls fail closed.

## Baseline

P036 rank-threshold replay, P098 endpoint payload gate, P198/P248/P281/P375
Lean guards, P268 independent verifier, P387 held-out replay, P402 forbidden
label mutation suite, P417 mutation fail-closed Lean surface, and completed
P434 replay Lean surface. These are mostly denial/replay boundaries; W01 must
not restate them.

## Figure/Table/Theorem Plan

- Table: positive-control corpus rows with N, factors used only for fixture
  construction, factor base, relation stream digest, dependency vector,
  square-congruence validity, gcd branch, and nontrivial factor.
- Table: deletion-control family counts with zero accepted deleted-payload
  factor promotions.
- Optional theorem note after W01 only if it adds a compact finite predicate
  rather than repackaging the corpus.

## Reviewer Risks

- Toy fixtures prove the certificate shape, not relation generation for real
  RSA moduli.
- Factoring toy semiprimes during fixture construction must not be described as
  a public-N factorization method.
- Deletion controls must fail closed; any accepted deletion row closes or
  deprecates the route rather than broadening it.
- P437 is a separate CFRAC positive-control schema; P436 must stay in the
  prime-lattice relation-dependency family and avoid CFRAC manifest packaging.

## Next Thread To Tug

P436 is closed after W01. Move the checked corpus into paper assembly as a
section-level positive-control companion. Any future solver work should first
name a nonduplicate paper-facing gap rather than repeat P434/P375/P387 replay
or P402/P417 mutation-denial surfaces.
