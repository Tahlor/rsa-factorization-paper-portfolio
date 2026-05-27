# Working Paper

This draft is intentionally sparse until `CLAIMS.yaml` contains checked
evidence. Do not promote claims here unless they are tied to evidence or marked
as conjectural/work-in-progress.

## Current Framing

P072 is a proof-gate problem, not a new CFRAC benchmark. The intended appendix
gap is the step between CFRAC relation rows and the supplied square-congruence
certificate accepted by P059: from each relation
`p_k^2 - N q_k^2 = r_k`, derive the aggregate congruence using
`x = prod(p_k) mod N` and `y = sqrt(prod(r_k)) mod N`, with no denominator
product.

P072-W01 supplies the first checked finite claim. For the named toy fixture
`w04_compact_repair_32-0_factor_recovery_sample_0`, the reconstructed
dependency has eight relation-row factors, including the index-25 relation
twice as a multiset member. The checked endpoint is:

- `x = prod(p_k) mod N = 2162071595`
- `y = sqrt(prod(r_k)) mod N = 1811955009`
- `x^2 mod N = y^2 mod N = 489482672`

The paired original compact-invalid row
`w03_original_malformed_32-0_factor_recovery_sample_0` keeps its original
`y=2097791289` and is rejected as `SQUARE_CONGRUENCE_MISMATCH`.

The current proof boundary is finite and modular: W01 reconstructs enough row
data to check `p_k^2 == r_k (mod N)` and the aggregate endpoint, but P014-W04
does not retain full integer convergent `p_k,q_k` values for the selected
dependency up to `k=39673`. A future general theorem would need either a
recurrence-level formalization or a source artifact retaining exact rows.

## W02 Result

The useful generalization is narrower than a full CFRAC recurrence theorem. W02
checks the denominator-free product-congruence lemma over supplied finite lists:
given row facts `p_i^2 == r_i (mod N)`, the product of `p_i` residues squares to
the product of `r_i` residues modulo `N`; if the residual product has supplied
square root `y`, then `(prod p_i)^2 == y^2 (mod N)`.

The checked Lean theorem names are:

- `p072_w02_prodMod_square_eq_prodMod_of_rows`
- `p072_w02_square_root_bridge`
- `p072_w02_recovers_w01_denominator_free_aggregate_congruence`

This captures the algebraic step W01 used while preserving the source-data
boundary around missing exact convergent rows.
