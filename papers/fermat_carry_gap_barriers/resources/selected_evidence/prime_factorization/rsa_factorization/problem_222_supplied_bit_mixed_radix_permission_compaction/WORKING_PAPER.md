# Working Paper

This draft is intentionally sparse until `CLAIMS.yaml` contains checked
evidence. Do not promote claims here unless they are tied to evidence or marked
as conjectural/work-in-progress.

## Active Note

The planned contribution is a small formal bridge, not a new attack. It should
make reusable the rule that supplied prime-bit and mixed-radix source rows need
explicit endpoint semantics before they can support endpoint permission. P190
already supplies the endpoint compaction table; P222-W01 must add the
cross-source Lean statement and a replay table that documents exactly which
predecessor rows instantiate it.

## W01 Evidence Note

P222-W01 now supplies the finite bridge artifact. The replay table joins the
named P012, P146, P172, and P190 predecessor artifacts under the seven closed
constructors listed in `PAPER_PLAN.md`. The checked Lean theorem
`endpoint_permission_requires_singleton_and_payload` proves the formal bridge
predicate can allow endpoint permission only when singleton direct-divisibility
and endpoint payload evidence are retained, with denial theorems for
public-source-only, independent-denied, mixed-radix without payload, supplied
prime bits without payload, and unsupported supplied-bit endpoint rows. This is
section/appendix evidence for a permission boundary, not a factoring result.

## Closure Note

The problem is closed as goal achieved. The paper-useful content is the finite
bridge and its evidence paths; a prose reviewer table can be derived from the
existing CSV during packaging without opening another solver route.
