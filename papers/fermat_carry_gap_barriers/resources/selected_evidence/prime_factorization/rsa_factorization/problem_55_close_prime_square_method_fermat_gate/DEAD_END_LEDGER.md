# Dead-End Ledger

## 2026-05-22 - P055-W01 close-prime square-method gate

Result type: useful bounded negative result.

The first artifact checked five deterministic close-prime prime semiprime toy
families against exact Fermat first-success offsets and P025-style lower-bound
evidence. The recurrence `D_k = (ceil_sqrt(N) + k)^2 - N` was Fermat replay on
all rows. The predictive `x`-scan used predeclared public ranges, did not seed
from hidden factor data, and did not beat inclusive Fermat replay on candidate
count.

Decision basis: no strict certified reduction survived the gate, and no
hidden-factor-dependent mode is promoted. This supports manager closure as
Fermat-equivalent/no-strict-reduction rather than a follow-up invariant
isolation order.

Manager closure 2026-05-22T07:38:34Z: closed P055 on this basis. The scheduler
should rely on the researcher backlog to refill the active slot with a distinct
RSA-specific route.
