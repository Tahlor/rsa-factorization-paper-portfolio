# Working Paper

This draft is intentionally sparse until `CLAIMS.yaml` contains checked
evidence. Do not promote claims here unless they are tied to evidence or marked
as conjectural/work-in-progress.

## Independent CFRAC Retention-Deletion Replay

`P252-W01-independent-cfrac-deletion-verifier` provides a finite independent
replay of the P240 CFRAC retention-deletion guard over the named local P214 and
P240 artifacts. The replay script parses the predecessor JSON/CSV/Lean files
directly and does not import or execute P240's Python checker implementation.

The W01 report records 117 P214 boundary rows, split into 43
`P108_retained_convergent_field` rows and 74
`P185_positive_constructor_absence` rows, with final verdict counts of 114
`unsupported_cfrac_endpoint` and 3 `unjoined_fail_closed`; zero predecessor rows
are accepted CFRAC endpoints. It then reconciles 47 P240 deletion rows against
those P214 source identities: 43 `recurrence_deleted` rows and 4
`certificate_deleted` rows. All 47 rows recompute to
`unsupported_cfrac_endpoint`, and the public-claim-supported count is zero.

The verifier reports zero count drift, zero JSON/CSV mismatches, zero missing
P214 source identities, zero deleted-row promotions, zero unknown labels or
verdicts, and zero manifest inconsistencies. The P240 Lean guard checks locally;
all 18 theorem names reported by P240 are present in the Lean source, and the
proof-placeholder scan finds zero hits.

Claim boundary: this is only finite appendix evidence over named local
retention-deletion artifacts. It does not assert continued-fraction search,
relation generation, dependency solving, factor recovery, practical RSA
breakage, asymptotic speed-up, Coppersmith/lattice/GNFS progress, GPU or remote
compute relevance, paid API use, private credentials, bounties, or
leaderboards.
