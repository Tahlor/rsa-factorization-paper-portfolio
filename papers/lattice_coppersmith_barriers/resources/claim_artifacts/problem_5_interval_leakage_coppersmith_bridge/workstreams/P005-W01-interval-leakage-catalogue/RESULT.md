# P005-W01 Result

Completed: 2026-05-21T17:52:25Z

## Artifact

- `workstreams/P005-W01-interval-leakage-catalogue/interval_leakage_catalogue.py`
- `workstreams/P005-W01-interval-leakage-catalogue/interval_leakage_catalogue_results.json`
- `artifacts/manifest.json`

## Commands

```bash
python3 problem_5_interval_leakage_coppersmith_bridge/workstreams/P005-W01-interval-leakage-catalogue/interval_leakage_catalogue.py --self-test
python3 problem_5_interval_leakage_coppersmith_bridge/workstreams/P005-W01-interval-leakage-catalogue/interval_leakage_catalogue.py --samples-per-bits 3 --update-manifest
python3 -m json.tool problem_5_interval_leakage_coppersmith_bridge/workstreams/P005-W01-interval-leakage-catalogue/interval_leakage_catalogue_results.json >/dev/null
python3 -m json.tool problem_5_interval_leakage_coppersmith_bridge/artifacts/manifest.json >/dev/null
```

## Assumptions

The harness uses deterministic `sympy.nextprime` sample generation with seed
`20260521`. The tested semiprimes have bit sizes 32, 48, 64, 80, and 96, with
three samples per bit size. The two leakage families are:

- `midpoint_a_interval`: interval centered at `a=(p+q)/2`.
- `gap_interval`: interval centered at `g=q-p`, enumerating candidate gaps and
  the implied Fermat `a` value.

Interval half-widths are `2^4`, `2^8`, and `2^12`.

## Result

The JSON catalogue contains 90 rows: 15 samples times three half-widths times
two leakage models. Every row recovered the factors by direct interval
enumeration. Fermat candidate counts ranged from 4 to 4097.

The catalogue records one Coppersmith-style proxy per leakage row:

- `midpoint_offset_difference_bivariate`: `(A + x)^2 - y^2 == N`.
- `gap_offset_sum_bivariate`: `(G + u)^2 + 4N == v^2`.

Each row records variables, root bounds, monomial/shift count, proxy dimension,
a conservative determinant/HG-style margin, and the problem metric
`strictly_better_than_fermat_10x`. Eight midpoint rows passed the conservative
root-volume feasibility proxy, but their operation proxy did not beat the
direct Fermat interval count by 10x. No gap row passed the feasibility proxy.

Summary from the generated JSON:

- samples: 15
- rows: 90
- direct interval recoveries: 90
- proxy rows clearing the 10x Fermat comparison: 0
- decision: `no_followup_lattice_order`

## Claim Boundary

This is a CPU-local finite catalogue for the named midpoint and gap interval
leakage models only. It is not a no-leak RSA attack, not a practical RSA break,
and not a completed Coppersmith attack. The only supported comparison is that,
under this harness's named proxy metric and tested small samples, no proxy row
clears the required 10x improvement over direct Fermat interval enumeration.

## Paper Effect

This weakens the proposed Coppersmith bridge for the tested interval models and
adds a bounded Fermat-dominance barrier. P005 should not open a narrower
Coppersmith synthesis order from this catalogue unless a manager defines a new
leakage model or a stronger proxy metric that first clears the direct Fermat
baseline.
