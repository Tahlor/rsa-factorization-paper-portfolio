# Working Paper

This draft records only claims tied to checked evidence in `CLAIMS.yaml`.

## Bridge-Manifest Theorem

The W01 artifact normalizes exactly the eight completed retained bridge reports
P615/P616/P617/P618/P619/P621/P622/P623 into one manifest row per family. The
checked report records that all eight rows expose retained-payload evidence,
emit P011-compatible fixture output, and have zero missing reports, missing
fixtures, retained-payload misses, search/execution counters, unsupported factor
claims, invalid fixture outputs, invented/inferred-field counters, and blocker
rows.

The accompanying Std-only Lean file states the finite row predicate and checks
that the eight normalized rows satisfy it. This is a certificate-contract result
over local toy bridge reports only, not a practical RSA-break claim.
