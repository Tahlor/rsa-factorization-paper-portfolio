# Demos

Run from the repository root:

```bash
python3 papers/certificate_multiplier_controls/demos/check_local_claims.py
```

The script checks that this paper's resource pack has the expected selected
record counts, that representative copied Lean files are present, and that key
JSON reports in the original evidence root still contain the counts quoted by
the manuscript.

The script is a paper-level smoke test. It does not replace the original Lean
checks or workstream replay commands listed in `source_audit.md`.
