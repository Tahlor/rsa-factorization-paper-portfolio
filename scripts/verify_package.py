#!/usr/bin/env python3
"""Verify the paper portfolio package contract."""

from __future__ import annotations

import re
import sys
from pathlib import Path


PAPERS = [
    "certificate_multiplier_controls",
    "fermat_carry_gap_barriers",
    "lattice_coppersmith_barriers",
    "source_interval_contracts",
    "cross_family_controls",
]


def citation_keys(tex: str) -> set[str]:
    keys: set[str] = set()
    for match in re.findall(r"\\cite\{([^}]+)\}", tex):
        keys.update(key.strip() for key in match.split(",") if key.strip())
    return keys


def bib_keys(bib: str) -> set[str]:
    return set(re.findall(r"@\w+\{([^,]+),", bib))


def require(condition: bool, message: str, failures: list[str]) -> None:
    if not condition:
        failures.append(message)


def main() -> int:
    root = Path(__file__).resolve().parents[1]
    failures: list[str] = []
    for paper_id in PAPERS:
        paper = root / "papers" / paper_id
        require(paper.is_dir(), f"{paper_id}: missing paper directory", failures)
        for rel in [
            "paper.tex",
            "paper.pdf",
            "references.bib",
            "source_audit.md",
            "novelty_review.md",
            "proofs/proof_summary.md",
            "resources/manifest.json",
            "resources/evidence_index.json",
            "resources/graph_slice.json",
            "resources/selected_records.md",
        ]:
            require((paper / rel).is_file(), f"{paper_id}: missing {rel}", failures)

        demos = list((paper / "demos").glob("*.py"))
        require(bool(demos), f"{paper_id}: no Python demo script", failures)

        selected_evidence = list((paper / "resources" / "selected_evidence").rglob("*"))
        selected_files = [path for path in selected_evidence if path.is_file()]
        require(bool(selected_files), f"{paper_id}: no copied selected evidence files", failures)

        claim_artifacts = list((paper / "resources" / "claim_artifacts").rglob("*"))
        claim_files = [path for path in claim_artifacts if path.is_file()]
        require(bool(claim_files), f"{paper_id}: no copied claim artifacts", failures)

        tex = (paper / "paper.tex").read_text(encoding="utf-8")
        bib = (paper / "references.bib").read_text(encoding="utf-8")
        missing = citation_keys(tex) - bib_keys(bib)
        require(not missing, f"{paper_id}: missing bibliography keys {sorted(missing)}", failures)

        audit = (paper / "source_audit.md").read_text(encoding="utf-8")
        require("Excluded" in audit or "excluded" in audit, f"{paper_id}: audit lacks exclusions", failures)
        require("Evidence" in audit or "evidence" in audit, f"{paper_id}: audit lacks evidence", failures)

        novelty = (paper / "novelty_review.md").read_text(encoding="utf-8")
        require("not claim" in novelty.lower() or "not claimed" in novelty.lower(), f"{paper_id}: novelty review lacks non-claim boundary", failures)

    if failures:
        print("FAIL")
        for failure in failures:
            print(f"- {failure}")
        return 1
    print("OK: verified 5 paper packages")
    return 0


if __name__ == "__main__":
    sys.exit(main())
