#!/usr/bin/env python3
"""Replay P126/P129 source-policy reports into the P152 constructor fixture."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import shutil
import subprocess
import sys
from collections import Counter
from pathlib import Path
from typing import Any


WORK_ORDER_ID = "P152-W01-source-policy-lean-bridge"
PROBLEM_ID = "problem_152"

WORKSTREAM_DIR = Path(__file__).resolve().parent
PROBLEM_DIR = WORKSTREAM_DIR.parents[1]
REPO_ROOT = WORKSTREAM_DIR.parents[2]

P126_PATH = Path(
    "problem_126_square_gap_fermat_source_policy_join_gate/"
    "workstreams/P126-W01-square-gap-fermat-source-policy-linter/"
    "source_policy_verdicts.json"
)
P129_PATH = Path(
    "problem_129_balance_ratio_phi_fermat_endpoint_boundary/"
    "workstreams/P129-W01-balance-phi-endpoint-boundary-linter/"
    "balance_phi_endpoint_boundary_report.json"
)
REPORT_PATH = (
    Path("problem_152_square_gap_source_policy_lean_bridge")
    / "workstreams/P152-W01-source-policy-lean-bridge/source_policy_lean_bridge_report.json"
)
SCRIPT_PATH = (
    Path("problem_152_square_gap_source_policy_lean_bridge")
    / "workstreams/P152-W01-source-policy-lean-bridge/source_policy_lean_bridge_fixture.py"
)
TABLE_PATH = (
    Path("problem_152_square_gap_source_policy_lean_bridge")
    / "workstreams/P152-W01-source-policy-lean-bridge/source_policy_lean_bridge_table.csv"
)
LEAN_PATH = (
    Path("problem_152_square_gap_source_policy_lean_bridge")
    / "workstreams/P152-W01-source-policy-lean-bridge/source_policy_permission_theorem.lean"
)
RESULT_PATH = (
    Path("problem_152_square_gap_source_policy_lean_bridge")
    / "workstreams/P152-W01-source-policy-lean-bridge/RESULT.md"
)
MANIFEST_PATH = Path("problem_152_square_gap_source_policy_lean_bridge/artifacts/manifest.json")

CLOSED_CONSTRUCTORS = [
    "public_fixed_predicate_barrier",
    "adaptive_transcript_no_public_gain",
    "fermat_gap_lower_bound_witness",
    "supplied_balance_or_ratio_endpoint",
    "close_prime_first_success",
    "supplied_balance_window",
    "phi_interval_source_only",
    "endpoint_policy_aggregate",
    "endpoint_certificate_present",
    "unsupported_public_fermat_claim",
    "unclassified_fail_closed",
]

P126_EXPECTED_FINAL = {
    "public_fixed_predicate_barrier": 108,
    "adaptive_transcript_no_public_gain": 504,
    "fermat_gap_lower_bound_witness": 5,
    "supplied_balance_ratio_endpoint": 98,
    "close_prime_first_success": 5,
}
P129_EXPECTED_FINAL = {
    "close_prime_first_success": 10,
    "supplied_balance_window": 90,
    "phi_interval_source_only": 100,
    "endpoint_policy_aggregate": 1,
    "endpoint_certificate_present": 268,
}
P126_CONSTRUCTOR_MAP = {
    "public_fixed_predicate_barrier": "public_fixed_predicate_barrier",
    "adaptive_transcript_no_public_gain": "adaptive_transcript_no_public_gain",
    "fermat_gap_lower_bound_witness": "fermat_gap_lower_bound_witness",
    "supplied_balance_ratio_endpoint": "supplied_balance_or_ratio_endpoint",
    "close_prime_first_success": "close_prime_first_success",
}
P129_CONSTRUCTOR_MAP = {
    "close_prime_first_success": "close_prime_first_success",
    "supplied_balance_window": "supplied_balance_window",
    "phi_interval_source_only": "phi_interval_source_only",
    "endpoint_policy_aggregate": "endpoint_policy_aggregate",
    "endpoint_certificate_present": "endpoint_certificate_present",
    "unsupported_public_fermat_claim": "unsupported_public_fermat_claim",
}


class FixtureError(RuntimeError):
    pass


def repo_path(path: Path) -> Path:
    return REPO_ROOT / path


def read_json(path: Path) -> dict[str, Any]:
    full_path = repo_path(path)
    if not full_path.exists():
        raise FixtureError(f"missing input JSON: {path}")
    try:
        data = json.loads(full_path.read_text())
    except json.JSONDecodeError as exc:
        raise FixtureError(f"invalid JSON in {path}: {exc}") from exc
    if not isinstance(data, dict):
        raise FixtureError(f"top-level JSON object expected in {path}")
    return data


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with repo_path(path).open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def final_counts(rows: list[dict[str, Any]]) -> dict[str, int]:
    return dict(Counter(str(row.get("final_verdict")) for row in rows))


def expect_equal(label: str, actual: Any, expected: Any) -> None:
    if actual != expected:
        raise FixtureError(f"{label}: expected {expected!r}, got {actual!r}")


def expect_zero(label: str, value: Any) -> None:
    expect_equal(label, value, 0)


def validate_p126(data: dict[str, Any]) -> list[dict[str, Any]]:
    rows = data.get("rows")
    if not isinstance(rows, list):
        raise FixtureError("P126 rows must be a list")
    aggregate = data.get("aggregate_counts")
    if not isinstance(aggregate, dict):
        raise FixtureError("P126 aggregate_counts missing")

    expect_equal("P126 row count", len(rows), 720)
    expect_equal("P126 aggregate row_count", aggregate.get("row_count"), 720)
    expect_equal(
        "P126 final verdict counts",
        aggregate.get("final_verdict_counts"),
        P126_EXPECTED_FINAL,
    )
    expect_equal("P126 row final verdict counts", final_counts(rows), P126_EXPECTED_FINAL)
    expect_zero(
        "P126 finite-claim inherited drift",
        aggregate.get("finite_claim_inherited_drift_count"),
    )
    expect_zero("P126 unsupported public speedup", aggregate.get("unsupported_public_speedup_count"))
    expect_zero(
        "P126 supplied-source public speedup promotions",
        aggregate.get("supplied_source_public_speedup_promotion_count"),
    )
    expect_zero(
        "P126 close-prime public-N shortcut promotions",
        aggregate.get("close_prime_public_n_shortcut_promotion_count"),
    )
    for idx, row in enumerate(rows):
        if row.get("public_n_shortcut_supported") is not False:
            raise FixtureError(f"P126 row {idx} has public_n_shortcut_supported != false")
        verdict = row.get("final_verdict")
        if verdict not in P126_CONSTRUCTOR_MAP:
            raise FixtureError(f"P126 row {idx} has unsupported verdict {verdict!r}")
    return rows


def validate_p129(data: dict[str, Any]) -> list[dict[str, Any]]:
    rows = data.get("rows")
    if not isinstance(rows, list):
        raise FixtureError("P129 rows must be a list")
    aggregate = data.get("aggregate_counts")
    if not isinstance(aggregate, dict):
        raise FixtureError("P129 aggregate_counts missing")

    expect_equal("P129 row count", len(rows), 469)
    expect_equal("P129 coverage total_emitted", data.get("coverage", {}).get("total_emitted"), 469)
    expect_equal("P129 final verdict counts", aggregate.get("by_final_verdict"), P129_EXPECTED_FINAL)
    expect_equal("P129 row final verdict counts", final_counts(rows), P129_EXPECTED_FINAL)
    expect_zero("P129 total inherited drift rows", aggregate.get("total_inherited_drift_rows"))
    expect_zero(
        "P129 promoted finite-label inherited drift",
        aggregate.get("promoted_finite_label_inherited_drift_count"),
    )
    expect_zero(
        "P129 unsupported public Fermat claims",
        aggregate.get("unsupported_public_fermat_claim_count"),
    )
    expect_zero(
        "P129 supplied/endpoint public speedup promotions",
        aggregate.get("supplied_or_endpoint_public_speedup_promotion_count"),
    )
    for key, value in data.get("guard_totals", {}).items():
        expect_zero(f"P129 guard total {key}", value)
    for idx, row in enumerate(rows):
        if row.get("unsupported_public_fermat_claim") is not False:
            raise FixtureError(f"P129 row {idx} has unsupported_public_fermat_claim != false")
        if row.get("inherited_drift_status") != "clean":
            raise FixtureError(f"P129 row {idx} has inherited drift status {row.get('inherited_drift_status')!r}")
        verdict = row.get("final_verdict")
        if verdict not in P129_CONSTRUCTOR_MAP:
            raise FixtureError(f"P129 row {idx} has unsupported verdict {verdict!r}")
    return rows


def endpoint_flag(row: dict[str, Any]) -> bool:
    if "endpoint_certificate_present" in row:
        return bool(row.get("endpoint_certificate_present"))
    status = str(row.get("endpoint_or_first_success_status", ""))
    final_verdict = str(row.get("final_verdict", ""))
    supplied = str(row.get("supplied_source_status", ""))
    return (
        "endpoint" in status
        or "first_success" in status
        or "certificate_ok" in status
        or final_verdict in {"close_prime_first_success", "supplied_balance_ratio_endpoint"}
        or supplied.startswith("supplied_")
    )


def normalize_row(
    source_report: str,
    source_report_path: Path,
    row: dict[str, Any],
    row_index: int,
    constructor_map: dict[str, str],
) -> dict[str, Any]:
    verdict = str(row.get("final_verdict", "unclassified_fail_closed"))
    constructor = constructor_map.get(verdict, "unclassified_fail_closed")
    if constructor not in CLOSED_CONSTRUCTORS:
        raise FixtureError(f"constructor {constructor!r} is not in the closed vocabulary")
    close_prime = constructor == "close_prime_first_success"
    public_permission = close_prime
    row_id = row.get("source_row_id") or row.get("source_aggregate_id") or f"{source_report}-row-{row_index}"
    return {
        "source_report": source_report,
        "source_report_path": str(source_report_path),
        "source_problem": row.get("source_problem"),
        "source_workstream": row.get("source_workstream"),
        "source_row_id_or_aggregate_id": row_id,
        "source_row_index": row.get("source_row_index", row_index),
        "predecessor_final_verdict": verdict,
        "normalized_constructor": constructor,
        "close_prime_first_success_flag": close_prime,
        "endpoint_or_certificate_flag": endpoint_flag(row),
        "public_shortcut_permission_flag": public_permission,
        "reason_codes": list(row.get("reason_codes", [])),
        "inherited_drift_status": row.get("inherited_drift_status"),
        "evidence_paths": list(row.get("evidence_paths", [])),
    }


def build_fixture() -> dict[str, Any]:
    p126 = read_json(P126_PATH)
    p129 = read_json(P129_PATH)
    p126_rows = validate_p126(p126)
    p129_rows = validate_p129(p129)

    rows = [
        normalize_row("P126", P126_PATH, row, idx, P126_CONSTRUCTOR_MAP)
        for idx, row in enumerate(p126_rows)
    ]
    rows.extend(
        normalize_row("P129", P129_PATH, row, idx, P129_CONSTRUCTOR_MAP)
        for idx, row in enumerate(p129_rows)
    )
    constructor_counts = dict(Counter(row["normalized_constructor"] for row in rows))
    source_report_counts = dict(Counter(row["source_report"] for row in rows))
    permission_counts = dict(
        Counter("permitted" if row["public_shortcut_permission_flag"] else "not_permitted" for row in rows)
    )
    endpoint_counts = dict(
        Counter("endpoint_or_certificate" if row["endpoint_or_certificate_flag"] else "no_endpoint_or_certificate" for row in rows)
    )
    close_counts = dict(
        Counter("close_prime_first_success" if row["close_prime_first_success_flag"] else "not_close_prime_first_success" for row in rows)
    )

    if set(constructor_counts) - set(CLOSED_CONSTRUCTORS):
        raise FixtureError("fixture contains a constructor outside the closed vocabulary")
    expect_equal("combined row count", len(rows), 1189)
    expect_equal("combined P126 row count", source_report_counts.get("P126"), 720)
    expect_equal("combined P129 row count", source_report_counts.get("P129"), 469)
    expect_equal("public permission count", permission_counts.get("permitted"), constructor_counts["close_prime_first_success"])

    return {
        "schema": "p152_source_policy_lean_bridge_fixture_v1",
        "problem_id": PROBLEM_ID,
        "work_order_id": WORK_ORDER_ID,
        "generated_at": "deterministic_from_retained_p126_p129_inputs",
        "input_paths": {
            "P126": str(P126_PATH),
            "P129": str(P129_PATH),
        },
        "closed_constructor_vocabulary": CLOSED_CONSTRUCTORS,
        "summary": {
            "total_rows": len(rows),
            "source_report_counts": source_report_counts,
            "constructor_counts": constructor_counts,
            "permission_counts": permission_counts,
            "endpoint_or_certificate_counts": endpoint_counts,
            "close_prime_first_success_counts": close_counts,
            "guard_totals": guard_totals(p126, p129),
            "claim_boundary": (
                "Finite replay over retained P126/P129 rows only; permission is true "
                "only for retained close_prime_first_success constructors."
            ),
        },
        "rows": rows,
    }


def guard_totals(p126: dict[str, Any], p129: dict[str, Any]) -> dict[str, Any]:
    p126_aggregate = p126["aggregate_counts"]
    p129_aggregate = p129["aggregate_counts"]
    return {
        "p126_finite_claim_inherited_drift_count": p126_aggregate["finite_claim_inherited_drift_count"],
        "p126_unsupported_public_speedup_count": p126_aggregate["unsupported_public_speedup_count"],
        "p126_supplied_source_public_speedup_promotion_count": p126_aggregate[
            "supplied_source_public_speedup_promotion_count"
        ],
        "p126_close_prime_public_n_shortcut_promotion_count": p126_aggregate[
            "close_prime_public_n_shortcut_promotion_count"
        ],
        "p129_total_inherited_drift_rows": p129_aggregate["total_inherited_drift_rows"],
        "p129_promoted_finite_label_inherited_drift_count": p129_aggregate[
            "promoted_finite_label_inherited_drift_count"
        ],
        "p129_unsupported_public_fermat_claim_count": p129_aggregate[
            "unsupported_public_fermat_claim_count"
        ],
        "p129_supplied_or_endpoint_public_speedup_promotion_count": p129_aggregate[
            "supplied_or_endpoint_public_speedup_promotion_count"
        ],
        "p129_guard_totals": p129.get("guard_totals", {}),
    }


def write_report(report: dict[str, Any]) -> None:
    repo_path(REPORT_PATH).write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    json.loads(repo_path(REPORT_PATH).read_text())


def write_table(report: dict[str, Any]) -> None:
    counts: Counter[tuple[str, str, bool]] = Counter()
    for row in report["rows"]:
        counts[
            (
                row["source_report"],
                row["normalized_constructor"],
                row["public_shortcut_permission_flag"],
            )
        ] += 1
    with repo_path(TABLE_PATH).open("w", newline="") as handle:
        writer = csv.DictWriter(
            handle,
            fieldnames=[
                "source_report",
                "normalized_constructor",
                "public_shortcut_permission",
                "row_count",
            ],
        )
        writer.writeheader()
        for (source_report, constructor, permitted), count in sorted(counts.items()):
            writer.writerow(
                {
                    "source_report": source_report,
                    "normalized_constructor": constructor,
                    "public_shortcut_permission": str(permitted).lower(),
                    "row_count": count,
                }
            )


def lean_check() -> dict[str, Any]:
    command = ["lean", str(LEAN_PATH)]
    if shutil.which("lean") is None:
        return {"command": " ".join(command), "status": "missing_lean", "stdout": "", "stderr": "lean not found"}
    completed = subprocess.run(
        command,
        cwd=REPO_ROOT,
        check=False,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    return {
        "command": " ".join(command),
        "status": "passed" if completed.returncode == 0 else "failed",
        "returncode": completed.returncode,
        "stdout": completed.stdout,
        "stderr": completed.stderr,
    }


def update_manifest(report: dict[str, Any], lean_result: dict[str, Any], command_line: str) -> None:
    manifest_full = repo_path(MANIFEST_PATH)
    if manifest_full.exists():
        manifest = json.loads(manifest_full.read_text())
    else:
        manifest = {"problem": PROBLEM_ID, "created_at": "2026-05-23T01:16:00Z"}
    paths_for_digest = [P126_PATH, P129_PATH, SCRIPT_PATH, REPORT_PATH, TABLE_PATH, LEAN_PATH]
    if repo_path(RESULT_PATH).exists():
        paths_for_digest.append(RESULT_PATH)
    manifest.update(
        {
            "problem": PROBLEM_ID,
            "updated_by_work_order": WORK_ORDER_ID,
            "updated_at": "deterministic_from_retained_p126_p129_inputs",
            "inputs": [str(P126_PATH), str(P129_PATH)],
            "outputs": [str(SCRIPT_PATH), str(REPORT_PATH), str(TABLE_PATH), str(LEAN_PATH), str(RESULT_PATH)],
            "command_lines": [
                "python3 "
                "problem_152_square_gap_source_policy_lean_bridge/workstreams/"
                "P152-W01-source-policy-lean-bridge/source_policy_lean_bridge_fixture.py --self-test",
                command_line,
                "lean "
                "problem_152_square_gap_source_policy_lean_bridge/workstreams/"
                "P152-W01-source-policy-lean-bridge/source_policy_permission_theorem.lean",
            ],
            "constructor_counts": report["summary"]["constructor_counts"],
            "permission_counts": report["summary"]["permission_counts"],
            "guard_totals": report["summary"]["guard_totals"],
            "lean_check": lean_result,
            "sha256": {str(path): sha256(path) for path in paths_for_digest},
        }
    )
    manifest_full.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n")
    validate_manifest(report)


def validate_manifest(report: dict[str, Any]) -> None:
    manifest = json.loads(repo_path(MANIFEST_PATH).read_text())
    expect_equal("manifest constructor counts", manifest.get("constructor_counts"), report["summary"]["constructor_counts"])
    expect_equal("manifest permission counts", manifest.get("permission_counts"), report["summary"]["permission_counts"])
    for path_text, digest in manifest.get("sha256", {}).items():
        expect_equal(f"manifest sha256 {path_text}", digest, sha256(Path(path_text)))


def self_test(report: dict[str, Any], manifest_updated: bool) -> dict[str, Any]:
    json.loads(repo_path(REPORT_PATH).read_text())
    json.loads(json.dumps(report))
    expect_equal("closed constructor vocabulary", report["closed_constructor_vocabulary"], CLOSED_CONSTRUCTORS)
    expect_equal("report total rows", report["summary"]["total_rows"], 1189)
    expect_equal("report P126 rows", report["summary"]["source_report_counts"].get("P126"), 720)
    expect_equal("report P129 rows", report["summary"]["source_report_counts"].get("P129"), 469)
    expect_equal("unsupported constructor count", report["summary"]["constructor_counts"].get("unsupported_public_fermat_claim", 0), 0)
    expect_equal("fail-closed constructor count", report["summary"]["constructor_counts"].get("unclassified_fail_closed", 0), 0)
    expect_equal("permitted rows", report["summary"]["permission_counts"].get("permitted"), 15)
    expect_equal("not permitted rows", report["summary"]["permission_counts"].get("not_permitted"), 1174)
    for row_index, row in enumerate(report["rows"]):
        permitted = row["normalized_constructor"] == "close_prime_first_success"
        if row["public_shortcut_permission_flag"] != permitted:
            raise FixtureError(f"row {row_index} permission flag does not match constructor")
    lean_result = lean_check()
    if lean_result["status"] != "passed":
        raise FixtureError(f"Lean check failed: {lean_result}")
    if manifest_updated:
        validate_manifest(report)
    return lean_result


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true", help="run fixture guards and Lean check")
    parser.add_argument("--update-manifest", action="store_true", help="refresh the P152 artifact manifest")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    try:
        report = build_fixture()
        write_report(report)
        write_table(report)
        lean_result = lean_check() if args.update_manifest else {"status": "not_run"}
        command_line = "python3 " + str(Path(__file__).relative_to(REPO_ROOT))
        if args.self_test:
            command_line += " --self-test"
        if args.update_manifest:
            command_line += " --update-manifest"
        if args.update_manifest:
            if lean_result["status"] != "passed":
                raise FixtureError(f"Lean check failed before manifest update: {lean_result}")
            update_manifest(report, lean_result, command_line)
        if args.self_test:
            lean_result = self_test(report, args.update_manifest)
        print(
            json.dumps(
                {
                    "status": "passed",
                    "rows": report["summary"]["total_rows"],
                    "constructor_counts": report["summary"]["constructor_counts"],
                    "permission_counts": report["summary"]["permission_counts"],
                    "lean_check": lean_result["status"],
                    "manifest_updated": bool(args.update_manifest),
                },
                sort_keys=True,
            )
        )
        return 0
    except FixtureError as exc:
        print(json.dumps({"status": "failed", "error": str(exc)}, sort_keys=True), file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
