# Working Paper

This draft is intentionally sparse until `CLAIMS.yaml` contains checked
evidence. Do not promote claims here unless they are tied to evidence or marked
as conjectural/work-in-progress.

## Manager-Scoped Target

Problem_45 is a follow-up to the P030 lambda certificate boundary. P030 supports
supplied `lambda(N)` only when a cofactor certificate reconstructs
`phi = lambda*c`; bare `lambda(N)` remains outside that checked theorem.

The first artifact should decide whether bare supplied `lambda(N)` admits a
useful ambiguity/boundary catalogue for RSA-style toy semiprimes, or whether
the paper contribution is already exhausted by P030's certified-cofactor table.
No recovery theorem, public-`N` leakage claim, or practical RSA break is
currently supported.

## P045-W01 Finite Catalogue Result

`P045-W01-bare-lambda-cofactor-catalogue` provides the first checked P045
artifact. It replays the four P030 W01 fixture dispositions with zero
mismatches, then enumerates 120 generated toy odd semiprimes and 600 generated
candidate rows across true cofactor, small divisor, nonsquare discriminant,
product side-condition failure, and bare-lambda/no-cofactor classes.

The generated catalogue records zero arithmetic mismatches and promotes zero
non-P030 bare-lambda rows. The supported paper statement is therefore a bounded
certificate-boundary table: supplied `lambda(N)` rows fit P030 only when an
explicit cofactor reconstructs `phi = lambda*c`; bare supplied `lambda(N)` alone
is not promoted by this finite evidence. This is not a factor-recovery theorem,
public-`N` leakage result, practical RSA break, or large-`N` claim.
