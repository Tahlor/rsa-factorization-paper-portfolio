# Dead-End Ledger

Record failed pivots, negative results, blockers, and whether each item is a
useful paper result or only an execution obstacle.

## Watch Items

- `PROBLEM.yaml` cites a P056 report filename that is not present in the
  workspace. The checked P056 report is
  `problem_56_product_plus_sum_residue_source_gate/workstreams/P056-W01-product-plus-sum-residue-source-gate/product_plus_source_gate_report.json`.
  This is not a research blocker, but W01 should cite the available path.
- Close or deprecate the route if W01 shows every row is merely independent
  P056-style direct enumeration per component with no reusable CRT
  recomposition statement or if any shrinkage row lacks explicit source labels.

## 2026-05-22 W01 Check

W01 did not expose a factorization mechanism. It did produce a checked finite
CRT recomposition statement: `180` source rows, zero recomposition mismatches,
zero product-only `phi(M)` mismatches, and zero singleton/high-shrinkage rows
without explicit supplied source labels. This is useful barrier evidence, not
an execution blocker.

## 2026-05-22 Post-W01 Manager Decision

The route is not closed yet because W01 leaves one narrow paper-value successor:
a finite CRT source-composition proof note and verifier. This successor must
stay within explicit source-labelled direct enumeration. If W02 only restates
W01 without a reusable lemma, or if it finds a row-level hypothesis mismatch,
close or block the route instead of opening another speculative follow-up.

## 2026-05-22 W02 Check

W02 did add a reusable finite-set statement: component source filtering and
direct product-modulus filtering commute through CRT for ordered unit-pair
sets over pairwise-coprime moduli. The verifier found zero W01 row-level
hypothesis mismatches, zero CRT/direct mismatches, zero product-only `phi(M)`
mismatches, and zero singleton/high-shrinkage label violations. This is not a
dead end; it is closure-ready bounded barrier evidence unless a manager wants
a formal proof-system translation.

## 2026-05-22 Manager Closure

Closed P066 as a completed bounded barrier route. The route is not exhausted by
failure: it produced the intended CPU-local benchmark and finite proof-semantics
artifact. It is closed because no additional narrow RSA-factorization solver
task remains inside the explicit-source CRT composition claim boundary. A
formal proof-system translation or paper polishing would be packaging work, not
a new source-composition mechanism.
