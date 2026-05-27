# Paper Plan

## Target Shape

A short formal methods appendix for relation-based RSA-factorization claims: finite dependencies become checkable certificates, while relation generation remains outside scope.

## Core Claim

W01-supported claim: a supplied two-relation dependency among RSA-style relation
rows can be reduced to a Lean-checked aggregate square congruence and then to a
P011-style gcd branch. If the selected gcd is strictly between 1 and N, Lean
certifies a `NontrivialFactor`; explicit plus/minus trivial gcd branches are
represented.
The claim remains about verification of supplied certificates, not relation
generation.

## Baseline

P011 verifies single square-congruence gcd and direct divisor-product
certificates. P014/P018 provide relation/dependency artifacts and finite gates
but do not prove a reusable dependency-to-factor endpoint.

## Figure/Table/Theorem Plan

- Theorem: completed for two supplied relation rows whose selected dependency
  products form a square congruence, implying the P011-style gcd endpoint with
  explicit trivial-gcd versus nontrivial-factor branches.
- Fixture table: completed for valid nontrivial toy dependency, valid
  trivial-gcd dependency, and invalid dependency rejected by deterministic CPU
  precheck.

## Reviewer Risks

- The Lean theorem may collapse to the existing P011 aggregate
  square-congruence theorem if relation-row premises are unused; W01 must
  explain exactly what dependency evidence is checked.
- A fully general finite-list product theorem may be broader than this problem's
  compact certificate-kernel scope; do not expand beyond a minimal proved shape
  without manager review.
- CPU fixture validation is only a precheck. Any proof-carrying claim must be
  tied to a Lean-checked file.
- The W01 theorem is intentionally two-row only. A broader finite-list theorem
  remains unproved and should not be implied in the paper draft.

## Next Thread To Tug

None inside P023. The two-relation endpoint is the completed paper appendix
claim. Treat arbitrary finite-list dependency coverage as future work unless a
separate candidate supplies a bounded proof target.
