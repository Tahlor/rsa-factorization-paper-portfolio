# Working Paper

This draft is intentionally sparse until `CLAIMS.yaml` contains checked
evidence. Do not promote claims here unless they are tied to evidence or marked
as conjectural/work-in-progress.

## Work-In-Progress Target

Problem 80 asks whether the finite candidate-count accounting behind the P064
discriminant congruence rows can be made Lean-checkable. The intended scope is
the count of integers in a bounded interval satisfying one explicit congruence
class, plus a CPU replay slice over stored P064/P058 rows. This is not an
ordinary RSA leakage claim and does not assert that public `N` reveals
`p+q mod M` or `D mod M`.

## W01 Evidence

The W01 worker artifact checks a standalone Lean file for the supplied-first
representative version of the arithmetic-progression enumeration. The checked
result says that, given `lo <= first <= hi` and the target congruence for
`first`, the generated progression has the expected length and every generated
term remains in the interval and congruence class. It does not yet prove the
full filtered finite-set cardinality theorem.

The W01 replay independently recomputes the stored `discriminant_candidate_count`
for 30 rows: 15 rows with `M = 105` and 15 rows with `M = 256`. The replay
reports zero row mismatches and zero P064 grouped-summary mismatches. The count
is congruence-only over `candidate_d_bounds`; no square-filtered count is
supported by the stored source fields.

## Manager Closure Note

P080 is closed as success-metric complete. The note should present W01 as a
bounded congruence-candidate accounting gate and an exact proof-boundary result,
not as a square-filtered discriminant theorem or public-`N` leakage mechanism.
