# Demos and Local Checks

The original proof and replay jobs live under
`/home/ubuntu/Projects/prime_factorization`.  This paper folder includes a
small verifier for the package itself:

```bash
python3 demos/check_audit_paths.py
```

It checks two things:

- every citation key used by `paper.tex` appears in `references.bib`;
- every audited `prime_factorization/...` local evidence path in
  `source_audit.md` exists under `/home/ubuntu/Projects/prime_factorization`.

Representative upstream commands are listed in `source_audit.md`; rerunning all
of them requires Lean and the original project environment.
