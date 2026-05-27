# Working Paper

This draft is intentionally sparse until `CLAIMS.yaml` contains checked
evidence. Do not promote claims here unless they are tied to evidence or marked
as conjectural/work-in-progress.

## Manager Scope Note: 2026-05-22

P078 is a formalization gate, not a new factoring route. The intended artifact
must connect the P055 recurrence
`D_k = (ceil_sqrt(N) + k)^2 - N` to Fermat first-success accounting and then
CPU-replay the P055 finite close-prime rows. Until W01 checks, the only durable
claim is the source-backed motivation: P055 observed Fermat-equivalent behavior
on five deterministic toy-family rows, while P013/P025 provide reusable Lean
ingredients for first-success and offset arithmetic.

## W01 Evidence Note: 2026-05-22

P078-W01 supplies two bounded results now recorded in `CLAIMS.yaml`. First, the
Lean theorem `p078_recurrence_first_success_from_fermat_first_success` proves a
recurrence-specific first-success bridge for
`D_k = (s + k) * (s + k) - N` under explicit ceil-square-root, square-gap, and
finite no-earlier-square-gap hypotheses. Second, an exact CPU replay over the
five P055 deterministic close-prime toy-family rows reports zero mismatches
against the source recurrence fields.

This is evidence for finite Fermat-equivalent recurrence accounting, not for a
new close-prime factoring method or any practical RSA speed-up.

## Manager Closure Note: 2026-05-22

P078 is closed after W01. The paper-facing contribution is the checked local
recurrence theorem plus the zero-mismatch P055 replay table. Do not present the
artifact as a close-prime factorization shortcut; it formalizes that the tested
recurrence first succeeds at the Fermat offset under explicit finite
square-gap/minimality hypotheses.
