# Status

Current State: closed on 2026-05-21T18:58:40Z after completed WECP-w
carry-window barrier route. `P008-W01` through `P008-W04` are complete.

Latest Artifact Assessment: `P008-W04-all-width-local-ambiguity-proof` proves
the P008-W03 local congruence family for every integer width `w >= 2`. The
proof note states the public lower-width product bits of 21, both local
factor-bit completions, the base-2 carry recurrence, explicit boundary carry
behavior, and the necessary split for `w = 2`, `w in {3,4}`, and `w >= 5`.
P008-W03 remains the finite checker/table cross-check for widths 2 through 10.

Supported Statement: for these generated small samples and this named WECP-w
implementation, fixed windows 2, 3, and 4 failed the 25 percent additional
factor-bit threshold over width 1. The representative local witnesses in W02
show two compatible completions for widths 2, 3, and 4. P008-W03 verifies a
local ambiguity family for exact schoolbook windows of widths 2 through 10,
and P008-W04 proves the same local family for all widths `w >= 2`. This
remains a local-window theorem only, not a theorem for all propagation rules,
all semiprimes, or practical RSA factoring.

Latest Review: close problem_8 rather than queue another solver order. The W01
benchmark evidence, W02/W03 finite local witnesses, and W04 all-width local
theorem now support the intended local-window barrier note. The positive
side-information route remains closed because no artifact exposes factor-bit
side information above the 25 percent threshold or supplies a Coppersmith-ready
leakage source.

Next Action: none inside problem_8. Let the scheduler/researcher backlog
refill the active slot if needed. Reopen only if a future artifact supplies a
distinct RSA-specific carry-propagation mechanism with CPU-local or
Lean-checkable success criteria beyond exact local WECP-w windows.

Blocker: none recorded.
