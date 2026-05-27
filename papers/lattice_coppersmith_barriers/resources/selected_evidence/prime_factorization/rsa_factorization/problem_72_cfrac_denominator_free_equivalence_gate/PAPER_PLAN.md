# Paper Plan

## Target Shape

A proof appendix for continued-fraction square-congruence certificates explaining the corrected denominator-free endpoint.

## Core Claim

Earned W01 and W02 claims: for the named toy fixture
`w04_compact_repair_32-0_factor_recovery_sample_0`, the reconstructed modular
relation multiset reaches the supplied square-congruence endpoint using
`x = prod(p_k) mod N` and `y = sqrt(prod(r_k)) mod N` without multiplying by a
denominator product. W02 proves the reusable finite-list algebraic lemma behind
that endpoint over supplied modular row facts. General CFRAC recurrence theorem
support remains future work.

## Baseline

Baseline artifacts are P014-W04's corrected no-denominator replay, P059-W01's
finite supplied-certificate accept/reject linter, P059-W02's Lean
supplied-certificate predicate, and the P011 factor-certificate kernel
endpoint.

## Figure/Table/Theorem Plan

- Theorem: W01 finite Lean statement for the denominator-free aggregate
  congruence.
- Theorem: W02 reusable finite-list product-congruence lemma showing
  that row congruences `p_i^2 == r_i (mod N)` aggregate to
  `(prod p_i)^2 == prod r_i (mod N)`, then bridge to a supplied square root
  `y` without denominator products.
- Fixture table: one P014-W04 corrected accept and one P014/P059
  compact-invalid reject, with expected CPU linter reason codes.
- Boundary note: relation generation, dependency discovery, CFRAC performance,
  and practical RSA breakage remain out of scope.

## Reviewer Risks

- P059 proves only supplied-certificate validation, not derivation of `x,y` from
  CFRAC relations.
- P014-W04 may not retain enough relation-level dependency rows for a reusable
  finite proof fixture; W01 must make this explicit if true.
- Signed residual handling may complicate a clean natural-number Lean statement.
- W01 records that full integer `p_k,q_k` values are not retained for the
  selected high-index compact dependency, so the checked Lean theorem is finite
  and modular rather than a proof over full exact recurrence rows.

## Next Thread To Tug

P072 is closed as a bounded proof-gate success. The appendix can cite W01 as
the finite fixture instantiation and W02 as the general algebraic
denominator-free step. A stronger recurrence-level claim requires exact
continued-fraction row data or a separate recurrence formalization outside the
current P072 artifact boundary.
