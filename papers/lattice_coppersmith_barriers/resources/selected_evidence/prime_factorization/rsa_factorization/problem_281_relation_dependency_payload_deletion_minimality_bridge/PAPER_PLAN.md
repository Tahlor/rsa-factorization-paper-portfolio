# Paper Plan

## Target Shape

Appendix potential: relation-dependency payload deletion minimality. A non-specialist abstract can say dependency-mask or replay metadata is not a factor relation after payload deletion unless retained endpoint or replay payload evidence remains, and the finite cases are proof-checked.

## Core Claim

Checked claim `P281-W01-C01-relation-payload-deletion-minimality-bridge`: over
the named finite P234/P248/P268 relation-dependency replay/payload artifacts, a
dependency mask or replay metadata is not endpoint evidence after
replay-payload deletion unless retained replay payload or retained endpoint
payload evidence remains; unsupported dependency claims and
endpoint-permission-denied rows fail closed.

## Baseline

P234 mutation suite, P248 replay/payload Lean guard, and P268 independent
verifier. P281 must not restate those artifacts wholesale; it should add only a
minimality bridge vocabulary and proof surface.

## Figure/Table/Theorem Plan

- Compact constructor mapping table from P234 mutation families and P248 guard
  labels into P281 constructors.
- Lean theorem: supported iff retained replay payload or retained endpoint
  payload is present and no deletion/permission-denial constructor forces
  failure.
- Negative-control theorems for dependency-mask-only, replay-payload-deleted,
  unsupported-dependency-claim, and endpoint-permission-denied rows.
- Positive-control theorems for retained replay payload and retained endpoint
  payload rows.

## Reviewer Risks

- Duplication risk: P248 already proves the broader guard, and P268 already
  verifies it independently. W01 must identify the precise theorem names and
  constructor vocabulary that are new or deprecate the bridge as subsumed.
- Scope risk: the bridge is finite and local to named replay/payload artifacts;
  it does not generate relations, solve dependencies, recover factors, or imply
  practical RSA breakage.
- Evidence risk: any promoted claim requires Lean success without proof escapes
  or an exact fail-closed blocker.

## Final Placement

Use as appendix/footnote material under a broader relation-dependency boundary
section. No new solver thread is open for P281.
