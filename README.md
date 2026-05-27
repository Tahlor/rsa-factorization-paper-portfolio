# RSA Factorization Paper Portfolio

This repository contains five paper folders distilled from the stopped
prime-factorization research run in
`/home/ubuntu/Projects/prime_factorization`.

Each folder is expected to contain:

- `paper.tex`: the written LaTeX manuscript.
- `references.bib`: checked bibliographic sources used by the manuscript.
- `novelty_review.md`: explicit claim vetting against known literature and the
  local evidence boundary.
- `source_audit.md`: source and evidence checks for promoted claims.
- `resources/`: copied publication manifests, graph slices, evidence indexes,
  and other context packs.
- `proofs/`: proof summaries or copied proof artifacts used in the text.
- `demos/`: reproducible scripts, fixtures, or demo notes.

The original publication handoff is also copied under `source_handoff/`. Build
all papers with:

```sh
make
```

The repository is initialized locally as a Git repository. The GitHub remote is
not configured here because the GitHub CLI is not installed in this environment.
