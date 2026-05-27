# Working Paper

This draft is intentionally sparse until `CLAIMS.yaml` contains checked
evidence. Do not promote claims here unless they are tied to evidence or marked
as conjectural/work-in-progress.

## Manager Note, 2026-05-22

P087 is a normal-form gate, not a multiplier-search problem. The planned W01
artifact should make the source boundary explicit: P033 accepted supplied
square-congruence certificates are admissible transfer metadata, but they enter
Fermat offset accounting only when the exact difference-of-squares row
`x*x = k*N + y*y` is checked. P034/P069 provide the reusable offset/minimum
theorems for rows that do satisfy that condition.

## W01 Evidence Note, 2026-05-22

The W01 artifact checks a Std-only Lean certificate with theorem names
`exact_certificate_row_at_offset`, `exact_row_induces_same_parity_factor_pair`,
and `exact_certificate_first_success_from_minimum_midpoint`. These statements
require the exact row equality and do not promote a generic modulo-`T` square
congruence into a Fermat offset row.

The W01 CPU report classifies all 12 P033 fixture rows and all 5 P033 emitted
precondition rows with zero mismatches. The five P033 accepted rows are
transfer-only non-Fermat rows. The same report joins all 240 retained P034/P069
rows, includes all 51 square-found rows as selected offset fixtures, and reports
zero first-offset/minimum-offset mismatches for those square-found rows. The 70
`kN == 2 mod 4` rows remain a separate no-same-parity/no-square obstruction,
and the 119 scan-cap-exhausted rows record only P069's exact minimum-offset
classification.
