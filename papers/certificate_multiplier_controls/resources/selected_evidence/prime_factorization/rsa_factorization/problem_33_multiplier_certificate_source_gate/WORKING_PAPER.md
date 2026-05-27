# Working Paper

This draft is intentionally sparse until `CLAIMS.yaml` contains checked
evidence. Do not promote claims here unless they are tied to evidence or marked
as conjectural/work-in-progress.

## Appendix Draft: Multiplier Certificate Source Gate

P033 is scoped as a verifier appendix adjacent to P028. The intended artifact is
a deterministic table-driven gate for supplied public `k*N` square-congruence
certificates. It should record whether a row has an admissible public
factor-independent `k` source, satisfies the P028 transfer premise, and has a
selected plus/minus gcd branch that is strictly between `1` and `N`.

P033-W01 provides this artifact for 12 finite fixtures. The table includes the
three P028 W01 seed rows and local mutations covering inadmissible source
labels, malformed metadata, invalid side conditions, modulo-`N`-only
coincidences, trivial selected branches, and accepted minus/plus branch-ready
transfers. The validator recomputes the `k*N` and modulo-`N` congruence checks,
plus/minus gcd values, source admissibility, gate disposition, branch readiness,
and rejection reason for each row.

The emitted Lean-ready metadata names P028's
`squareCongruenceMulLeftTransfer` target and records only gate-accepted rows.
Rows with valid transfer premises but trivial selected gcd branches are marked
`accept_transfer_only`, not branch-ready. No claim is made that useful public
multipliers exist, that a multiplier search works, or that RSA factorization is
sped up.
