# Working Paper

## Extended Abstract Draft

We define a finite public-N-only null model for RSA square-congruence
relation-yield claims. The W01 artifact evaluates three deterministic public
candidate distributions over balanced RSA-style semiprime samples at 32, 40,
48, and 56 bits. For each candidate `x`, it computes the least-absolute
residue of `x^2 mod N`, counts the row as a relation exactly when the nonzero
residual is smooth over the fixed public factor-base bound `B = 257`, tracks
GF(2) parity dependencies, and records a nontrivial gcd only after the
square-congruence and factor/cofactor certificate checks pass.

The default W01 run uses two samples per bit size and 20,000 candidates per
sample/distribution row. Aggregate relation yields are 1324.166667, 125.833333,
125.000000, and 21.666667 relations per 100k candidates at 32, 40, 48, and
56 bits respectively. Nontrivial gcd certificates occur through 48 bits in this
finite run; at 56 bits the default run records 26 smooth relations, no
dependencies, and no nontrivial gcd certificate.

These observations support only the bounded claim in `CLAIMS.yaml`: W01 is a
reproducible finite null-model and certificate-boundary artifact. It does not
claim practical RSA breakage, asymptotic smoothness rates, GNFS relevance, or a
hidden-leakage attack.

## Gate Language

A future public relation generator should be compared under matching finite
conditions: same bit size, sample rule or declared sample set, factor-base
bound, candidate budget, and public candidate rules. Before promoting a
stronger relation-generation claim, require at least 3x the matching W01
null-model relation yield and at least one independently verified nontrivial
gcd certificate.

## Gate Packaging Result

The W02 workstream defines a machine-readable finite gate spec and an
independent checker for the W01 result JSON and manifest. The checker validates
fixed parameters, row counts, recomputed aggregate relation yields, W01-vs-
generator gate arithmetic, manifest digests, and every recorded
square-congruence gcd certificate present in the JSON. It does not add another
relation search or larger null-model sweep, and it does not verify capped
certificates whose public fields are absent from the W01 JSON.

## Manager Closure Note

Manager review 2026-05-21T23:27:35Z closed P018 as a completed reusable finite
gate. The paper-facing contribution is the W01 finite null-model table plus the
W02 machine-checkable promotion gate. No additional relation search, larger
same-distribution sweep, asymptotic theorem, GNFS claim, or practical
RSA-breaking claim is supported by these artifacts.
