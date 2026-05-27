# P012-W02 Result: Mixed-Radix Residue Semantics Barrier

## Artifact

This workstream adds:

- `PROOF_NOTE.md`
- `mixed_radix_semantics_check.py`
- `mixed_radix_semantics_check.json`

## Commands

```bash
python3 problem_12_independent_mixed_radix_leakage_thresholds/workstreams/P012-W02-mixed-radix-residue-semantics-barrier/mixed_radix_semantics_check.py
python3 -m json.tool problem_12_independent_mixed_radix_leakage_thresholds/workstreams/P012-W02-mixed-radix-residue-semantics-barrier/mixed_radix_semantics_check.json >/dev/null
```

## Checked Semantics

For unit residues `r mod m`, the checked formulas are:

- `gap_mod_m`: `r^2 + leak*r - N = 0 mod m`.
- `sum_mod_m`: `r^2 - leak*r + N = 0 mod m`.
- `p_mod_m_control`: the supplied odd residue is direct precision in `p mod m`.

Each allowed odd residue combines with `p mod 2^k` by CRT into one candidate
class modulo `2^k*m`, because all W01 odd moduli are coprime to `2^k`.

## Verification Result

The verifier recomputed allowed residue counts and candidate-space counts for
every W01 row.

- Rows checked: 1,125.
- Mismatches: 0.
- Source type coverage: 375 rows each for `gap_mod_m`, `sum_mod_m`, and
  `p_mod_m_control`.
- Odd moduli covered: `3, 5, 17, 257, 65537`.
- Bit sizes covered: `32, 48, 64, 80, 96`.
- W01 input SHA-256:
  `37f4ef898829e1dbcaf79b5bca539d69d0f19907b6af8e3565460977d4b7d7ae`.

## Claim Boundary

This artifact supports a bounded proof-semantics barrier for the W01 grid: the
tested explicit mixed-radix leaks provide finite CRT candidate classes for `p`,
not a demonstrated Coppersmith mechanism and not an ordinary-RSA factoring
mechanism.

The result is bounded to the W01 rows and formulas checked here. It is not an
asymptotic impossibility theorem, not a practical RSA break, and not a completed
lattice attack.

## Paper Impact and Recommendation

This sharpens the P012 negative result from a threshold catalogue into a checked
semantics barrier for the tested leakage sources. No specific non-speculative
RSA-factorization mechanism remains open inside this work order, so the
evidence-backed recommendation is to close P012 as a checked mixed-radix
leakage barrier/catalogue rather than open speculative Coppersmith or lattice
work.
