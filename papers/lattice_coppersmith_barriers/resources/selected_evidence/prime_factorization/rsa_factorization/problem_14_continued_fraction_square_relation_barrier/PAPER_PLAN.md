# Paper Plan

## Target Shape

A bounded comparison note showing whether simple continued-fraction square relations already match or dominate proposed small relation generators for RSA semiprimes.

## Core Claim

W03 certifies the bounded positive continuation result for relation yield: on
the deterministic 32-56 bit local grid, a simple continued-fraction/CFRAC-style
relation source exceeds the predeclared 3x adjacent-bit relation-yield gate
against the P003/P004 public-N-only baselines. W04 preserves those
relation-yield rows with zero drift and supports corrected toy-grid
factor-recovery certificates using `x = prod(p_k) mod N` and
`y = sqrt(prod(r_k)) mod N` without a denominator product. This remains a
toy-grid certificate claim, not a practical RSA-breaking claim.

## Baseline

P003-W02 aggregate relation yields: 9.670, 1.128, 0.174, and 0.000 rel/100k
at 32, 40, 48, and 56 bits. P004-W01 residue-guided yields: 6.922, 0.675,
0.169, and 0.000 rel/100k over the same bit sizes. Treat P003 as the stricter
40-bit baseline and P004 as corroborating no-improvement evidence.

## Figure/Table/Theorem Plan

- Table 1: W03-certified P014-W02 relation yield per 100k convergents,
  smoothness rate, dependency count, and runtime by bit size.
- Table 2: direct comparison against P003-W02 and P004-W01, including the 3x
  continuation gate at adjacent bit sizes.
- Figure 1, only if useful: log-scale yield versus bit size for P003, P004,
  and P014.
- Certificate note: W03 verifies the W02 row and aggregate relation-yield
  fields but records four failed square-congruence checks for compact recovery
  samples as written. W04 supplies corrected no-denominator certificates:
  19772 nontrivial-gcd records across the same deterministic toy grid. Only
  two of the four W02 compact records are repairable by replacing `y`; the
  other two remain excluded because the corrected square congruence gives only
  trivial gcds.

## Reviewer Risks

- Continued-fraction/CFRAC behavior is a classical null model, not a new RSA
  attack by itself.
- Tiny semiprime recoveries may be dominated by smoothness luck; claims must
  stay bounded to the recorded CPU-local grid.
- W01 timed out after self-test, so W02 must make the dependency verifier
  incremental enough that relation-yield evidence is not confounded by an
  avoidable implementation bottleneck.
- Parameter choices must not use private factor information after sample
  construction.
- The W02 dependency-to-`y` construction for compact recovery records appears
  inconsistent with the square-congruence certificate condition and needs a
  narrow correction before any factor-recovery claim can be restored.

## Next Thread To Tug

Completed by W05. The appendix artifact is
`workstreams/P014-W05-certificate-appendix-table/cfrac_certificate_appendix.md`;
the machine-readable validation summary is
`workstreams/P014-W05-certificate-appendix-table/cfrac_certificate_appendix_summary.json`.
The route is closed by manager review 2026-05-21T23:24:59Z.

Do not widen the current paper plan into larger semiprime sweeps, GNFS,
lattice/Coppersmith pivots, hidden-factor parameter selection, Lean work,
asymptotic claims, or practical RSA-breaking claims. Any future work should
arrive as a separate researcher candidate with a distinct RSA-specific
mechanism and a falsifiable CPU-local metric.
