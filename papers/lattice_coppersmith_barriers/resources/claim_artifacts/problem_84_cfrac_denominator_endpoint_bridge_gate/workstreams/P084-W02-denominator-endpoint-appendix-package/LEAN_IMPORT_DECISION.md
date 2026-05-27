# P084-W02 Lean Import Decision

Decision: do not add a W02 Lean file, and promote no new W02 theorem names.

Reason: P084-W01 already checks the finite supplied-fixture bridge theorem for
the accepted denominator-free endpoint:

- `p084_w01_denominator_free_square_congruence`
- `p084_w01_denominator_free_minus_nontrivial_endpoint`
- `p084_w01_denominator_free_minus_nontrivial_factor`

A W02 cross-problem Lean import composition for the appendix package would
only restate the same finite fixture theorem already checked by W01. It would
not prove a distinct bridge theorem beyond the W01 report and standalone Lean
file. Therefore W02 records this exact import-composition decision and keeps
the paper-facing contribution in the machine-checked appendix table verifier.
