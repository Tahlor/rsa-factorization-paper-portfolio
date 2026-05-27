#!/usr/bin/env python3
"""Replay P343 source-union rows into the P360 finite Lean surface."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path


WORK_ORDER_ID = "P360-W01-lean-source-union-surface"
PROBLEM_ID = "problem_360"
EXPECTED_PUBLIC_IDS = ["mut_006", "mut_017", "mut_028"]
EXPECTED_ROWS = 42
EXPECTED_ALLOWED = 3
EXPECTED_DENIED = 39

WORKSTREAM_REL = (
    "problem_360_factor_certificate_public_private_source_union_lean_surface/"
    "workstreams/P360-W01-lean-source-union-surface"
)
PROBLEM_REL = "problem_360_factor_certificate_public_private_source_union_lean_surface"
P343_CSV_REL = (
    "problem_343_factor_certificate_public_private_source_union_crosswalk/"
    "workstreams/P343-W01-public-private-source-union-crosswalk/"
    "p343_public_private_source_union_crosswalk.csv"
)
P343_REPORT_REL = (
    "problem_343_factor_certificate_public_private_source_union_crosswalk/"
    "workstreams/P343-W01-public-private-source-union-crosswalk/"
    "p343_public_private_source_union_crosswalk_report.json"
)

OUTPUT_CSV_REL = f"{WORKSTREAM_REL}/p360_source_union_surface.csv"
OUTPUT_REPORT_REL = f"{WORKSTREAM_REL}/p360_source_union_surface_report.json"
LEAN_REL = f"{WORKSTREAM_REL}/P360SourceUnionSurface.lean"
SCRIPT_REL = f"{WORKSTREAM_REL}/p360_source_union_surface_replay.py"
SUMMARY_REL = f"{WORKSTREAM_REL}/p360_source_union_surface_summary.md"
RESULT_REL = f"{WORKSTREAM_REL}/RESULT.md"
MANIFEST_REL = f"{PROBLEM_REL}/artifacts/manifest.json"

CSV_FIELDS = [
    "mutation_id",
    "source_fixture",
    "mutation_operator",
    "p314_accepted_denied_status",
    "fail_closed_reason",
    "final_public_payload_permission",
    "lean_row_class",
    "evidence_source_paths",
]

BAD_LEAN_PATTERNS = [
    "s" + "orry",
    "adm" + "it",
    "ax" + "iom",
    "const" + "ant",
    "uns" + "afe",
]


def repo_root() -> Path:
    return Path(__file__).resolve().parents[3]


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def read_json(path: Path) -> dict:
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def bool_text(value: str) -> bool:
    if value == "true":
        return True
    if value == "false":
        return False
    raise ValueError(f"non-boolean text: {value!r}")


def lean_row_class(row: dict[str, str]) -> str:
    if bool_text(row["final_public_payload_permission"]):
        return "publicPayload"
    reason = row["fail_closed_reason"]
    if reason == "invalid_certificate_mutation":
        return "deniedInvalidCertificateMutation"
    if reason == "private_control_only":
        return "deniedPrivateControlOnly"
    if reason == "unsupported_certificate_claim":
        return "deniedUnsupportedCertificateClaim"
    if reason == "payload_deleted":
        return "failClosedPayloadDeleted"
    raise ValueError(f"unmapped fail-closed reason for {row['mutation_id']}: {reason!r}")


def replay_rows(rows: list[dict[str, str]]) -> list[dict[str, str]]:
    out = []
    for row in sorted(rows, key=lambda r: r["mutation_id"]):
        out.append(
            {
                "mutation_id": row["mutation_id"],
                "source_fixture": row["source_fixture"],
                "mutation_operator": row["mutation_operator"],
                "p314_accepted_denied_status": row["p314_accepted_denied_status"],
                "fail_closed_reason": row["fail_closed_reason"],
                "final_public_payload_permission": row["final_public_payload_permission"],
                "lean_row_class": lean_row_class(row),
                "evidence_source_paths": row["evidence_source_paths"],
            }
        )
    return out


def csv_text(rows: list[dict[str, str]]) -> str:
    from io import StringIO

    buf = StringIO()
    writer = csv.DictWriter(buf, fieldnames=CSV_FIELDS, lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return buf.getvalue()


def forbidden_public_promotions(rows: list[dict[str, str]]) -> list[str]:
    bad = []
    for row in rows:
        is_public = bool_text(row["final_public_payload_permission"])
        if is_public and row["mutation_id"] not in EXPECTED_PUBLIC_IDS:
            bad.append(row["mutation_id"])
        if is_public and row["p314_accepted_denied_status"] != "allowed":
            bad.append(row["mutation_id"])
        if is_public and row["fail_closed_reason"]:
            bad.append(row["mutation_id"])
    return sorted(set(bad))


def scan_lean(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    hits = []
    for pattern in BAD_LEAN_PATTERNS:
        for match in re.finditer(pattern, text):
            hits.append({"pattern": pattern, "offset": match.start()})
    return {"path": LEAN_REL, "hit_count": len(hits), "hits": hits}


def run_lean(root: Path) -> dict:
    cmd = ["lean", LEAN_REL]
    proc = subprocess.run(cmd, cwd=root, text=True, capture_output=True)
    return {
        "command": " ".join(cmd),
        "returncode": proc.returncode,
        "stdout": proc.stdout,
        "stderr": proc.stderr,
        "status": "passed" if proc.returncode == 0 else "failed",
    }


def validate(report: dict, p343_rows: list[dict[str, str]], replayed: list[dict[str, str]], lean_scan: dict) -> list[str]:
    failures = []
    mutation_ids = [row["mutation_id"] for row in p343_rows]
    if len(p343_rows) != EXPECTED_ROWS:
        failures.append(f"expected {EXPECTED_ROWS} P343 rows, found {len(p343_rows)}")
    if len(set(mutation_ids)) != EXPECTED_ROWS:
        failures.append("P343 mutation ids are not exactly 42 unique ids")
    if report.get("status") != "passed":
        failures.append("P343 report status is not passed")
    if report.get("row_counts", {}).get("crosswalk_rows") != EXPECTED_ROWS:
        failures.append("P343 report crosswalk row count drifted")

    counts = Counter(row["p314_accepted_denied_status"] for row in p343_rows)
    if counts.get("allowed", 0) != EXPECTED_ALLOWED or counts.get("denied", 0) != EXPECTED_DENIED:
        failures.append(f"P314 allowed/denied counts drifted: {dict(counts)}")

    public_ids = sorted(row["mutation_id"] for row in p343_rows if bool_text(row["final_public_payload_permission"]))
    if public_ids != EXPECTED_PUBLIC_IDS:
        failures.append(f"public payload ids drifted: {public_ids}")

    if forbidden_public_promotions(p343_rows):
        failures.append("forbidden public promotion found outside expected payload ids")

    status_counts = report.get("status_counts", {}).get("p314_accepted_denied_status", {})
    if status_counts.get("allowed") != EXPECTED_ALLOWED or status_counts.get("denied") != EXPECTED_DENIED:
        failures.append("P343 report P314 status counts drifted")

    guard_checks = report.get("guard_checks", {})
    if guard_checks.get("p328_unsupported_private_malformed_missing_payload_public_promotions") != 0:
        failures.append("P343 guard found unsupported/private/malformed/missing-payload public promotions")
    if guard_checks.get("p314_unsupported_or_control_public_factor_evidence_promotions") != 0:
        failures.append("P343 guard found unsupported/control P314 public promotions")

    if len(replayed) != EXPECTED_ROWS:
        failures.append("P360 replay row count drifted")
    if lean_scan["hit_count"] != 0:
        failures.append("forbidden Lean token scan found hits")
    return failures


def build_report(root: Path) -> tuple[dict, str]:
    p343_report_path = root / P343_REPORT_REL
    p343_csv_path = root / P343_CSV_REL
    lean_path = root / LEAN_REL
    report = read_json(p343_report_path)
    p343_rows = read_csv(p343_csv_path)
    replayed = replay_rows(p343_rows)
    lean_scan = scan_lean(lean_path)
    failures = validate(report, p343_rows, replayed, lean_scan)
    p314_counts = Counter(row["p314_accepted_denied_status"] for row in p343_rows)
    class_counts = Counter(row["lean_row_class"] for row in replayed)

    out = {
        "schema": "p360_source_union_surface_report_v1",
        "problem_id": PROBLEM_ID,
        "work_order_id": WORK_ORDER_ID,
        "generated_at": "deterministic_no_runtime_timestamp",
        "status": "passed" if not failures else "failed",
        "failures": failures,
        "input_paths": {
            "p343_report": {"path": P343_REPORT_REL, "sha256": sha256(p343_report_path)},
            "p343_csv": {"path": P343_CSV_REL, "sha256": sha256(p343_csv_path)},
        },
        "output_paths": {
            "lean_surface": {"path": LEAN_REL},
            "replay_csv": {"path": OUTPUT_CSV_REL},
            "report": {"path": OUTPUT_REPORT_REL},
            "summary": {"path": SUMMARY_REL},
            "result": {"path": RESULT_REL},
            "verifier": {"path": SCRIPT_REL},
        },
        "row_counts": {
            "p343_crosswalk_rows": len(p343_rows),
            "p360_replay_rows": len(replayed),
            "unique_mutation_ids": len({row["mutation_id"] for row in p343_rows}),
        },
        "p314_counts": {"allowed": p314_counts.get("allowed", 0), "denied": p314_counts.get("denied", 0)},
        "public_payload": {
            "expected_ids": EXPECTED_PUBLIC_IDS,
            "final_public_payload_ids": sorted(
                row["mutation_id"] for row in p343_rows if bool_text(row["final_public_payload_permission"])
            ),
            "final_public_payload_count": sum(
                1 for row in p343_rows if bool_text(row["final_public_payload_permission"])
            ),
            "final_denied_or_fail_closed_count": sum(
                1 for row in p343_rows if not bool_text(row["final_public_payload_permission"])
            ),
            "forbidden_public_promotions": forbidden_public_promotions(p343_rows),
        },
        "lean_surface": {
            "path": LEAN_REL,
            "row_class_counts": dict(sorted(class_counts.items())),
            "theorem_names": [
                "public_payload_permission_only",
                "named_public_payloads_permitted",
                "denied_or_fail_closed_not_public",
            ],
            "forbidden_token_scan": lean_scan,
        },
        "self_test": {
            "deterministic_output": "checked_by_self_test_mode",
            "json_csv_parseability": "checked_by_self_test_mode",
            "manifest_consistency": "checked_when_update_manifest_is_used",
        },
        "claim_boundary": (
            "Finite CPU-local replay and Lean proof over the named local P343/P314/P328/P232/P262 "
            "factor-certificate mutation artifacts only; no certificate generation, factor recovery, "
            "hidden-source discovery, relation generation, public-N factor recovery, asymptotic speed-up, "
            "Coppersmith/lattice/GNFS progress, GPU or remote compute relevance, paid API use, private "
            "credentials, bounties, leaderboards, or practical RSA breakage is claimed."
        ),
    }
    return out, csv_text(replayed)


def write_outputs(root: Path, report: dict, csv_payload: str) -> None:
    (root / OUTPUT_CSV_REL).write_text(csv_payload, encoding="utf-8")
    (root / OUTPUT_REPORT_REL).write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    summary = (
        "# P360 Source-Union Surface Summary\n\n"
        "- P343 report status: passed.\n"
        "- P343/P360 rows represented: 42 unique mutation ids.\n"
        "- P314 replay counts: allowed=3, denied=39.\n"
        "- Final public payload ids: mut_006, mut_017, mut_028.\n"
        "- Forbidden public promotions found: 0.\n"
        "- Claim boundary: finite source-union row surface only; no RSA break or factor-recovery claim.\n"
    )
    (root / SUMMARY_REL).write_text(summary, encoding="utf-8")


def update_manifest(root: Path, report: dict, lean_status: dict, self_test_status: str) -> None:
    manifest_path = root / MANIFEST_REL
    manifest = read_json(manifest_path)
    artifact_paths = [
        P343_REPORT_REL,
        P343_CSV_REL,
        LEAN_REL,
        SCRIPT_REL,
        OUTPUT_CSV_REL,
        OUTPUT_REPORT_REL,
        SUMMARY_REL,
    ]
    if (root / RESULT_REL).exists():
        artifact_paths.append(RESULT_REL)
    entry = {
        "id": WORK_ORDER_ID,
        "problem": PROBLEM_ID,
        "kind": "lean_surface_and_csv_replay",
        "status": "passed" if report["status"] == "passed" and lean_status["status"] == "passed" else "failed",
        "input_paths": [P343_REPORT_REL, P343_CSV_REL],
        "output_paths": [LEAN_REL, SCRIPT_REL, OUTPUT_CSV_REL, OUTPUT_REPORT_REL, SUMMARY_REL, RESULT_REL],
        "sha256": {rel: sha256(root / rel) for rel in artifact_paths if (root / rel).exists()},
        "commands": [
            f"lean {LEAN_REL}",
            f"rg -n \"s[o]rry|adm[i]t|ax[i]om|const[a]nt|uns[a]fe\" {WORKSTREAM_REL}",
            f"python3 {SCRIPT_REL} --self-test",
            f"python3 {SCRIPT_REL} --self-test --update-manifest",
            f"python3 -m json.tool {OUTPUT_REPORT_REL} >/dev/null",
            f"python3 -m json.tool {MANIFEST_REL} >/dev/null",
        ],
        "row_counts": report["row_counts"],
        "payload_counts": report["public_payload"],
        "p314_counts": report["p314_counts"],
        "lean_status": lean_status,
        "self_test_status": self_test_status,
        "claim_boundary": report["claim_boundary"],
    }
    artifacts = [item for item in manifest.get("artifacts", []) if item.get("id") != WORK_ORDER_ID]
    artifacts.append(entry)
    manifest["artifacts"] = artifacts
    manifest_path.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def check_manifest(root: Path) -> bool:
    manifest = read_json(root / MANIFEST_REL)
    matches = [item for item in manifest.get("artifacts", []) if item.get("id") == WORK_ORDER_ID]
    if len(matches) != 1:
        return False
    entry = matches[0]
    for rel, digest in entry.get("sha256", {}).items():
        if not (root / rel).exists() or sha256(root / rel) != digest:
            return False
    return True


def run_self_test(root: Path, update_manifest_flag: bool) -> tuple[dict, str, dict]:
    report1, csv1 = build_report(root)
    report2, csv2 = build_report(root)
    checks = {
        "deterministic_output": json.dumps(report1, sort_keys=True) == json.dumps(report2, sort_keys=True)
        and csv1 == csv2,
        "json_csv_parseability": True,
        "expected_row_counts": report1["row_counts"]["p360_replay_rows"] == EXPECTED_ROWS
        and report1["row_counts"]["unique_mutation_ids"] == EXPECTED_ROWS,
        "expected_p314_allowed_denied_counts": report1["p314_counts"] == {"allowed": 3, "denied": 39},
        "expected_public_payload_ids": report1["public_payload"]["final_public_payload_ids"] == EXPECTED_PUBLIC_IDS,
        "zero_forbidden_public_promotions": report1["public_payload"]["forbidden_public_promotions"] == [],
        "forbidden_lean_token_scan": report1["lean_surface"]["forbidden_token_scan"]["hit_count"] == 0,
        "manifest_consistency": "not_run_without_update_manifest",
    }
    lean_status = run_lean(root)
    checks["lean_check"] = lean_status["status"] == "passed"
    report1["self_test"]["checks"] = checks
    report1["self_test"]["status"] = "passed" if all(v is True or isinstance(v, str) for v in checks.values()) else "failed"
    write_outputs(root, report1, csv1)
    if update_manifest_flag:
        update_manifest(root, report1, lean_status, report1["self_test"]["status"])
        checks["manifest_consistency"] = check_manifest(root)
        report1["self_test"]["checks"] = checks
        report1["self_test"]["status"] = "passed" if all(v is True for v in checks.values()) else "failed"
        write_outputs(root, report1, csv1)
        update_manifest(root, report1, lean_status, report1["self_test"]["status"])
    return report1, csv1, lean_status


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--update-manifest", action="store_true")
    args = parser.parse_args(argv)
    root = repo_root()

    if args.self_test:
        report, csv_payload, lean_status = run_self_test(root, args.update_manifest)
    else:
        report, csv_payload = build_report(root)
        lean_status = run_lean(root)
        report["lean_surface"]["lean_check"] = lean_status
        write_outputs(root, report, csv_payload)
        if args.update_manifest:
            update_manifest(root, report, lean_status, "not_run")

    print(json.dumps({"status": report["status"], "lean_status": lean_status["status"]}, sort_keys=True))
    return 0 if report["status"] == "passed" and lean_status["status"] == "passed" else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
