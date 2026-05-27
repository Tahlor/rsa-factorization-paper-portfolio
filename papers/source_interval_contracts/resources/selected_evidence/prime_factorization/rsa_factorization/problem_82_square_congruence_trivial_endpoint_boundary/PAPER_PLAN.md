# Paper Plan

## Target Shape

Publishable as a narrow RSA semiprime factorization-barrier note if the first artifact turns the sourced ambiguity or certificate boundary into reproducible CPU evidence or a Lean-checkable statement.

## Core Claim

Target claim after W01: for supplied RSA-style square-congruence certificates,
the gcd endpoint check separates nontrivial factor certificates from the
trivial `1` and `N` endpoints. A square congruence alone is not a factor
certificate unless at least one selected plus/minus gcd branch is strictly
between `1` and `N`.

## Baseline

P011 proves nontrivial plus/minus gcd endpoint kernels; P059 supplies finite
accepted/rejected certificate fixtures with strict nontrivial bounds; P061
supplies finite-list dependency aggregation and basic gcd branch constructors;
P073 supplies paired nontrivial and gcd-trivial P036-derived fixtures.

## Figure/Table/Theorem Plan

- Lean theorem-shaped endpoint classifier over supplied `N x y` square
  congruences, with plus/minus branches classified as trivial-one, trivial-`N`,
  or nontrivial.
- CPU replay table with at least one nontrivial row and one gcd-trivial row,
  expected-vs-observed endpoint class, selected gcd values, and zero reason-code
  mismatches.
- Appendix boundary table tying the W01 theorem names, P073/P036/P014
  nontrivial row, P073/P036/P018 gcd-trivial row, selected branch, gcd endpoint,
  and limitation into one paper-facing artifact.
- Short boundary paragraph: endpoint classification does not generate
  relations, find dependencies, prove smoothness yield, or claim an RSA break.

## Reviewer Risks

- Natural-number subtraction in the minus branch must match prior P011/P059
  fixture semantics; the replay should make the convention explicit.
- P061 already has `GcdBranch` constructors, so W01 must add standalone
  classifier/replay value rather than merely restating that file.
- No theorem claim should be promoted if the Lean file contains `sorry`,
  `admit`, `axiom`, or `unsafe`.

## Closure Boundary

P082 is closed after W01 and W02. The paper-facing contribution is the checked
endpoint classifier, two-row replay, and appendix table. Any future reopening
requires a new source artifact supporting broader retained-row endpoint
coverage or a distinct theorem beyond the W01 classifier; otherwise successor
work would only restate the same boundary.
