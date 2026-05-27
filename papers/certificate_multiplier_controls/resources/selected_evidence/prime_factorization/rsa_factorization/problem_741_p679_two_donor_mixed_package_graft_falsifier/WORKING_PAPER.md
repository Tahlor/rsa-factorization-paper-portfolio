# Working Paper

## Appendix Draft: Two-Donor Mixed-Package Graft Falsifier

The P741 W01 artifact tests whether P679 certificate evidence can be laundered
by composing source provenance from one accepted certificate row with
witness/payload fields from a different accepted row. The predicate keeps
recipient identity fixed and treats borrowed source and payload fields as
mutation inputs unless the row-local source, payload, identity, class, and
validator evidence all agree.

Over the fixed local P722/P723/P730/P732 inputs, W01 covers 240 accepted source
donors, 240 accepted payload donors, 240 accepted recipients, and 80 P723
denied recipients. It streams 13,651,680 pairwise-distinct accepted-recipient
mixed grafts and 4,588,800 denied-recipient mixed grafts into a 1,296-row
donor-family-pair aggregate. The exception CSV has a header and zero data rows.

The checked claim is finite and artifact-scoped: W01 records zero mixed-graft
admissions, zero P011 validator acceptances after mixed graft, zero invented
source or payload fields, zero inferred row identities, zero same-donor
full-package replays, zero single-component swap replays, zero predecessor-row
promotions, zero solver/search executions, and zero unsupported factor claims.
This does not claim factor recovery or any practical RSA break.
