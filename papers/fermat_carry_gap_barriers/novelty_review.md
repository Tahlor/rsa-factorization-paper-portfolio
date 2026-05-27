# Novelty Review

Date: 2026-05-27.

This review uses the local manifest/evidence index plus live web search.  The
manuscript claim was weakened wherever novelty or scope could not be verified.

## Live Search Performed

Queries:

- `"Fermat, Square-Gap, Carry, and Mixed-Radix Barriers"`
- `"balanced-gap Fermat offset lower bound" RSA`
- `"mixed-radix leakage" "Coppersmith" RSA "public-N"`
- `"proof-carrying factor certificate kernel" RSA`
- `Fermat factorization method RSA close primes square gap barrier mixed radix leakage Coppersmith theorem`
- `Coppersmith small roots partial key exposure RSA bits known theorem`
- `Boneh Durfee Frankel RSA partial key exposure low bits high bits prime factors Coppersmith`
- `Lenstra Lenstra Lovasz factoring polynomials rational coefficients LLL Coppersmith original small solutions modular equations`
- `Coppersmith finding small solutions to small degree polynomials modulo integer journal 1996`
- `Coppersmith small solutions to polynomial equations and low exponent RSA vulnerabilities Journal of Cryptology 1997`

Sources checked:

- Bernstein and Heninger, FactHacks Fermat note:
  https://facthacks.cr.yp.to/fermat.html
- Gupta and Paul, "Revisiting Fermat's Factorization for the RSA Modulus":
  https://arxiv.org/abs/0910.4179
- Coppersmith, "Small Solutions to Polynomial Equations, and Low Exponent RSA
  Vulnerabilities":
  https://research.ibm.com/publications/small-solutions-to-polynomial-equations-and-low-exponent-rsa-vulnerabilities
- Boneh, Durfee, and Frankel partial key exposure abstract:
  https://theory.stanford.edu/~dabo/abstracts/bits_of_d.html
- Blomer and May, "New Partial Key Exposure Attacks on RSA":
  https://www.iacr.org/archive/crypto2003/27290027/27290027.pdf
- Lenstra, Lenstra, and Lovasz bibliographic record:
  https://eudml.org/doc/182903
- IACR CryptoDB Coppersmith univariate record:
  https://www.iacr.org/cryptodb/data/paper.php?pubkey=2167

The exact-title and named-local-artifact searches did not locate a matching
public paper or a matching priority claim in the top returned results.  The
results instead pointed to standard Fermat, Coppersmith, partial-key-exposure,
and proof-carrying-assurance material, so the manuscript keeps novelty limited
to local artifact packaging and audit boundaries.

## Standard Background, Not Claimed as Novel

- Fermat factorization and the difference-of-squares identity are classical.
- The observation that close RSA factors make Fermat-style methods fast is
  standard.
- LLL and Coppersmith-style small-root methods are standard lattice tools.
- Partial-key-exposure attacks on RSA are standard when enough independent
  secret information is available.
- CRT combination of compatible residues is standard elementary number theory.

## Local Material That Appears Distinctive

The local novelty is packaging and audit discipline, not a new factoring
algorithm:

- P025 gives a Lean-checked finite offset lower-bound certificate under
  explicit balanced-gap hypotheses and companion deterministic fixtures.
- P012 gives a row-by-row semantics replay for the particular supplied
  `gap_mod_m`, `sum_mod_m`, and `p_mod_m_control` mixed-radix grid.
- P092/P174/P152/P259/P222/P295 convert several source-policy distinctions
  into closed finite constructor vocabularies and Lean/checkable permission
  guards.
- P034 transfers retained multiplier rows to exact supplied factor-pair Fermat
  offset semantics and replays P017 retained rows with zero mismatches.
- P011 provides a proof-carrying verification kernel for supplied relation
  certificates, useful as an evidence boundary.

These are local artifact contributions.  They are not promoted as new
cryptanalytic capabilities.

## Claims Weakened After Review

- "Barriers" are stated as barriers inside the checked local artifacts, not as
  general lower bounds against all factoring algorithms.
- Mixed-radix rows are described as supplied side information, not public-N
  leakage.
- Coppersmith is discussed only as background and as a non-promoted follow-up
  gate in P012; the manuscript does not claim a lattice implementation or a
  lattice impossibility theorem.
- The Fermat and multiplier sections do not claim practical RSA factoring or
  a public close-prime detector.
- Manager scores and publication-lane labels are not used as proof evidence.

## Novelty Conclusion

The manuscript's defensible novelty is a conservative synthesis: a group of
local Lean certificates, deterministic replay tables, and source-policy guards
separates public predicates from supplied side information and retained
endpoint payloads.  The literature search did not justify promoting this to a
new RSA attack or to an asymptotic lower bound, so the paper is framed as a
negative-result and audit-boundary paper.
