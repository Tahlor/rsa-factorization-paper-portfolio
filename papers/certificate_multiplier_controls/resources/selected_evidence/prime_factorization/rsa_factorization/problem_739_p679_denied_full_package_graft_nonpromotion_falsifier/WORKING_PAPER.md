# Working Paper

## Denied Full-Package Graft Nonpromotion

The W01 artifact tests whether a complete accepted P679 source provenance plus
witness/payload package can be copied onto a different P723 minimal denied row
and thereby become admissible certificate evidence. The generated corpus pairs
80 denied representatives with 136 accepted original packages and 104 accepted
extension packages, for 19,200 full-package graft rows.

The checked artifact records zero full-package graft admissions, zero P011
validator acceptances after graft, zero donor/recipient identity collisions,
zero invented source or payload fields, zero inferred row identities, and zero
unsupported factor claims. The evidence is finite and row-local:
`workstreams/P739-W01-p679-denied-full-package-graft-nonpromotion-falsifier/report.json`,
`denied_full_package_graft_rows.csv`, and `P679DeniedFullPackageGraft.lean`.

This result supports the certificate_multiplier_controls paper lane as a
negative control: accepted certificate packages remain row-local evidence, and
copying all visible source plus payload components does not manufacture an RSA
factor certificate for a denied row when identity agreement fails.
