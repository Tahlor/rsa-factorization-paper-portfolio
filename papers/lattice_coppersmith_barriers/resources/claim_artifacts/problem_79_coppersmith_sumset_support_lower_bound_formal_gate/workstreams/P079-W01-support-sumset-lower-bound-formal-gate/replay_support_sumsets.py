#!/usr/bin/env python3
"""Replay selected P057 support/sumset rows for P079-W01.

The replay is deterministic and CPU-local.  It reads the stored P057-W01 JSON
report, recomputes finite exponent support metrics from the support vectors,
and optionally updates the P079 artifact manifest with SHA256 digests.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from itertools import product
from pathlib import Path
from typing import Any


WORK_ORDER_ID = "P079-W01-support-sumset-lower-bound-formal-gate"
PROBLEM_ID = "problem_79"
PROBLEM_DIR = Path("problem_79_coppersmith_sumset_support_lower_bound_formal_gate")
WORKSTREAM_DIR = PROBLEM_DIR / "workstreams" / WORK_ORDER_ID
SOURCE_REPORT = Path(
    "problem_57_coppersmith_sumset_monomial_budget_gate/workstreams/"
    "P057-W01-sumset-monomial-budget-audit/sumset_monomial_budget_audit_report.json"
)
RESULT_JSON = WORKSTREAM_DIR / "support_sumset_replay_result.json"
LEAN_FILE = WORKSTREAM_DIR / "SupportSumsetLowerBound.lean"
SCRIPT_FILE = WORKSTREAM_DIR / "replay_support_sumsets.py"
RESULT_MD = WORKSTREAM_DIR / "RESULT.md"
MANIFEST = PROBLEM_DIR / "artifacts" / "manifest.json"

SELECTED_ROWS = [
    "known_low_bits_p_univariate",
    "sqrt_factor_offsets_rs",
    "residue_lifted_fermat_with_external_rho",
    "synthetic_declared_independent_source_accounting_control",
    "P020_gap_mod_257_external_source",
    "P020_public_sum_gap_identity",
    "P020_midpoint_interval_leak",
]


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def vector_sum(vectors: tuple[tuple[int, ...], ...]) -> tuple[int, ...]:
    width = len(vectors[0])
    return tuple(sum(vec[i] for vec in vectors) for i in range(width))


def sumset(support: list[tuple[int, ...]], arity: int) -> set[tuple[int, ...]]:
    return {vector_sum(combo) for combo in product(support, repeat=arity)}


def normalize_support(raw_support: list[list[int]], row_name: str) -> list[tuple[int, ...]]:
    support = [tuple(int(x) for x in vec) for vec in raw_support]
    if not support:
        return support
    width = len(support[0])
    ragged = [vec for vec in support if len(vec) != width]
    if ragged:
        raise ValueError(f"{row_name}: ragged support vector widths")
    return support


def replay() -> dict[str, Any]:
    source = json.loads(SOURCE_REPORT.read_text())
    rows_by_name = {row["name"]: row for row in source["rows"]}
    missing = [name for name in SELECTED_ROWS if name not in rows_by_name]

    result_rows: list[dict[str, Any]] = []
    mismatch_count = 0

    if not missing:
        for name in SELECTED_ROWS:
            row = rows_by_name[name]
            metrics = row["support_metrics"]
            support = normalize_support(metrics["support"], name)
            support_set = set(support)
            pair = sumset(support, 2) if support else set()
            triple = sumset(support, 3) if support else set()
            observed = {
                "support_size": len(support_set),
                "pair_sumset_size": len(pair),
                "triple_sumset_size": len(triple),
            }
            expected = {
                "support_size": int(metrics["support_size"]),
                "pair_sumset_size": int(metrics["pair_sumset_size"]),
                "triple_sumset_size": int(metrics["triple_sumset_size"]),
            }
            mismatches = {
                key: {"expected": expected[key], "observed": observed[key]}
                for key in expected
                if expected[key] != observed[key]
            }
            mismatch_count += len(mismatches)
            duplicate_support = len(support) != len(support_set)
            result_rows.append(
                {
                    "name": name,
                    "variables": row.get("variables", []),
                    "p057_decision_label": row.get("decision", {}).get("label"),
                    "source_class": row.get("source_class"),
                    "taxonomy_class": row.get("taxonomy_class"),
                    "support_size": observed["support_size"],
                    "pair_sumset_size": observed["pair_sumset_size"],
                    "triple_sumset_size": observed["triple_sumset_size"],
                    "duplicate_support": duplicate_support,
                    "duplicate_support_status": "has_duplicates"
                    if duplicate_support
                    else "duplicate_free",
                    "nonempty_support": bool(support),
                    "mismatch_status": "pass" if not mismatches else "fail",
                    "mismatches": mismatches,
                }
            )

    status = "pass" if not missing and mismatch_count == 0 and len(result_rows) >= 6 else "fail_closed"
    return {
        "artifact": WORK_ORDER_ID,
        "problem_id": PROBLEM_ID,
        "source_report": str(SOURCE_REPORT),
        "selected_row_names": SELECTED_ROWS,
        "missing_selected_rows": missing,
        "selected_rows_replayed": len(result_rows),
        "metric_mismatch_count": mismatch_count,
        "replay_status": status,
        "rows": result_rows,
        "lean_artifact": {
            "path": str(LEAN_FILE),
            "checked_theorem_names": [
                "P079.support_card_le_pair_sumset_card",
                "P079.support_card_le_triple_sumset_card",
            ],
            "row_instantiations": [
                "P079.p020_public_pair_lower_bound",
                "P079.p020_public_triple_lower_bound",
                "P079.p020_gap_declared_pair_lower_bound",
                "P079.p020_gap_declared_triple_lower_bound",
            ],
        },
        "claim_boundary": (
            "Finite support/sumset accounting for named P057 rows only; no lattice "
            "follow-up, root recovery, ordinary-RSA leakage, or RSA break is claimed."
        ),
    }


def write_result_json() -> dict[str, Any]:
    result = replay()
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    return result


def update_manifest() -> None:
    write_result_json()
    manifest = json.loads(MANIFEST.read_text()) if MANIFEST.exists() else {}
    artifacts = [
        artifact
        for artifact in manifest.get("artifacts", [])
        if artifact.get("work_order_id") != WORK_ORDER_ID
    ]
    output_paths = [SCRIPT_FILE, RESULT_JSON, LEAN_FILE, RESULT_MD]
    artifacts.append(
        {
            "work_order_id": WORK_ORDER_ID,
            "description": "P079-W01 finite support/sumset replay and Lean lower-bound gate outputs.",
            "command_lines": [
                f"python3 {SCRIPT_FILE} --self-test",
                f"python3 {SCRIPT_FILE} --update-manifest",
                f"lean {LEAN_FILE}",
                f'rg -n "s[o]rry|adm[i]t|ax[i]om|uns[a]fe" {WORKSTREAM_DIR}',
                f"python3 -m json.tool {RESULT_JSON} >/dev/null",
                f"python3 -m json.tool {MANIFEST} >/dev/null",
            ],
            "parameters": {"selected_p057_rows": SELECTED_ROWS},
            "outputs": [
                {
                    "path": str(path),
                    "sha256": sha256_file(path),
                    "bytes": path.stat().st_size,
                }
                for path in output_paths
                if path.exists()
            ],
        }
    )
    manifest.update({"problem": PROBLEM_ID, "artifacts": artifacts})
    MANIFEST.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true", help="run replay and write compact JSON")
    parser.add_argument("--update-manifest", action="store_true", help="run replay and update manifest")
    args = parser.parse_args()

    if args.update_manifest:
        update_manifest()
    else:
        result = write_result_json()
        if result["replay_status"] != "pass":
            print(json.dumps(result, indent=2, sort_keys=True))
            return 1

    result = json.loads(RESULT_JSON.read_text())
    print(
        f"{result['replay_status']}: replayed={result['selected_rows_replayed']} "
        f"metric_mismatches={result['metric_mismatch_count']} "
        f"missing={len(result['missing_selected_rows'])}"
    )
    return 0 if result["replay_status"] == "pass" else 1


if __name__ == "__main__":
    raise SystemExit(main())
