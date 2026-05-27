# Working Paper

This draft is intentionally sparse until `CLAIMS.yaml` contains checked
evidence. Do not promote claims here unless they are tied to evidence or marked
as conjectural/work-in-progress.

## Active Formalization Target

P355 is trying to convert the completed P342 missing-identity blocker taxonomy
into a Lean-checkable finite surface. The target statement is not factor
recovery: it is a no-promotion guard saying that P342 nonexact attachment
classes remain fail-closed unless an exact cross-family identity key exists.

## P355-W01 Checked Surface

P355-W01 now supplies the first checked artifact. The CPU-local replay preserves
the P342/P330 boundary of 28 rows and 112 nonexact attachment cells, split into
8 ambiguous fail-closed cells and 104 missing fail-closed cells, with 0 exact
attachments, 0 invented joins, and 0 unsupported factor-evidence promotions.

The accompanying Std-only Lean file defines closed vocabularies for attachment
status, blocker class, identity-key status, and promotion status. Its promotion
predicate requires an exact identity key, and the named no-promotion theorems
cover ambiguous, missing, endpoint-fanout, projection-missing, aggregate-only,
source-absent, and unclassified nonexact blockers.

## Section Conclusion

P355 is closed as section-level formal boundary material. The supported claim is
finite and source-path-backed: nonexact cross-family attachments in the P342/P330
surface remain fail-closed and cannot be promoted to factor evidence by the
P355 Lean predicate without an exact identity key. This does not assert factor
recovery, hidden leakage, Coppersmith execution, lattice/GNFS progress, or
practical RSA breakage.
