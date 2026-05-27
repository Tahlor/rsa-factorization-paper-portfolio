# Paper Plan

## Target Shape

Section-level note: State a reusable normal form for close-prime square-method
window claims, separating public endpoint policies from supplied gap/window
knowledge. W01 now supplies the concrete replay table, proof-shaped boundary,
and negative claim: public-only windows cannot be counted as strict close-prime
recovery unless the endpoint policy itself is a new public mechanism.

## Core Claim

W01 supports the finite claim that all 25 P090 source-label records plus 20
deterministic generated endpoint-policy specs can be normalized into a compact
policy form with zero endpoint-source mismatches and zero public-only
strict-reduction flags. Supplied-window reductions are side-information
records; factor-seeded endpoint policies are rejected from supported public
claims.

## Baseline

Primary baseline: P090-W01 source-label classifier, which covered all five
stored P055 rows and twenty deterministic controls with zero recurrence
mismatches and zero public-predeclared strict-reduction claims.

Supporting baselines: P055 close-prime square-method Fermat gate, P078
first-success Lean replay, P013 Fermat first-success certificate, and P025
balanced-gap offset lower bound.

## Figure/Table/Theorem Plan

- Table 1: policy-spec fields and allowed endpoint sources.
- Table 2: W01 replay coverage for the 25 P090 records plus 20 generated
  policy specs.
- Theorem/lemma: `inclusive_fermat_prefix_not_strict_reduction`, a local
  interval-count normal-form lemma for inclusive Fermat prefixes.

## Reviewer Risks

- P090 already proves the row-level source labels; P092 must add a reusable
  policy-spec normal form rather than relabeling the same finite rows.
- Any supplied-gap singleton window must be presented as side information, not
  public recovery from `N`.
- The Lean lemma is intentionally narrow; paper text must not present it as a
  factoring theorem or a public close-prime detector.

## Next Thread To Tug

None for P92. The checked normal form should be packaged as a section-level
result. A future problem can test a newly specified public endpoint policy, but
that should be promoted as a separate route rather than extending this closed
finite gate.
