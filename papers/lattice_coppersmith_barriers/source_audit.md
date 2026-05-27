# Source Audit

Paper: `lattice_coppersmith_barriers`

## Promoted Claims

- P003 supports the prime-lattice/CVP assumption boundary.
- P085, P005, and P257 support Coppersmith template, interval-leakage, and
  witness-payload readiness checks.
- P023, P036, P073, P184, and P436 support relation dependency, rank threshold,
  minimality, endpoint payload, and positive-control claims.
- P072 and P699 support CFRAC denominator-free and retained-witness interface
  claims.

## Evidence Snapshot

- `resources/selected_evidence/` contains 304 selected-record evidence files.
- `resources/claim_artifacts/` contains 182 resolved claim artifacts, including
  Lean files, replay scripts, JSON reports, CSV tables, and result notes.
- `resources/selected_records.md` lists each selected record with its local
  evidence paths.

## Checked External Sources

LLL, Coppersmith, continued-fraction factoring, quadratic sieve, May's RSA
lattice thesis, and Boneh's RSA attack survey were checked against primary or
standard listings.

## Excluded Claims

- No GNFS tuning or leaderboard comparison is made.
- No unsupported small-root success is claimed.
- No relation count, digest, or rank summary is treated as a retained witness.
