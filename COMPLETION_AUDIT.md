# Completion Audit

Date: 2026-05-27 UTC.

## Objective Restated

Create a new GitHub repository containing one folder per completed paper. Each
paper folder should contain a written LaTeX manuscript, sources, demos, proofs,
resources, source checks, and novelty vetting. The public HTML hub should link
to the completed documents and the repository.

## Prompt-to-Artifact Checklist

| Requirement | Evidence |
| --- | --- |
| New GitHub repository | `https://github.com/Tahlor/rsa-factorization-paper-portfolio`, branch `main`; `git ls-remote origin refs/heads/main` verified the pushed branch |
| One folder per paper | `papers/certificate_multiplier_controls`, `papers/fermat_carry_gap_barriers`, `papers/lattice_coppersmith_barriers`, `papers/source_interval_contracts`, `papers/cross_family_controls` |
| One written LaTeX document per paper | Each folder has `paper.tex` and a built `paper.pdf` |
| Sources included and checked | Each folder has `references.bib`, `source_audit.md`, and `novelty_review.md`; bibliography keys were verified by `scripts/verify_package.py`; each codexx-v5 worker refreshed source/novelty notes; external bibliography URLs and DOI/Crossref endpoints were probed on 2026-05-27 UTC |
| Demos included | Each folder has at least one runnable Python demo under `demos/`; all demos were run successfully |
| Proofs included | Each folder has `proofs/proof_summary.md`; selected folders also include representative Lean proof files copied from source artifacts |
| Resources included | Each folder has `resources/manifest.json`, `resources/evidence_index.json`, `resources/graph_slice.json`, `resources/selected_records.md`, `resources/selected_evidence/`, and `resources/claim_artifacts/` |
| Oversized resources handled | One 207 MB copied CSV exceeded GitHub normal file-size limits and is recorded in `papers/certificate_multiplier_controls/resources/pruned_artifacts/OVERSIZED_ARTIFACTS.md` with its original local path |
| Pedagogical undergraduate style | Each manuscript defines core terms, motivates the result, states exclusions, and separates standard background from local claims |
| Novelty vetting before promotion | Each folder has `novelty_review.md`; final codexx-v5 workers performed per-paper live-source novelty refreshes; claims were weakened to local artifact-boundary claims where broader novelty was not justified |
| HTML page links | `/home/ubuntu/Projects/webapps/hub/rsa-factorization-papers/index.html` links to the GitHub repo and every paper PDF/folder; `/home/ubuntu/Projects/webapps/hub/index.html` links to that page |
| Build gate | `make` completed successfully and produced all five PDFs |
| Package verifier | `python3 scripts/verify_package.py` returned `OK: verified 5 paper packages` |

## Codexx-v5 Worker Requirement

Five initial `codexx-v5 exec` workers were launched with disjoint paper write
scopes and failed before editing because the upstream account returned the
usage-limit error documented in `worker_logs/codexx_v5_attempts.md`. In the
final continuation, `codexx-v5 exec` became usable again. One successful
codexx-v5 worker then audited and revised each paper folder with disjoint write
scope:

- `certificate_multiplier_controls`: `019e6858-76a8-74f1-b8bb-af513c7f679a`
- `fermat_carry_gap_barriers`: `019e6858-7007-78b2-bc5d-ce8d9c8c1897`
- `lattice_coppersmith_barriers`: `019e6858-7745-7c52-9cee-8deca3c45433`
- `source_interval_contracts`: `019e6858-7773-7f52-9541-a045bfd1c965`
- `cross_family_controls`: `019e6858-756e-7721-b60b-a2677f900166`

## Final Verification Commands

```sh
make
python3 scripts/verify_package.py
for demo in papers/*/demos/*.py; do python3 "$demo" >/tmp/demo.out || exit 1; done
```

All three checks passed on 2026-05-27 UTC.

## Source-Link Verification

The bibliography audit checked both internal citation coverage and external
link reachability. The package verifier confirmed that every LaTeX citation key
is present in the corresponding `references.bib`. A separate URL/DOI probe over
the unique bibliography links returned HTTP 200 for the public source URLs,
Springer/IACR/arXiv/AMS/Lean targets, HAC, Shoup's book page, and the
MIT-hosted RSA PDF.

The IEEE DOI `10.1109/18.54902` returned a transient HTTP 502 from `doi.org`,
and the two ACM DOI URLs `10.1145/357980.358017` and `10.1145/263699.263712`
returned HTTP 403 from this host when fetched directly. Crossref metadata
lookups for all three DOIs returned HTTP 200, so the audit treats them as
resolvable DOI metadata with publisher/access-gateway limitations rather than
invalid references.
