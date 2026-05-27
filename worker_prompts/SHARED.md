# Shared Worker Instructions

You are one of several codexx-v5 paper-writing workers. You are not alone in
the repository: other workers may edit different `papers/<paper_id>/` folders.
Do not edit, rename, delete, or reformat another paper folder. Do not revert
changes made by others.

Repository: `/home/ubuntu/Projects/rsa-factorization-paper-portfolio`
Original evidence root: `/home/ubuntu/Projects/prime_factorization`

Your write scope is exactly your assigned `papers/<paper_id>/` directory. You
may read `source_handoff/`, the original evidence root, and repo-level build
files.

Produce a complete paper package for your assigned paper:

1. `paper.tex`: a precise, pedagogical LaTeX manuscript. Write for an
   undergraduate math student: define terms technically and intuitively, recall
   relevant fundamental theorems before using them, motivate why each boundary
   matters, and avoid unnecessary jargon. Keep claims conservative and tied to
   checked local evidence.
2. `references.bib`: BibTeX entries for every cited source. Use reliable
   primary or standard sources when possible.
3. `source_audit.md`: list promoted claims, the exact local artifacts that
   support them, commands when available, and any claims deliberately excluded.
4. `novelty_review.md`: before promoting claims, vet novelty using local
   manifests and live web/source search. State what appears novel, what is
   standard background, and what is not claimed. If novelty cannot be fully
   verified, say so and weaken the manuscript claim.
5. `proofs/`: add a proof summary and copy or reference representative proof
   artifacts used by the paper.
6. `demos/`: add demo/fixture notes or scripts that a reader can run, copying
   small representative fixtures when useful.
7. Keep the existing `resources/` files and add lightweight summaries if they
   help the reader.

Mandatory quality gates:

- Run `latexmk -pdf -interaction=nonstopmode -halt-on-error -cd papers/<paper_id>/paper.tex`.
- Check that every citation key used in `paper.tex` appears in `references.bib`.
- Check that every local promoted result has a path in `source_audit.md`.
- Do not claim a new RSA factoring algorithm, practical RSA break, hidden
  private leakage discovery, asymptotic speedup, or factor recovery beyond the
  explicitly checked local contracts.
- End your final response with changed file paths and verification commands.
