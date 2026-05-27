# Working Paper

## Original Required-Field Deletion Falsifier

P733-W01 tests whether the original accepted P679/P722 rows remain admissible
certificate evidence after deleting one required original admission field. The
artifact selects exactly 136 original accepted rows by explicit P732/P729/P722
row-local keys and generates 1,904 single-field deletion mutations across 14
required fields.

Every generated mutation is denied with a concrete
`missing_required_field:<field>` reason. The report records zero accepted
mutations, zero P011 validator acceptance after deletion, zero invented fields,
zero inferred identities, zero predecessor-row promotion as new factor
evidence, zero solver/search/GPU/remote execution, and zero unsupported factor
claims.

This supports only a finite fail-closed certificate-admission claim over the
completed toy RSA-semiprime P679 original accepted rows. It is not certificate
discovery, factor search, leakage discovery, or a practical RSA-break claim.
