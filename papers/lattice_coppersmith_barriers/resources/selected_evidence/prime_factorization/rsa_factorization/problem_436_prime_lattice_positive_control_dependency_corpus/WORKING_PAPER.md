# Working Paper

## Positive-Control Dependency Corpus

P436-W01 provides a finite CPU-local positive-control companion for the
prime-lattice relation-dependency barrier line. The artifact generates 24 toy
RSA-style semiprime rows across six fixed moduli. Each row includes an ordered
two-relation stream, dependency vector, factor-base factorization payloads,
parity payloads, aggregate square-congruence fields, gcd-minus and gcd-plus
endpoints, a selected nontrivial factor, and a cofactor. The verifier accepts
all 24 positive-control rows.

The same verifier rejects 144 one-field deletion controls across the six
required payload families. The checked counters record zero deleted-payload
factor promotions, zero relation-stream missing acceptances, zero
dependency-vector missing acceptances, zero parity-payload missing acceptances,
zero invented row identities, and zero unsupported factor claims.

This evidence is deliberately toy-scale. It shows the certificate shape and
fail-closed behavior for fixed generated fixtures; it does not claim practical
RSA factorization, relation generation for real RSA moduli, smoothness yield,
asymptotic speed-up, hidden leakage, lattice/CVP/GNFS progress, or public-N
factor recovery beyond the named toy rows.
