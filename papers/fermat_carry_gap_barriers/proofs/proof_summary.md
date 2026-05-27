# Proof Summary

This folder does not copy the full Lean source files.  The paper references
the original proof artifacts under `/home/ubuntu/Projects/prime_factorization`
so that provenance and upstream manifests remain intact.

## Lean-Carrying Artifacts

- P011: `factor_certificate_kernel.lean` checks supplied square-congruence gcd
  certificates and direct product certificates for toy rows.  The generated
  W02 fixture file is also Lean-checked.
- P025: `balanced_gap_offset_lower_bound.lean` checks the finite Fermat offset
  lower bound from explicit gap and balance inequalities.
- P013: `minimal_pair_fermat_certificate.lean` and
  `odd_positive_side_condition_closure.lean` check the finite Fermat
  first-success endpoint certificate used to audit exact midpoint rows.
- P034: `factor_pair_offset_transfer.lean` checks the supplied same-parity
  factor-pair midpoint identity, offset transfer, and explicit no-earlier-row
  first-success boundary.
- P092 and P174: Lean files check interval and endpoint-permission normal-form
  statements that prevent public-window-only rows from being treated as strict
  public reductions.
- P152, P222, P259, and P295: Lean guard files encode finite constructor
  vocabularies and deny endpoint support when retained endpoint payload or
  direct divisibility evidence is absent.
- P008: upstream status records an all-width local carry-window ambiguity
  theorem for exact schoolbook windows.
- P006: upstream status records a periodic-transcript Lean barrier for bounded
  adaptive observation streams after warmup.

## Replay-Carrying Artifacts

- P012 W01/W02: deterministic Python and JSON artifacts cover 1,125 supplied
  mixed-radix rows and reproduce CRT candidate semantics with zero mismatches.
- P034 W01: replay of 240 retained P017 multiplier rows has zero mismatches.
- P013 W01: deterministic generated odd semiprime fixtures validate the
  divisor-pair midpoint identity at 32, 48, 64, and 80 bits.
- P006 W01: bounded adaptive residue transcript benchmark covers 504 rows and
  504 periodicity audits.
- P016 W01/W02: bounded lift-tree grid records retained true midpoint residues
  and final-level ambiguity witnesses.
- P021 W01/W02: carry-prefix rows show exact completion at small bit sizes and
  branch growth at larger tested sizes.
- P123/P222/P295: source-boundary and permission-compaction reports keep
  supplied rows separate from independent public hints.

## Mathematical Spine Used in the Manuscript

1. Difference of squares: a square-gap row \(a^2=N+b^2\) gives
   \(N=(a-b)(a+b)\).
2. Fermat endpoint accounting: for odd factors \(p\le q\), the midpoint
   \(A=(p+q)/2\) is the successful Fermat scan value.
3. Source separation: a public predicate derived from \(N\) is not promoted to
   endpoint evidence unless a checked local artifact supplies the missing
   endpoint payload, direct divisibility witness, or exact source permission.
4. Replay discipline: deterministic tables are used only for their recorded
   finite grids and not generalized into distributional RSA claims.
