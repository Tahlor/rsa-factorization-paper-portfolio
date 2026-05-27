# Working Paper

This draft is intentionally sparse until `CLAIMS.yaml` contains checked
evidence. Do not promote claims here unless they are tied to evidence or marked
as conjectural/work-in-progress.

## Manager Scope Note 2026-05-23

P227 is not a new factor search. The scoped artifact is a replay/triage refresh
over completed local reports only: P208, P214, P216, P217, and P219. The paper
value, if W01 passes, is a non-specialist evidence map showing which families
retain only source or policy evidence and which retain endpoint payload or
positive controls. Practical RSA breakage, public factor discovery, new
relation generation, Coppersmith/lattice/GNFS improvements, and remote/GPU work
are out of scope.

## W01 Evidence Note 2026-05-23

The W01 refresh artifact passed its self-test over the five named local reports.
It preserves exact source counts for P208, P214, P216, P217, and P219; keeps
allowed endpoint/control rows separate from public discovery; gives every denied
summarized source class a source-tied blocker reason; and reports
`unsupported_factor_claim_promoted_count=0`. This supports a bounded
section/appendix claim about endpoint-payload triage only, not a new
factorization method.

## Manager Closure Note 2026-05-23

Manager verification re-ran the self-test with manifest update at
2026-05-23T06:24:02Z and closed P227 as goal achieved. The usable paper claim is
the checked 28-row cross-family endpoint-payload barrier table: retained source,
recurrence, residue, policy, transfer, or mutation evidence remains blocked
without the endpoint payload/control required by the source report.
