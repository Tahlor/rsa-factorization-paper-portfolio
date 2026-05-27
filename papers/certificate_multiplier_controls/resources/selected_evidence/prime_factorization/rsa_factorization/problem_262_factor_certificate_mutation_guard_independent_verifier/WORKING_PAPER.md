# Working Paper

## Appendix Candidate: Independent Mutation Guard Verifier

The W01 artifact supplies finite appendix evidence for the factor-certificate
mutation guard boundary. A standard-library Python verifier independently
re-parses the named P216 mutation suite, P232 guard report/table/Lean file, and
P246 source-union report/table. It emits a 42-row reconciliation table and a
compact JSON report.

Supported claim, bounded to `CLAIMS.yaml` `P262-C01`: all 42 P216 mutation rows
are represented exactly once and reconcile to P232 and P246 with zero mismatch
rows. The verifier records the expected verdict counts, P246 label counts, and
P246 row-level permission counts. It also confirms that the P232 theorem names
reported in JSON match the theorem declarations in the Lean file, that the
forbidden proof-placeholder token scan is clean, and that local Lean checking
returns code 0.

This appendix evidence does not assert new factor discovery, certificate
generation, relation generation, asymptotic speed-up, or practical RSA
breakage.

Compared with P246's source-union audit, P262 adds a separate implementation
that reads the saved P216/P232/P246 artifacts as inputs, joins their row keys in
one reconciliation table, checks the P232 theorem-name surface against the Lean
file, scans for forbidden Lean proof-placeholder tokens, and records local Lean
return code 0. That delta is enough for appendix/footnote use, but it remains a
finite verifier over named rows rather than a new certificate-generation or
factor-discovery mechanism.
