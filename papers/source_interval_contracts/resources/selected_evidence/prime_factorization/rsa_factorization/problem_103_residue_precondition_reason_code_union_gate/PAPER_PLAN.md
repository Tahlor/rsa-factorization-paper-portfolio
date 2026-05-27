# Paper Plan

## Target Shape

Short note potential: Give future residue-based RSA factoring proposals a single intake table that separates ordinary coprime ambiguity, lcm-normalized source overlap, and direct gcd preconditions. The non-specialist triage point is simple: if the modulus used by a residue test already shares a factor with N, the factor came from gcd(N, M), not from a new residue-filtering mechanism.

Audience: readers evaluating residue, CRT, or modular precondition claims for
RSA-style semiprimes. The note should be framed as a reproducible boundary
table, not as a new factoring algorithm.

## Core Claim

W01 evidence supports a finite retained-artifact claim: the named P076/P083/P086
JSON reports can be assigned a shared fail-closed reason code with zero
inherited mismatch drift, zero source-field blockers, and zero
classification-exclusivity failures. The claim does not treat nonunit direct-gcd
preconditions, lcm overlap, or coprime CRT ambiguity as independent RSA factor
leakage.

## Baseline

P076 direct gcd/nonunit product-residue precondition table; P083 lcm-normalized
overlapping residue-predicate table and W02 manuscript summary; P086 modular
square-root CRT ambiguity versus nonunit direct-gcd replay; P022/P070 unit
product-residue ambiguity where inherited by P076.

## Figure/Table/Theorem Plan

Primary evidence table: the W01 normalized P103 row table with source problem,
stable synthesized row id, source classification, normalized reason code,
gcd/precondition fields, lcm-overlap fields where present, mismatch flag, and
claim boundary note.

Paper-facing compact table: W02 collapses W01 into source-by-reason counts,
aggregate verification checks, a reviewer-risk matrix, and the result/limits
text in `WORKING_PAPER.md`. This is the table intended for a short manuscript
section; the full W01 row table remains the audit artifact.

Optional proof note: reuse or cite the existing Std-only nonunit-gcd Lean
fragments from P076/P086 only as precondition support. W01 does not require a new
Lean proof check unless the worker chooses to add a compact finite predicate.

## Reviewer Risks

W02 records the current reviewer-risk matrix:

| Risk | Boundary to state in paper | Current evidence | Remaining gap |
| --- | --- | --- | --- |
| finite artifact scope | The table covers only the retained P076/P083/P086 rows present in the W01 normalized report. | W01 reports 286 retained rows with the four expected normalized reason-code counts. | No theorem is provided for arbitrary residue proposals. |
| source-field dependence | W02 derives from W01 retained fields and does not reconstruct predecessor reports or infer omitted fields. | W01 records zero source-field blockers and W02 reads only the W01 JSON report. | A changed predecessor schema would require rerunning W01 before regenerating W02. |
| no practical RSA-break claim | `nonunit_direct_gcd` rows are gcd preconditions, not a new factoring method. | W01/P103-C01 records zero classification-exclusivity failures. | The artifact does not benchmark or improve practical factoring. |
| no theorem over all residue proposals | The manuscript section describes a finite source-contract check, not a universal theorem. | W02 is mechanically grouped from retained W01 rows and aggregate checks. | A broader theorem would need a separate proof statement and verification artifact. |

## Next Thread To Tug

After W02, the next manager decision is whether the finite-artifact result is
ready to package as a short manuscript section or whether to assign one narrow
follow-up: either a proof note that formalizes the direct-gcd precondition
boundary already present in P076/P086, or a schema stress-test against one more
retained residue/precondition source. A broad residue search should remain out
of scope.
