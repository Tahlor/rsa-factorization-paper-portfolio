# Working Paper

This draft is intentionally sparse until `CLAIMS.yaml` contains checked
evidence. Do not promote claims here unless they are tied to evidence or marked
as conjectural/work-in-progress.

## Pending W01 Framing

The intended section is a finite endpoint-constructor minimality audit. The
working hypothesis is that the cross-family endpoint schema supports RSA-style
factor claims only through a closed set of retained positive constructors:
direct divisibility, exact square endpoint, nontrivial gcd endpoint, endpoint
payload present, and retained certificate evidence. W01 will test this by
deleting positive constructors from fixed P236-supported buckets and verifying
that unsupported public-factor claims are not promoted after the last positive
constructor is removed.

## W01 Evidence Note

`P244-W01-cross-family-constructor-minimality-audit` supports the finite version
of that hypothesis over the named P236 constructor table. The W01 checker emits
111 deletion rows over all 53 P236-supported buckets: 58 rows delete one
retained accepted constructor and 53 rows delete all retained accepted
constructors in a bucket. The observed verdict counts are 101
`denied_after_last_positive_constructor_deleted` rows and 10
`still_supported_by_retained_positive_constructor` rows. The latter are exactly
the rows where another retained accepted constructor remains in the same
original P236 bucket.

The evidence is limited to the W01 report, deletion table, and manifest. It does
not infer row-level joins from P232 or P237 into P236 and does not claim factor
recovery, public leakage, asymptotic speed-up, or practical RSA breakage.

## Manager Closure Note

P244 is closed as a finite endpoint-schema barrier result. The paper-facing
claim should remain narrow: over the named P236 supported buckets and named
P224/P227/P232/P237 guard reports, endpoint support disappears when the last
retained positive constructor is deleted. This is section-scale evidence about
claim hygiene, not a factorization method.
