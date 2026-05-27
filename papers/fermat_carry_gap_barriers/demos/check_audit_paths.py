#!/usr/bin/env python3
"""Check citation keys and audited local evidence paths for this paper."""

from __future__ import annotations

import re
import sys
from pathlib import Path


PAPER_DIR = Path(__file__).resolve().parents[1]
EVIDENCE_ROOT = Path("/home/ubuntu/Projects/prime_factorization")


def citation_keys(tex: str) -> set[str]:
    keys: set[str] = set()
    for match in re.finditer(r"\\cite(?:[a-zA-Z]*)?(?:\[[^\]]*\]){0,2}\{([^}]+)\}", tex):
        for key in match.group(1).split(","):
            if key.strip():
                keys.add(key.strip())
    return keys


def bib_keys(bib: str) -> set[str]:
    return set(re.findall(r"@\w+\s*\{\s*([^,\s]+)", bib))


def audited_paths(audit: str) -> set[Path]:
    paths: set[Path] = set()
    for raw in re.findall(r"`([^`]*prime_factorization/[^`]*)`", audit):
        if raw.startswith("/home/ubuntu/Projects/prime_factorization/"):
            paths.add(Path(raw))
        elif raw.startswith("prime_factorization/"):
            paths.add(EVIDENCE_ROOT.parent / raw)
    return paths


def main() -> int:
    tex = (PAPER_DIR / "paper.tex").read_text(encoding="utf-8")
    bib = (PAPER_DIR / "references.bib").read_text(encoding="utf-8")
    audit = (PAPER_DIR / "source_audit.md").read_text(encoding="utf-8")

    used = citation_keys(tex)
    defined = bib_keys(bib)
    missing_citations = sorted(used - defined)
    unused_definitions = sorted(defined - used)

    paths = audited_paths(audit)
    missing_paths = sorted(str(path) for path in paths if not path.exists())

    print(f"citation_keys_used={len(used)}")
    print(f"bib_keys_defined={len(defined)}")
    print(f"unused_bib_keys={len(unused_definitions)}")
    print(f"audited_local_paths={len(paths)}")
    print(f"missing_audited_paths={len(missing_paths)}")

    if missing_citations:
        print("missing citation keys:")
        for key in missing_citations:
            print(f"  {key}")
    if missing_paths:
        print("missing audited paths:")
        for path in missing_paths:
            print(f"  {path}")

    return 1 if missing_citations or missing_paths else 0


if __name__ == "__main__":
    sys.exit(main())
