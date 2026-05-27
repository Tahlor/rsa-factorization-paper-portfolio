# Handoff

Read `PROBLEM.yaml` first, then the manager review at
`manager_reviews/20260522T064840Z_manager_review.md`.

P043 is closed by manager review 2026-05-22T06:48:40Z. The first artifact is
complete:

`workstreams/P043-W01-supplied-prime-bit-boundary-audit/` contains the generator,
JSON report, and `RESULT.md` for supplied top-bit, bottom-bit, and mixed-bit
prime templates, with polynomial shape, root bounds, and direct enumeration
counts.

The first worker order
`work_orders/P043-W01-supplied-prime-bit-boundary-audit.yaml` is complete.

Use P020/P024/P027 only as source-accounting inputs and controls. Do not start
LLL/BKZ, Coppersmith recovery experiments, remote work, or GNFS tuning.

No P043-W02 is open. The route is closed because W01 met the success metric,
the observed classes are already expressible in the P027 taxonomy, and the
artifact records no non-speculative lattice or root-recovery successor.
Future work should be a distinct researcher-selected route with an explicit
RSA supplied-source model and direct-enumeration baseline. Put run logs in
`.agent_runs/`, not here.
