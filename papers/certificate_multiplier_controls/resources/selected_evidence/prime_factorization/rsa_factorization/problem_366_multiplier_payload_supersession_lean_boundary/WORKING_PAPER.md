# Working Paper

This draft is intentionally sparse until `CLAIMS.yaml` contains checked
evidence. Do not promote claims here unless they are tied to evidence or marked
as conjectural/work-in-progress.

## W01 Appendix Result

Claim `P366-C01` is supported by
`workstreams/P366-W01-multiplier-supersession-lean-boundary/`. The artifact is a
mixed CPU-local replay and Std-only Lean boundary over the named local
P300/P241/P254/P224 multiplier payload/source evidence. It replays exactly 20
P300/P241 mapping rows once each: eight P219 mutation-family rows, four P224
retained positive-control rows, seven P224 denied bookkeeping rows, and one P227
summary row.

The replay preserves P300 gap counts `fully_superseded: 15` and
`out_of_scope_for_p300: 5`, with zero P241 mapping gaps, zero P254 verifier
gaps, zero certificate-coverage gaps, and zero source-path gaps. The Lean file
checks locally and proves a finite P300-level denial boundary for fully
superseded rows lacking retained endpoint support, including examples for
transfer-only, payload-deleted, source-policy-only, and unsupported multiplier
claim rows. Retained positive controls and the out-of-scope summary row are not
promoted as new factor evidence.

This is appendix material only. It does not assert multiplier search,
certificate discovery, relation generation, factor recovery, public or hidden
leakage, asymptotic speed-up, Coppersmith/lattice/GNFS progress, GPU or remote
compute relevance, paid API use, private credentials, bounties, leaderboards,
routine tuning, or practical RSA breakage.
