# Novelty Review

Checked on: 2026-05-27

## Literature Boundary

The number theory is standard: congruences, Chinese remaindering, Euler's
function, Carmichael-style information, and interval checking. These are
background, not claimed as new. Live checks used the RSA paper
(`https://people.csail.mit.edu/rivest/Rsapaper.pdf`), HAC
(`https://cacr.uwaterloo.ca/hac/`), Shoup
(`https://shoup.net/ntb/`), and IACR's Coppersmith record
(`https://www.iacr.org/cryptodb/data/paper.php?pubkey=2167`) as standard
sources.

## What Appears Novel Locally

The local contribution is the contract vocabulary and evidence packaging that
keeps interval, residue, modular-square-root, discriminant, and phi/lambda
summaries from being promoted without their source and endpoint theorem. A
live search for the exact title `Source, Interval, and Endpoint Contract
Barriers` did not identify an existing paper with that title. Searches for the
phrases `source contract RSA interval residue discriminant phi lambda`,
`endpoint theorem RSA interval factoring`, and `public endpoint table RSA
factor` found standard RSA/CRT, API, and unrelated endpoint material rather
than the local source-contract packaging.

This is not a complete novelty proof. The manuscript therefore says the
packaging appears novel locally and keeps the claim at the level of a
conservative portfolio-evidence method, not a new factoring algorithm or new
number-theoretic theorem.

## What Is Not Claimed

The manuscript does not claim that public summaries alone factor RSA. It does
not claim hidden leakage discovery. It states a conservative verification and
quarantine rule for the copied portfolio artifacts.
