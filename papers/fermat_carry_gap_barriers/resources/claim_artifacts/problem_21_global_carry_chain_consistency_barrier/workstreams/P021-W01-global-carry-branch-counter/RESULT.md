# P021-W01 Result: Global Carry-Chain Branch Counter

## Commands

- `python3 problem_21_global_carry_chain_consistency_barrier/workstreams/P021-W01-global-carry-branch-counter/global_carry_branch_counter.py --self-test`
- `python3 problem_21_global_carry_chain_consistency_barrier/workstreams/P021-W01-global-carry-branch-counter/global_carry_branch_counter.py --bits 24,32,40,48 --output problem_21_global_carry_chain_consistency_barrier/workstreams/P021-W01-global-carry-branch-counter/results.json`
- `python3 -m json.tool problem_21_global_carry_chain_consistency_barrier/workstreams/P021-W01-global-carry-branch-counter/results.json >/dev/null`

## Artifact

- `global_carry_branch_counter.py` implements a deterministic CPU-local exact
  integer schoolbook carry-prefix counter. Traversal uses only public `N`,
  balanced equal factor bit-length bounds, odd-factor constraints, and top-bit
  constraints. Generated factors are used only for sample construction and
  post-run singleton agreement checks.
- `results.json` records two deterministic balanced odd semiprime samples at
  each total bit size 24, 32, 40, and 48.

## Assumptions

Samples use equal factor bit lengths `total_bits / 2`, deterministic seeds, and
generated odd primes whose product has the requested total bit length. The
state space is labeled: `(p, q)` and `(q, p)` are distinct leaves unless their
bit patterns coincide. The 40-bit and 48-bit runs use the recorded CPU-local
cutoff of 250,000 live states, yielding lower bounds rather than exact full
branch counts.

## Result Table

| bits | sample | seed | N | branch count | kind | live/leaves | forced nonpublic | contradictions | runtime s | complete | singleton agreement | naive labeled baseline |
|---:|---|---:|---:|---:|---|---:|---:|---:|---:|---|---|---:|
| 24 | bits24_sample0 | 21002400 | 9271567 | 2989 | exact | 2 | 0.400 | 3068 | 0.016 | true | true | 1048576 |
| 24 | bits24_sample1 | 21002401 | 10932347 | 3171 | exact | 2 | 0.400 | 3068 | 0.015 | true | true | 1048576 |
| 32 | bits32_sample0 | 21003200 | 2674692557 | 49455 | exact | 2 | 0.500 | 49148 | 0.316 | true | true | 268435456 |
| 32 | bits32_sample1 | 21003201 | 2856312821 | 49193 | exact | 2 | 0.643 | 49148 | 0.316 | true | true | 268435456 |
| 40 | bits40_sample0 | 21004000 | 1048686537781 | 524287 | cutoff lower bound | 262144 | 0.000 | 524286 | 4.020 | false | true | 68719476736 |
| 40 | bits40_sample1 | 21004001 | 809581613213 | 524287 | cutoff lower bound | 262144 | 0.000 | 524286 | 3.976 | false | true | 68719476736 |
| 48 | bits48_sample0 | 21004800 | 201414980158433 | 524287 | cutoff lower bound | 262144 | 0.000 | 524286 | 4.008 | false | true | 17592186044416 |
| 48 | bits48_sample1 | 21004801 | 201195919944247 | 524287 | cutoff lower bound | 262144 | 0.000 | 524286 | 4.005 | false | true | 17592186044416 |

## Baselines

The naive balanced labeled split count is `2^(2m-4)` for `m`-bit odd factors
with public top bits. It is included per row in `results.json` and summarized
above. The width-1 baseline recorded in the JSON includes the public
single-column column-1 option count and the same bound-only labeled assignment
count.

P008-W04 remains a local-window negative baseline only: it proves all-width
local WECP-w ambiguity for exact local schoolbook windows and does not settle
this global carry-chain traversal. W01 tests a distinct global prefix state
space; the 40-bit and 48-bit cutoff rows show branch growth without nonpublic
singleton forcing at the cutoff.

## Bounded Outcome

The W01 positive continuation metric is met only in the bounded sense stated in
the work order: every deterministic sample at the adjacent 24-bit and 32-bit
sizes completed exactly, had at least 25 percent nonpublic forced-bit fraction,
and recorded no singleton mismatch against the generated factors. This is a
small-instance continuation signal for the implemented public global
carry-prefix counter.

The larger 40-bit and 48-bit rows do not extend that positive result. Under the
recorded CPU-local cutoff, both sizes reach 262,144 live states after 19
processed columns and record zero nonpublic forced-bit fraction. These rows are
branch-growth evidence and should be treated as the main reviewer risk for any
stronger claim.

## Claim Boundary

This result is limited to the named deterministic generated balanced semiprime
samples, the implemented labeled schoolbook carry-prefix state space, and the
recorded CPU-local cutoffs. It is not a practical RSA factoring claim, not a
SAT/SMT benchmark, not GNFS tuning evidence, not a Coppersmith claim, and not a
theorem about all semiprimes or all possible global carry propagation rules.

## Pass/Fail Criteria

Pass: the self-test passed, the required JSON table covers 24, 32, 40, and 48
total bits with branch, forced-bit, contradiction, runtime, correctness, and
baseline fields, and the bounded W01 outcome is stated without claiming more
than the artifact verifies.
