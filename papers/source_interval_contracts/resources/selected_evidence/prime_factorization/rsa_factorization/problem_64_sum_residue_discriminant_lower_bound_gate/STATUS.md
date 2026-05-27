# Status

Current State: closed by manager review 2026-05-22T09:05:59Z as a completed
finite lower-bound barrier table. The route remains a lower-bound presentation
over stored P058 rows, not a new sum-residue transfer catalogue.

Latest Assessment: W01 produced a CPU-local exact replay over the fixed P058
JSON and grouped the lower-bound evidence by modulus. The report covers all 165
stored rows and all 11 stored moduli, with zero congruence mismatches, zero
recomputation mismatch rows, zero recomputation mismatch fields, and zero rows
beating direct CRT by the P058 metric. The result note highlights `M = 105`,
`M = 256`, and `M = 1155` before the smaller moduli.

Claim Boundary: explicit supplied `p+q mod M` side information only, induced
`D = s^2 - 4N mod M` congruence classes only, finite P058/P015 fixture rows
only. No ordinary-RSA leakage, public-`N` derivation, Coppersmith handoff,
large-modulus theorem, GNFS relevance, or practical factorization claim is
supported.

Open Work Order: none. `P064-W01-sum-residue-discriminant-lower-bound-table`
is complete and manager-reviewed.

Manager Closure 2026-05-22T09:05:59Z: no new solver work order is open. W01
met the success metric and produced the intended paper-usable grouped table.
A theorem/writeup worker is not opened because the only theorem-level content
inside scope is the already-used identity `D = s^2 - 4N mod M` plus finite
candidate-count accounting, and paper packaging alone is not a distinct
RSA-factorization work order.

Next Action: none inside problem_64. Let the scheduler/researcher backlog
refill the active slot.

Blocker: none recorded.
