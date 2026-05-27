# Novelty Review: Factor-Certificate and Multiplier Control Surfaces

Date: 2026-05-27

## Review Method

I used the local resource pack and original evidence tree first, then performed live web/source searches for exact artifact names and broader nearby phrases.

Local sources checked:

- `resources/manifest.json`
- `resources/evidence_index.json`
- `resources/graph_slice.json`
- `resources/manuscript_outline.md`
- `resources/selected_records.md`
- Original artifact directories under `/home/ubuntu/Projects/prime_factorization/rsa_factorization/`

Live searches run:

- `"proof-carrying" certificate source mutation agreement controls RSA factorization certificates`
- `"Multiplier Congruence Certificate Transfer" "squareCongruenceMulLeftTransfer"`
- `"Factor Certificate Source Union Lean Guard"`
- `"certificate_multiplier_controls"`
- `RSA factorization certificate gcd square congruence x^2 y^2 mod N factor certificate`
- `"square congruence" gcd factorization certificate RSA`
- `Lean theorem prover mathematical formalization official Lean 4 paper`
- `RSA public key cryptosystem original paper factorization`

Live source refresh on 2026-05-27:

- Exact artifact-name searches for `certificate_multiplier_controls`,
  `squareCongruenceMulLeftTransfer`, and `Factor Certificate Source Union Lean
  Guard` returned no obvious public duplicate of the local package. This is
  only a negative web-search signal, not proof of global novelty.
- Standard-source checks used the RSA original paper
  (`https://people.csail.mit.edu/rivest/Rsapaper.pdf`), the Handbook of
  Applied Cryptography page (`https://cacr.uwaterloo.ca/hac/`), Shoup's number
  theory book page (`https://shoup.net/ntb/`), Necula/Lee proof-carrying-code
  material hosted by USENIX, and the Lean project site
  (`https://lean-lang.org/`). These support the manuscript's background
  framing, not a new cryptanalytic claim.

## Standard Background

The following are standard and are not claimed as novel:

- RSA as a public-key cryptosystem based on the difficulty of factoring suitably generated products of large primes.
- Congruences of squares as a route to nontrivial factors through `gcd(x-y,N)` or `gcd(x+y,N)`.
- Proof-carrying-code style verification as a general systems pattern.
- Lean as an interactive theorem prover suitable for checking formal artifacts.

## Local Novelty Claimed

The manuscript claims only a local artifact contribution:

1. A portfolio-specific control surface for supplied multiplier and factor-certificate rows.
2. A checked separation between `k*N` square-congruence transfer and nontrivial gcd branch evidence.
3. Finite source gates that distinguish supplied public rows, verification-only rows, private/factor-seeded rows, endpoint-payload rows, and unsupported public claims.
4. Mutation and splice suites showing that named local malformed or mixed rows fail closed under the recorded validators.

Exact artifact-name searches did not show obvious public duplicates for `squareCongruenceMulLeftTransfer`, `Factor Certificate Source Union Lean Guard`, or `certificate_multiplier_controls`. This supports only the weak statement that the package appears specific to the local portfolio; it does not establish broad literature novelty.

## Novelty Not Claimed

The paper does not claim:

- a new factoring algorithm;
- a faster congruence-of-squares method;
- a new RSA attack;
- a general theorem about all certificate systems;
- a general formalization of RSA factorization in Lean;
- public recovery of factors from private, factor-seeded, or retained verification-only rows.

## Risk Assessment

The duplicate risk is moderate because the mathematical kernels are standard and the proof-carrying framing is long-established. The defensible novelty is the exact local composition of manifests, Lean surfaces, and mutation controls. The paper therefore uses phrases such as "local artifact package," "bounded finite replay," and "portfolio-specific control surface" rather than "new theory" or "new RSA method."
