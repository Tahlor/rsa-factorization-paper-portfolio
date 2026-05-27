# Paper Plan

## Target Shape

Section potential: a public/private factor-certificate control suite. A non-specialist abstract can say a certificate may verify a factor when it carries a public endpoint payload, but private-seeded provenance and schema-invalid rows are not evidence that a public RSA modulus was factored.

## Core Claim

Checked claim: the finite retained W01 mutation suite over P011
factor-certificate fixtures rejects schema-invalid, private-seeded-only,
endpoint-payload-missing, and unsupported-public-claim rows from
public-discovery status unless endpoint payload and public-discovery provenance
are explicitly present.

## Baseline

P011 proof-carrying certificate fixtures, P102 factor-seeded provenance labels,
P186 row-level public-discovery control matrix, and P202 taxonomy/control Lean
bridge.

## Figure/Table/Theorem Plan

- Table: W01 now provides mutation id, source fixture, mutation operator, schema validity,
  certificate family, endpoint payload flag, private-seeded flag,
  public-discovery flag, unsupported-public-claim flag, and final verdict.
- Guard summary: W01 now reports schema-invalid acceptances, private-seeded-only public
  discoveries, public claims without endpoint payload, and unsupported public
  claims.
- No Lean theorem is required for W01; P202 remains the formal taxonomy baseline.

## Reviewer Risks

- The suite must not invent factor evidence or hidden seed fields.
- A valid certificate only verifies a supplied factor; it is not public discovery
  unless the retained endpoint/provenance controls support that label.
- Mutations are finite fixtures, not a general proof over all certificate formats.

## Closure

W01 satisfies the problem success metric and is suitable as a section-level
empirical control table. No additional worker order is planned unless a future
paper draft needs editorial packaging, not new RSA-factorization evidence.
