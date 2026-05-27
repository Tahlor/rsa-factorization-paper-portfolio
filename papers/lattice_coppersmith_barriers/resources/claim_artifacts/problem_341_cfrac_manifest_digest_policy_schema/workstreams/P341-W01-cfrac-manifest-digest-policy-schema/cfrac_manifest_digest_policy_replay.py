#!/usr/bin/env python3
"""Build the P341 CFRAC manifest digest policy replay artifact.

This script parses retained P332 and P296 JSON/CSV artifacts directly and
attaches fail-closed digest-policy labels to the finite CFRAC theorem surface.
It does not import or invoke predecessor builder/checker code.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
from collections import Counter, defaultdict
from pathlib import Path
from tempfile import TemporaryDirectory


ROOT = Path(__file__).resolve().parents[3]
PROBLEM = ROOT / "problem_341_cfrac_manifest_digest_policy_schema"
WORKSTREAM = PROBLEM / "workstreams" / "P341-W01-cfrac-manifest-digest-policy-schema"

P332_DIR = (
    ROOT
    / "problem_332_cfrac_dependency_manifest_replay_audit"
    / "workstreams"
    / "P332-W01-independent-cfrac-manifest-replay"
)
P296_DIR = (
    ROOT
    / "problem_296_cfrac_retention_deletion_minimality_theorem_index"
    / "workstreams"
    / "P296-W01-theorem-surface-index"
)

PATHS = {
    "p332_report": P332_DIR / "p332_manifest_replay_report.json",
    "p332_replay_table": P332_DIR / "p332_replay_table.csv",
    "p332_digest_coverage": P332_DIR / "p332_digest_coverage.csv",
    "p296_report": P296_DIR / "p296_theorem_surface_index_report.json",
    "p296_row_csv": P296_DIR / "p296_theorem_surface_row_index.csv",
    "p296_theorem_csv": P296_DIR / "p296_theorem_name_index.csv",
    "p296_manifest": ROOT
    / "problem_296_cfrac_retention_deletion_minimality_theorem_index"
    / "artifacts"
    / "manifest.json",
}

OUTPUTS = {
    "script": WORKSTREAM / "cfrac_manifest_digest_policy_replay.py",
    "report": WORKSTREAM / "p341_manifest_digest_policy_report.json",
    "row_policy_csv": WORKSTREAM / "p341_row_policy.csv",
    "theorem_policy_csv": WORKSTREAM / "p341_theorem_policy.csv",
    "digest_policy_csv": WORKSTREAM / "p341_digest_policy.csv",
    "result": WORKSTREAM / "RESULT.md",
}

POLICY_STATES = [
    "manifest_digest_matched",
    "manifest_digest_mismatched",
    "manifest_digest_absent_path",
    "predecessor_digest_absent_from_manifest",
    "predecessor_path_missing_local",
    "not_public_claim_support",
]

CLAIM_BOUNDARY = (
    "Finite local P279/P296/P307/P332/P341 CFRAC artifact metadata only. "
    "This artifact does not assert continued-fraction search, relation "
    "generation, dependency solving, factor recovery, asymptotic speed-up, "
    "Coppersmith/lattice/GNFS progress, GPU or remote-compute relevance, paid "
    "API use, private credentials, bounties, leaderboards, routine tuning, or "
    "practical RSA breakage."
)


def rel(path: Path) -> str:
    return path.resolve().relative_to(ROOT).as_posix()


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def read_json(path: Path):
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def write_csv(path: Path, rows: list[dict[str, object]], fieldnames: list[str]) -> None:
    with path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames, lineterminator="\n")
        writer.writeheader()
        for row in rows:
            writer.writerow({k: row.get(k, "") for k in fieldnames})


def write_json(path: Path, data: object) -> None:
    with path.open("w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, sort_keys=True)
        f.write("\n")


def bool_from_csv(value: object) -> bool:
    if isinstance(value, bool):
        return value
    return str(value).strip().lower() == "true"


def load_inputs() -> dict[str, object]:
    missing = [name for name, path in PATHS.items() if not path.exists()]
    if missing:
        raise FileNotFoundError(f"missing required input paths: {missing}")
    return {
        "p332_report": read_json(PATHS["p332_report"]),
        "p332_replay_table": read_csv(PATHS["p332_replay_table"]),
        "p332_digest_coverage": read_csv(PATHS["p332_digest_coverage"]),
        "p296_report": read_json(PATHS["p296_report"]),
        "p296_row_csv": read_csv(PATHS["p296_row_csv"]),
        "p296_theorem_csv": read_csv(PATHS["p296_theorem_csv"]),
        "p296_manifest": read_json(PATHS["p296_manifest"]),
    }


def p296_manifest_entries(manifest: dict[str, object]) -> list[dict[str, str]]:
    entries: list[dict[str, str]] = []
    for artifact_index, artifact in enumerate(manifest.get("artifacts", [])):
        if not isinstance(artifact, dict):
            continue
        for digest_field in ("input_sha256", "output_sha256"):
            digest_map = artifact.get(digest_field, {})
            if not isinstance(digest_map, dict):
                continue
            for path, expected_sha256 in sorted(digest_map.items()):
                entries.append(
                    {
                        "artifact_index": str(artifact_index),
                        "digest_field": digest_field,
                        "path": path,
                        "expected_sha256": str(expected_sha256),
                    }
                )
    return entries


def digest_policy_for_manifest_entries(
    manifest_entries: list[dict[str, str]],
    p332_digest_rows: list[dict[str, str]],
) -> tuple[list[dict[str, object]], list[str]]:
    p332_by_key = {
        (row["artifact_index"], row["digest_field"], row["path"]): row
        for row in p332_digest_rows
    }
    failures: list[str] = []
    rows: list[dict[str, object]] = []
    for entry in manifest_entries:
        path = ROOT / entry["path"]
        exists = path.exists()
        actual = sha256_file(path) if exists else ""
        if not exists:
            status = "manifest_digest_absent_path"
            failures.append(f"manifest path missing locally: {entry['path']}")
        elif actual == entry["expected_sha256"]:
            status = "manifest_digest_matched"
        else:
            status = "manifest_digest_mismatched"
            failures.append(f"manifest digest mismatch: {entry['path']}")

        p332_row = p332_by_key.get(
            (entry["artifact_index"], entry["digest_field"], entry["path"])
        )
        p332_status = p332_row.get("status", "") if p332_row else "missing_from_p332"
        p332_actual = p332_row.get("actual_sha256", "") if p332_row else ""
        p332_expected = p332_row.get("expected_sha256", "") if p332_row else ""
        if (
            not p332_row
            or p332_status != "matched"
            or p332_actual != actual
            or p332_expected != entry["expected_sha256"]
        ):
            failures.append(f"P332 digest drift for manifest path: {entry['path']}")

        rows.append(
            {
                "record_type": "p296_manifest_digest",
                "row_id": "",
                "theorem_name": "",
                "path": entry["path"],
                "path_exists_local": str(exists),
                "in_p296_manifest": "True",
                "digest_field": entry["digest_field"],
                "expected_sha256": entry["expected_sha256"],
                "actual_sha256": actual,
                "p332_status": p332_status,
                "policy_status": status,
                "policy_implication": (
                    "present manifest digest matches P332 and local file"
                    if status == "manifest_digest_matched" and p332_status == "matched"
                    else "fail_closed_digest_metadata"
                ),
            }
        )
    return rows, failures


def predecessor_policy_rows(
    source_rows: list[dict[str, str]],
    manifest_paths: set[str],
) -> tuple[list[dict[str, object]], dict[str, list[str]]]:
    rows: list[dict[str, object]] = []
    by_row: dict[str, list[str]] = defaultdict(list)
    for source in source_rows:
        row_id = source["p279_row_id"]
        predecessor_paths = json.loads(source["predecessor_evidence_paths"])
        for predecessor_path in predecessor_paths:
            local_path = ROOT / predecessor_path
            exists = local_path.exists()
            if predecessor_path in manifest_paths:
                status = "manifest_digest_matched" if exists else "manifest_digest_absent_path"
            elif exists:
                status = "predecessor_digest_absent_from_manifest"
            else:
                status = "predecessor_path_missing_local"
            by_row[row_id].append(status)
            rows.append(
                {
                    "record_type": "row_predecessor_path",
                    "row_id": row_id,
                    "theorem_name": source["primary_denial_theorem"],
                    "path": predecessor_path,
                    "path_exists_local": str(exists),
                    "in_p296_manifest": str(predecessor_path in manifest_paths),
                    "digest_field": "",
                    "expected_sha256": "",
                    "actual_sha256": "",
                    "p332_status": "",
                    "policy_status": status,
                    "policy_implication": "fail_closed_reproducibility_metadata",
                }
            )
    return rows, by_row


def build_artifacts() -> dict[str, object]:
    inputs = load_inputs()
    p332_report = inputs["p332_report"]
    p296_report = inputs["p296_report"]
    p296_rows = inputs["p296_row_csv"]
    p296_theorems = inputs["p296_theorem_csv"]
    p332_replay_rows = inputs["p332_replay_table"]
    p332_digest_rows = inputs["p332_digest_coverage"]
    manifest = inputs["p296_manifest"]

    manifest_entries = p296_manifest_entries(manifest)
    manifest_paths = {entry["path"] for entry in manifest_entries}
    manifest_digest_rows, manifest_failures = digest_policy_for_manifest_entries(
        manifest_entries, p332_digest_rows
    )
    pred_digest_rows, pred_status_by_row = predecessor_policy_rows(p296_rows, manifest_paths)
    digest_rows = manifest_digest_rows + pred_digest_rows

    row_policy_rows: list[dict[str, object]] = []
    for index, row in enumerate(p296_rows, start=1):
        predecessor_paths = json.loads(row["predecessor_evidence_paths"])
        statuses = pred_status_by_row[row["p279_row_id"]]
        status_counts = Counter(statuses)
        public_claim_support = False
        support_status = "not_public_claim_support"
        row_policy_rows.append(
            {
                "row_index": index,
                "row_id": row["p279_row_id"],
                "row_origin": row["row_origin"],
                "source_family": row["source_family"],
                "source_row_id": row["source_row_id"],
                "denial_deletion_class": row["deletion_fail_closed_class"],
                "support_verdict": row["p279_support_verdict"],
                "theorem_class": row["theorem_class"],
                "primary_denial_theorem": row["primary_denial_theorem"],
                "predecessor_evidence_paths": json.dumps(
                    predecessor_paths, sort_keys=True, separators=(",", ":")
                ),
                "predecessor_path_count": len(predecessor_paths),
                "digest_policy_statuses": ";".join(sorted(set(statuses))),
                "manifest_digest_matched_count": status_counts["manifest_digest_matched"],
                "predecessor_digest_absent_from_manifest_count": status_counts[
                    "predecessor_digest_absent_from_manifest"
                ],
                "predecessor_path_missing_local_count": status_counts[
                    "predecessor_path_missing_local"
                ],
                "public_claim_support": str(public_claim_support),
                "public_claim_policy_status": support_status,
                "endpoint_factor_evidence_promotion": str(
                    bool_from_csv(row["unsupported_treated_as_endpoint_factor_evidence"])
                ),
            }
        )

    row_statuses_by_theorem: dict[str, list[str]] = defaultdict(list)
    for row in row_policy_rows:
        row_statuses_by_theorem[str(row["primary_denial_theorem"])].extend(
            str(row["digest_policy_statuses"]).split(";")
        )
        row_statuses_by_theorem["unsupported_cfrac_endpoint_denied"].extend(
            str(row["digest_policy_statuses"]).split(";")
        )

    theorem_policy_rows: list[dict[str, object]] = []
    for theorem in p296_theorems:
        name = theorem["theorem_name"]
        direct_count = int(theorem["row_count_coverage"])
        statuses = [s for s in row_statuses_by_theorem.get(name, []) if s]
        if direct_count == 0:
            implication = "zero_direct_row_coverage;not_public_claim_support"
        elif statuses:
            implication = ";".join(sorted(set(statuses + ["not_public_claim_support"])))
        else:
            implication = "not_public_claim_support"
        theorem_policy_rows.append(
            {
                "theorem_name": name,
                "theorem_role": theorem["theorem_role"],
                "theorem_class": theorem["theorem_class"],
                "direct_row_coverage": direct_count,
                "zero_direct_row_coverage_marked": theorem[
                    "zero_direct_row_coverage_marked"
                ],
                "digest_policy_implication": implication,
                "public_claim_support": "False",
            }
        )

    row_counter = Counter(row["denial_deletion_class"] for row in row_policy_rows)
    theorem_class_counter = Counter(row["theorem_class"] for row in row_policy_rows)
    support_counter = Counter(row["support_verdict"] for row in row_policy_rows)
    digest_counter = Counter(row["policy_status"] for row in digest_rows)
    predecessor_counter = Counter(row["policy_status"] for row in pred_digest_rows)
    p332_replay_checks = {
        f"{row['section']}:{row['key']}": {
            "value": row["value"],
            "status": row["status"],
        }
        for row in p332_replay_rows
    }

    failures: list[str] = []
    failures.extend(manifest_failures)
    failures.extend(str(item) for item in p332_report.get("failures", []))
    failures.extend(str(item) for item in p296_report.get("failures", []))

    public_rows = sum(1 for row in row_policy_rows if row["public_claim_support"] == "True")
    endpoint_promotions = sum(
        1 for row in row_policy_rows if row["endpoint_factor_evidence_promotion"] == "True"
    )

    report = {
        "schema_version": "p341_cfrac_manifest_digest_policy_v1",
        "problem_id": "problem_341",
        "work_order_id": "P341-W01-cfrac-manifest-digest-policy-schema",
        "status": "passed" if not failures else "failed",
        "self_test_status": "not_run",
        "policy_states": POLICY_STATES,
        "input_paths": {name: rel(path) for name, path in PATHS.items()},
        "output_paths": {name: rel(path) for name, path in OUTPUTS.items()},
        "input_sha256": {
            rel(path): sha256_file(path) for path in PATHS.values() if path.exists()
        },
        "claim_ids_touched": ["P341-CLAIM-01"],
        "claim_boundary": CLAIM_BOUNDARY,
        "row_policy": {
            "total_rows": len(row_policy_rows),
            "deletion_fail_closed_class_counts": dict(sorted(row_counter.items())),
            "support_verdict_counts": dict(sorted(support_counter.items())),
            "theorem_class_counts": dict(sorted(theorem_class_counter.items())),
            "public_claim_supported_rows": public_rows,
            "endpoint_factor_evidence_promotions": endpoint_promotions,
        },
        "theorem_policy": {
            "total_theorem_names": len(theorem_policy_rows),
            "zero_direct_row_coverage_marked": sum(
                1
                for row in theorem_policy_rows
                if str(row["zero_direct_row_coverage_marked"]) == "True"
            ),
            "direct_row_coverage_sum": sum(
                int(row["direct_row_coverage"]) for row in theorem_policy_rows
            ),
        },
        "digest_policy": {
            "manifest_digest_entries": len(manifest_digest_rows),
            "predecessor_path_references": len(pred_digest_rows),
            "unique_predecessor_paths": len({row["path"] for row in pred_digest_rows}),
            "counts": dict(sorted(digest_counter.items())),
            "predecessor_counts": dict(sorted(predecessor_counter.items())),
            "p332_digest_parity": "passed"
            if not any("P332 digest drift" in item for item in failures)
            else "failed",
        },
        "p332_replay_table_checks": p332_replay_checks,
        "p332_expected_facts": {
            "total_rows": p332_report["row_replay"]["counts"]["total_rows"],
            "theorem_index_rows": p332_report["source_report_replay"][
                "p296_index_expected"
            ]["theorem_index_rows"],
            "deletion_fail_closed_class_counts": p332_report["row_replay"]["counts"][
                "deletion_fail_closed_class_counts"
            ],
            "support_verdict_counts": p332_report["row_replay"]["counts"][
                "support_verdict_counts"
            ],
            "public_claim_supported_rows": p332_report["row_replay"]["counts"][
                "public_claim_supported_rows"
            ],
            "endpoint_factor_evidence_promotions": p332_report["row_replay"]["counts"][
                "endpoint_factor_evidence_promotions"
            ],
            "matched_local_p296_manifest_digests": p332_report["digest_replay"][
                "counts"
            ]["matched"],
        },
        "failures": failures,
    }

    return {
        "report": report,
        "row_policy_rows": row_policy_rows,
        "theorem_policy_rows": theorem_policy_rows,
        "digest_policy_rows": digest_rows,
    }


ROW_FIELDS = [
    "row_index",
    "row_id",
    "row_origin",
    "source_family",
    "source_row_id",
    "denial_deletion_class",
    "support_verdict",
    "theorem_class",
    "primary_denial_theorem",
    "predecessor_evidence_paths",
    "predecessor_path_count",
    "digest_policy_statuses",
    "manifest_digest_matched_count",
    "predecessor_digest_absent_from_manifest_count",
    "predecessor_path_missing_local_count",
    "public_claim_support",
    "public_claim_policy_status",
    "endpoint_factor_evidence_promotion",
]

THEOREM_FIELDS = [
    "theorem_name",
    "theorem_role",
    "theorem_class",
    "direct_row_coverage",
    "zero_direct_row_coverage_marked",
    "digest_policy_implication",
    "public_claim_support",
]

DIGEST_FIELDS = [
    "record_type",
    "row_id",
    "theorem_name",
    "path",
    "path_exists_local",
    "in_p296_manifest",
    "digest_field",
    "expected_sha256",
    "actual_sha256",
    "p332_status",
    "policy_status",
    "policy_implication",
]


def write_outputs(artifacts: dict[str, object], output_dir: Path = WORKSTREAM) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)
    output_paths = {
        "report": output_dir / OUTPUTS["report"].name,
        "row_policy_csv": output_dir / OUTPUTS["row_policy_csv"].name,
        "theorem_policy_csv": output_dir / OUTPUTS["theorem_policy_csv"].name,
        "digest_policy_csv": output_dir / OUTPUTS["digest_policy_csv"].name,
    }
    write_json(output_paths["report"], artifacts["report"])
    write_csv(output_paths["row_policy_csv"], artifacts["row_policy_rows"], ROW_FIELDS)
    write_csv(
        output_paths["theorem_policy_csv"],
        artifacts["theorem_policy_rows"],
        THEOREM_FIELDS,
    )
    write_csv(
        output_paths["digest_policy_csv"], artifacts["digest_policy_rows"], DIGEST_FIELDS
    )


def run_self_test() -> tuple[bool, list[str]]:
    errors: list[str] = []
    first = build_artifacts()
    second = build_artifacts()
    first_bytes = json.dumps(first, sort_keys=True, separators=(",", ":"))
    second_bytes = json.dumps(second, sort_keys=True, separators=(",", ":"))
    if first_bytes != second_bytes:
        errors.append("deterministic build check failed")

    report = first["report"]
    if report["status"] != "passed":
        errors.extend(report["failures"])

    expected_classes = {
        "certificate_deleted": 4,
        "recurrence_deleted": 43,
        "unjoined_fail_closed": 3,
    }
    if report["row_policy"]["total_rows"] != 50:
        errors.append("expected exactly 50 row policy rows")
    if report["row_policy"]["deletion_fail_closed_class_counts"] != expected_classes:
        errors.append("unexpected deletion/fail-closed class counts")
    if report["row_policy"]["support_verdict_counts"] != {
        "unsupported_cfrac_endpoint": 50
    }:
        errors.append("unexpected support verdict counts")
    if report["theorem_policy"]["total_theorem_names"] != 16:
        errors.append("expected exactly 16 theorem policy rows")
    if report["digest_policy"]["manifest_digest_entries"] != 9:
        errors.append("expected exactly 9 manifest digest entries")
    if report["digest_policy"]["predecessor_path_references"] != 243:
        errors.append("expected exactly 243 predecessor path references")
    if report["digest_policy"]["unique_predecessor_paths"] != 14:
        errors.append("expected exactly 14 unique predecessor path strings")
    if report["digest_policy"]["p332_digest_parity"] != "passed":
        errors.append("P332 digest parity failed")
    pred_counts = report["digest_policy"]["predecessor_counts"]
    if sum(pred_counts.values()) != 243:
        errors.append("predecessor digest absence accounting is incomplete")
    if report["row_policy"]["public_claim_supported_rows"] != 0:
        errors.append("public claim supported row count is nonzero")
    if report["row_policy"]["endpoint_factor_evidence_promotions"] != 0:
        errors.append("endpoint factor evidence promotion count is nonzero")

    with TemporaryDirectory() as tmp:
        tmpdir = Path(tmp)
        write_outputs(first, tmpdir)
        read_json(tmpdir / OUTPUTS["report"].name)
        for name in ("row_policy_csv", "theorem_policy_csv", "digest_policy_csv"):
            parsed = read_csv(tmpdir / OUTPUTS[name].name)
            if not parsed:
                errors.append(f"{name} parsed to zero rows")
        total_size = sum(path.stat().st_size for path in tmpdir.iterdir())
        if total_size > 512_000:
            errors.append(f"compact output size check failed: {total_size} bytes")

    return not errors, errors


def update_manifest(report: dict[str, object], self_test_status: str) -> None:
    manifest_path = PROBLEM / "artifacts" / "manifest.json"
    output_sha256 = {
        rel(path): sha256_file(path)
        for path in OUTPUTS.values()
        if path.exists() and path != manifest_path
    }
    entry = {
        "id": "P341-W01-cfrac-manifest-digest-policy-schema",
        "problem_id": "problem_341",
        "work_order_id": "P341-W01-cfrac-manifest-digest-policy-schema",
        "created_at": "2026-05-24T00:40:12Z",
        "commands_run": [
            "python3 problem_341_cfrac_manifest_digest_policy_schema/workstreams/P341-W01-cfrac-manifest-digest-policy-schema/cfrac_manifest_digest_policy_replay.py --self-test",
            "python3 problem_341_cfrac_manifest_digest_policy_schema/workstreams/P341-W01-cfrac-manifest-digest-policy-schema/cfrac_manifest_digest_policy_replay.py --self-test --update-manifest",
        ],
        "input_paths": list(report["input_paths"].values()),
        "output_paths": list(report["output_paths"].values())
        + [rel(PROBLEM / "artifacts" / "manifest.json")],
        "input_sha256": report["input_sha256"],
        "output_sha256": output_sha256,
        "row_policy_counts": report["row_policy"],
        "theorem_policy_counts": report["theorem_policy"],
        "digest_policy_counts": report["digest_policy"],
        "self_test_status": self_test_status,
        "claim_ids_touched": report["claim_ids_touched"],
        "claim_boundary": report["claim_boundary"],
    }
    manifest = {
        "problem": "problem_341",
        "created_at": "2026-05-24T00:38:08Z",
        "artifacts": [entry],
    }
    write_json(manifest_path, manifest)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--update-manifest", action="store_true")
    args = parser.parse_args()

    artifacts = build_artifacts()
    self_test_status = "not_run"
    if args.self_test:
        ok, errors = run_self_test()
        self_test_status = "passed" if ok else "failed"
        artifacts["report"]["self_test_status"] = self_test_status
        artifacts["report"]["self_test_failures"] = errors
        if not ok:
            write_outputs(artifacts)
            if args.update_manifest:
                update_manifest(artifacts["report"], self_test_status)
            for error in errors:
                print(f"SELF-TEST-FAIL: {error}")
            return 1

    write_outputs(artifacts)
    if args.update_manifest:
        update_manifest(artifacts["report"], self_test_status)
    print(
        "P341 replay complete: "
        f"rows={artifacts['report']['row_policy']['total_rows']} "
        f"theorems={artifacts['report']['theorem_policy']['total_theorem_names']} "
        f"manifest_digests={artifacts['report']['digest_policy']['manifest_digest_entries']} "
        f"public_claim_supported_rows="
        f"{artifacts['report']['row_policy']['public_claim_supported_rows']} "
        f"self_test={self_test_status}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
