#!/usr/bin/env python3
"""Retained-field linter for P094 relation/dependency replay boundaries.

The linter intentionally inspects stored artifacts only.  It does not import or
run source generators from the source problems, because source-code
recomputation is not retained-field evidence for a recorded artifact.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
from typing import Any


WORK_ORDER_ID = "P094-W01-source-field-completeness-linter"
PROBLEM_ID = "problem_94"


def repo_root() -> Path:
    return Path(__file__).resolve().parents[3]


ROOT = repo_root()
PROBLEM_DIR = ROOT / "problem_94_relation_source_field_completeness_gate"
WORKSTREAM_DIR = PROBLEM_DIR / "workstreams" / WORK_ORDER_ID
REPORT_PATH = WORKSTREAM_DIR / "source_field_completeness_report.json"
REQUIRED_TABLE_JSON = WORKSTREAM_DIR / "required_field_table.json"
REQUIRED_TABLE_MD = WORKSTREAM_DIR / "required_field_table.md"
MANIFEST_PATH = PROBLEM_DIR / "artifacts" / "manifest.json"
RESULT_PATH = WORKSTREAM_DIR / "RESULT.md"
SCRIPT_PATH = Path(__file__).resolve()


SOURCE_ARTIFACTS = [
    {
        "id": "P018_W01_results",
        "path": "problem_18_public_relation_yield_null_model/workstreams/"
        "P018-W01-public-relation-yield-null-model/"
        "public_relation_yield_null_model_results.json",
        "kind": "json",
        "expected_label": "aggregate_only_relation_yield",
        "expected_boundary": (
            "Aggregate-only for strict replay: retained rows record counts and "
            "capped certificate summaries, not the all-recorded relation stream."
        ),
    },
    {
        "id": "P036_W01_report",
        "path": "problem_36_relation_matrix_rank_threshold_gate/workstreams/"
        "P036-W01-relation-rank-threshold-replay/"
        "relation_rank_threshold_report.json",
        "kind": "json",
        "expected_label": "named_row_rank_threshold_replay",
        "expected_boundary": (
            "Bounded named-row rank-threshold replay report, not an all-recorded "
            "P018 row-stream replay."
        ),
    },
    {
        "id": "P061_W01_lean",
        "path": "problem_61_finite_list_dependency_certificate_kernel/workstreams/"
        "P061-W01-finite-list-dependency-kernel/"
        "finite_list_dependency_kernel.lean",
        "kind": "text",
        "expected_label": "supplied_finite_list_dependency_endpoint",
        "expected_boundary": (
            "Supplied finite-list endpoint over explicit rows and supplied "
            "aggregate square-root/gcd obligations."
        ),
    },
    {
        "id": "P073_W01_report",
        "path": "problem_73_dependency_mask_minimality_gate/workstreams/"
        "P073-W01-supplied-mask-minimality-gate/"
        "supplied_mask_minimality_report.json",
        "kind": "json",
        "expected_label": "supplied_dependency_mask_minimality",
        "expected_boundary": (
            "Supplied-mask/minimality fixture over named rows and supplied "
            "parity vectors."
        ),
    },
    {
        "id": "P073_W02_bridge_note",
        "path": "problem_73_dependency_mask_minimality_gate/workstreams/"
        "P073-W02-appendix-boundary-bridge/"
        "appendix_boundary_bridge.md",
        "kind": "text",
        "expected_label": "supplied_dependency_mask_minimality",
        "expected_boundary": (
            "Paper-facing supplied-mask/minimality bridge note over named "
            "fixtures, not a relation-generation or strict certificate replay."
        ),
    },
]


REQUIRED_FIELD_TABLE = [
    {
        "claim_type": "aggregate_only_relation_yield",
        "required_fields": [
            "N",
            "bit_size",
            "sample_id or equivalent row label",
            "candidate_budget",
            "candidates_tested",
            "factor_base_bound",
            "factor_base_size or factor-base metadata",
            "relation_count",
            "dependency_count",
            "nontrivial_gcd_count",
            "relation_yield_per_100k or equivalent aggregate yield",
        ],
        "sufficient_for": (
            "Aggregate relation-yield/count statements for retained rows."
        ),
        "not_sufficient_for": (
            "Named-row rank replay, strict recorded-row rank replay, dependency "
            "minimality, or certificate replay from relation rows."
        ),
    },
    {
        "claim_type": "named_row_rank_threshold_replay",
        "required_fields": [
            "source_id and sample_or_row_id",
            "source_budget and source_budget_type",
            "relations_scanned",
            "final_rank",
            "parity_dimension",
            "factor_base_bound or equivalent factor-base metadata",
            "first_dependency_index when a threshold crossing is claimed",
            "first_dependency_source_index when a threshold crossing is claimed",
            "first_dependency_relation_indices when a dependency is claimed",
            "dependency_size when a dependency is claimed",
            "square_congruence_valid and threshold/certificate status fields",
        ],
        "sufficient_for": (
            "Finite named-row rank-threshold replay summaries whose source rows "
            "are named and whose dependency endpoints are recorded."
        ),
        "not_sufficient_for": (
            "All-recorded row-stream replay unless every relation row and parity "
            "vector is also retained."
        ),
    },
    {
        "claim_type": "strict_recorded_row_rank_replay",
        "required_fields": [
            "ordered relation stream with stable row order",
            "per-relation source label or source index",
            "per-relation x endpoint",
            "per-relation residual or equivalent y/residual endpoint",
            "per-relation exponent vector or GF(2) parity vector",
            "explicit sign convention for negative residuals",
            "ordered factor-base metadata including sign bit if used",
            "dependency masks or relation-index lists",
            "first_dependency_index when claimed",
            "first_dependency_source_index when claimed",
            "rank or row-reduction convention sufficient to replay thresholds",
        ],
        "sufficient_for": (
            "Strict replay of recorded relation rows and first-dependency rank "
            "thresholds without rerunning relation generation."
        ),
        "not_sufficient_for": (
            "A factor certificate unless aggregate square-root and gcd endpoint "
            "fields are also retained."
        ),
    },
    {
        "claim_type": "supplied_finite_list_dependency_endpoint",
        "required_fields": [
            "finite supplied relation list",
            "per-row x endpoint",
            "per-row y/residual endpoint",
            "per-row relation predicate proof or check",
            "aggregate x product or supplied aggregate x",
            "aggregate y product and supplied square root data",
            "dependency-square witness",
            "gcd branch endpoint hypotheses when a factor endpoint is claimed",
            "N for every endpoint",
        ],
        "sufficient_for": (
            "Finite supplied-list square-congruence and gcd-endpoint handoff."
        ),
        "not_sufficient_for": (
            "Relation generation, dependency discovery, mask minimality, or "
            "source-stream completeness."
        ),
    },
    {
        "claim_type": "supplied_dependency_mask_minimality",
        "required_fields": [
            "named row or fixture label",
            "source label",
            "dependency mask or relation-index list",
            "parity vectors or GF(2) parity encoding for selected rows",
            "validity predicate result",
            "minimality predicate result",
            "proper-submask witness when rejected",
            "earlier-prefix/source-index witness when rejected or claimed absent",
            "first_dependency_index/source indices when imported from replay rows",
        ],
        "sufficient_for": (
            "Supplied finite-mask validity/minimality side conditions over named "
            "rows."
        ),
        "not_sufficient_for": (
            "Dependency discovery, relation generation, or gcd factor endpoints "
            "without separate square-congruence and gcd certificate fields."
        ),
    },
    {
        "claim_type": "strict_square_congruence_gcd_certificate",
        "required_fields": [
            "N",
            "factor and cofactor when a nontrivial factor certificate is claimed",
            "factor*cofactor == N check or equivalent certificate field",
            "aggregate x and aggregate y/square-root endpoints",
            "x^2 mod N and y^2 mod N or square-congruence check",
            "gcd-minus and gcd-plus endpoints",
            "selected gcd branch",
            "dependency mask or relation indices producing the aggregate",
            "retained relation rows with x/residual endpoints",
            "retained exponent/parity vectors with sign convention",
            "factor-base metadata needed to replay the selected aggregate",
        ],
        "sufficient_for": (
            "Strict recorded-row square-congruence/gcd certificate replay."
        ),
        "not_sufficient_for": (
            "Claims about relation yield, smoothness improvement, dependency "
            "discovery speed, GNFS/lattice performance, or practical RSA breaks."
        ),
    },
]


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def load_artifact(spec: dict[str, str]) -> Any:
    path = ROOT / spec["path"]
    if spec["kind"] == "json":
        return json.loads(path.read_text())
    return path.read_text()


def row_field_summary(rows: list[Any]) -> dict[str, Any]:
    keys = set()
    nested_keys: dict[str, set[str]] = {}
    for row in rows:
        if not isinstance(row, dict):
            continue
        keys.update(row.keys())
        for key, value in row.items():
            if isinstance(value, dict):
                nested_keys.setdefault(key, set()).update(value.keys())
    return {
        "row_count": len(rows),
        "row_keys": sorted(keys),
        "nested_row_keys": {
            key: sorted(value) for key, value in sorted(nested_keys.items())
        },
    }


def all_rows_have(rows: list[Any], fields: list[str]) -> list[str]:
    missing = []
    for field in fields:
        if not rows or not all(isinstance(row, dict) and field in row for row in rows):
            missing.append(field)
    return missing


def any_row_has(rows: list[Any], field: str) -> bool:
    return any(isinstance(row, dict) and field in row for row in rows)


def nested_any_has(rows: list[Any], parent: str, child: str) -> bool:
    return any(
        isinstance(row, dict)
        and isinstance(row.get(parent), dict)
        and child in row[parent]
        for row in rows
    )


def has_nested_observed(rows: list[Any], field: str) -> bool:
    return any(
        isinstance(row, dict)
        and isinstance(row.get("observed"), dict)
        and field in row["observed"]
        for row in rows
    )


def has_nested_certificate(rows: list[Any], field: str) -> bool:
    return any(
        isinstance(row, dict)
        and isinstance(row.get("observed"), dict)
        and isinstance(row["observed"].get("certificate"), dict)
        and field in row["observed"]["certificate"]
        for row in rows
    ) or nested_any_has(rows, "certificate", field)


def pass_result(evidence: list[str]) -> dict[str, Any]:
    return {"pass": True, "missing_fields": [], "evidence": evidence}


def fail_result(missing: list[str], evidence: list[str] | None = None) -> dict[str, Any]:
    return {
        "pass": False,
        "missing_fields": sorted(dict.fromkeys(missing)),
        "evidence": evidence or [],
    }


def check_aggregate_only(data: Any) -> dict[str, Any]:
    if not isinstance(data, dict) or not isinstance(data.get("rows"), list):
        return fail_result(["rows[] aggregate table"])
    rows = data["rows"]
    required = [
        "N",
        "bit_size",
        "candidate_budget",
        "candidates_tested",
        "relation_count",
        "dependency_count",
        "nontrivial_gcd_count",
        "factor_base_bound",
        "factor_base_size",
    ]
    missing = all_rows_have(rows, required)
    if "aggregates" not in data:
        missing.append("aggregates")
    if not any_row_has(rows, "relation_yield_per_100k"):
        missing.append("relation_yield_per_100k")
    if missing:
        return fail_result(missing, ["rows present but aggregate fields incomplete"])
    return pass_result(
        [
            "rows[] retain N, budget, factor-base, relation/dependency/gcd counts",
            "top-level aggregates retained",
        ]
    )


def check_named_row_rank(data: Any) -> dict[str, Any]:
    if not isinstance(data, dict) or not isinstance(data.get("rows"), list):
        return fail_result(["rows[] named replay report"])
    rows = data["rows"]
    required = [
        "N",
        "source_id",
        "sample_or_row_id",
        "source_budget",
        "source_budget_type",
        "relations_scanned",
        "final_rank",
        "parity_dimension",
        "factor_base_bound",
        "first_dependency_index",
        "first_dependency_source_index",
        "first_dependency_relation_indices",
        "dependency_size",
        "square_congruence_valid",
        "threshold_note",
    ]
    missing = all_rows_have(rows, required)
    if missing:
        return fail_result(missing, ["rows present but named replay fields incomplete"])
    return pass_result(
        [
            "rows[] retain source_id/sample_or_row_id and rank-threshold endpoints",
            "dependency fields are present even when null for no-threshold rows",
        ]
    )


def check_strict_recorded_row_rank(data: Any) -> dict[str, Any]:
    missing = [
        "ordered relation stream",
        "per-relation source index/label",
        "per-relation x endpoint",
        "per-relation residual/y endpoint",
        "per-relation exponent vector or GF(2) parity vector",
        "sign convention tied to retained parity vectors",
        "dependency masks or full relation-index lists for recorded stream",
    ]
    evidence: list[str] = []
    if isinstance(data, dict) and isinstance(data.get("rows"), list):
        rows = data["rows"]
        evidence.append(f"rows[] count={len(rows)}")
        if (
            any_row_has(rows, "first_dependency_relation_indices")
            or has_nested_observed(rows, "first_dependency_relation_indices")
            or any_row_has(rows, "supplied_mask_relation_indices")
        ):
            missing.remove("dependency masks or full relation-index lists for recorded stream")
            evidence.append("named dependency relation indices retained")
        if any_row_has(rows, "relations") or "relation_stream" in data:
            missing.remove("ordered relation stream")
    return fail_result(missing, evidence)


def check_supplied_finite_list(data: Any) -> dict[str, Any]:
    if not isinstance(data, str):
        return fail_result(["Lean/text supplied finite-list endpoint"])
    markers = {
        "finite supplied relation list": "List (SuppliedRelationRow N)",
        "per-row x endpoint": "x : Nat",
        "per-row y/residual endpoint": "y : Nat",
        "per-row relation predicate": "RelationRow N x y",
        "aggregate x product": "aggregateXProduct",
        "aggregate y product": "aggregateYProduct",
        "dependency-square witness": "dependency_square",
        "square-congruence endpoint": "finiteListDependencySquareCongruence",
        "gcd minus endpoint": "finiteListDependencyGcdMinusFactor",
        "gcd plus endpoint": "finiteListDependencyGcdPlusFactor",
        "N endpoint": "FiniteListDependency\n    (N aggregateX aggregateY : Nat)",
    }
    missing = [name for name, marker in markers.items() if marker not in data]
    if missing:
        return fail_result(missing)
    return pass_result(list(markers.keys()))


def check_supplied_mask_minimality(data: Any) -> dict[str, Any]:
    if isinstance(data, dict) and isinstance(data.get("rows"), list):
        rows = data["rows"]
        missing = all_rows_have(rows, ["row_id", "source", "expected", "observed", "mismatches"])
        if not any(
            isinstance(row, dict)
            and (
                "supplied_mask_relation_indices" in row
                or (
                    isinstance(row.get("observed"), dict)
                    and "first_dependency_relation_indices" in row["observed"]
                )
            )
            for row in rows
        ):
            missing.append("dependency mask or relation-index list")
        if not any(
            isinstance(row, dict)
            and (
                "parity_vectors" in row
                or (
                    isinstance(row.get("observed"), dict)
                    and "parity_vectors" in row["observed"]
                )
            )
            for row in rows
        ):
            missing.append("parity vectors")
        if not any(
            isinstance(row, dict)
            and isinstance(row.get("observed"), dict)
            and isinstance(row["observed"].get("gate"), dict)
            for row in rows
        ):
            missing.append("gate validity/minimality object")
        if missing:
            return fail_result(missing, ["P073 JSON rows present"])
        return pass_result(
            [
                "rows[] retain row_id/source and expected-vs-observed fixtures",
                "observed.gate retains validity/minimality predicates",
                "selected parity vectors and mask/relation indices retained",
            ]
        )

    if isinstance(data, str):
        markers = {
            "fixture table": "| fixture | supplied mask | validity | minimality |",
            "P036/P014 named row": "P036/P014 `32-0`",
            "P036/P018 named row": "P036/P018 `32:0:uniform_residue_blake2b`",
            "toy supplied mask row": "P073 toy `toy-valid-nonminimal`",
            "supplied finite-mask boundary": "supplied finite-mask side condition",
        }
        missing = [name for name, marker in markers.items() if marker not in data]
        if missing:
            return fail_result(missing)
        return pass_result(list(markers.keys()))

    return fail_result(["P073 JSON report or bridge note text"])


def check_strict_square_congruence_gcd(data: Any) -> dict[str, Any]:
    missing = [
        "retained relation rows with x/residual endpoints",
        "retained exponent/parity vectors with sign convention",
        "factor-base metadata sufficient for selected aggregate",
        "dependency mask or relation indices producing aggregate",
        "aggregate x/y square-root endpoints",
        "gcd plus/minus endpoints",
        "factor/cofactor certificate fields",
    ]
    evidence: list[str] = []
    if isinstance(data, dict) and isinstance(data.get("rows"), list):
        rows = data["rows"]
        if (
            any_row_has(rows, "first_dependency_relation_indices")
            or has_nested_observed(rows, "first_dependency_relation_indices")
            or any_row_has(rows, "supplied_mask_relation_indices")
        ):
            missing.remove("dependency mask or relation indices producing aggregate")
            evidence.append("first_dependency_relation_indices retained")
        if has_nested_certificate(rows, "x_mod_N") or any(
            isinstance(row, dict)
            and isinstance(row.get("certificates"), list)
            and any(isinstance(cert, dict) and "x_mod_n" in cert for cert in row["certificates"])
            for row in rows
        ):
            missing.remove("aggregate x/y square-root endpoints")
            evidence.append("aggregate x/y certificate summaries retained")
        if has_nested_certificate(rows, "minus_gcd") or any(
            isinstance(row, dict)
            and isinstance(row.get("certificates"), list)
            and any(isinstance(cert, dict) and "gcd_minus" in cert for cert in row["certificates"])
            for row in rows
        ):
            missing.remove("gcd plus/minus endpoints")
            evidence.append("gcd endpoint summaries retained")
        if any(
            isinstance(row, dict)
            and (
                "factor" in row
                or (
                    isinstance(row.get("certificate"), dict)
                    and "factor" in row["certificate"]
                )
                or (
                    isinstance(row.get("certificates"), list)
                    and any(isinstance(cert, dict) and "factor" in cert for cert in row["certificates"])
                )
            )
            for row in rows
        ):
            missing.remove("factor/cofactor certificate fields")
            evidence.append("factor/cofactor fields retained")
        if any_row_has(rows, "factor_base_bound"):
            evidence.append("factor_base_bound retained, but not ordered factor-base/parity data")
    elif isinstance(data, str):
        if "SuppliedRelationRow" in data and "x : Nat" in data and "y : Nat" in data:
            missing.remove("retained relation rows with x/residual endpoints")
            evidence.append("supplied finite relation rows with x/y endpoints retained")
        if "aggregateXProduct" in data and "aggregateYProduct" in data:
            missing.remove("aggregate x/y square-root endpoints")
            evidence.append("aggregate product endpoints retained")
        if "GcdMinusFactor" in data and "GcdPlusFactor" in data:
            missing.remove("gcd plus/minus endpoints")
            evidence.append("gcd endpoint theorems retained")
    return fail_result(missing, evidence)


def claim_checks(data: Any) -> dict[str, dict[str, Any]]:
    return {
        "aggregate_only_relation_yield": check_aggregate_only(data),
        "named_row_rank_threshold_replay": check_named_row_rank(data),
        "strict_recorded_row_rank_replay": check_strict_recorded_row_rank(data),
        "supplied_finite_list_dependency_endpoint": check_supplied_finite_list(data),
        "supplied_dependency_mask_minimality": check_supplied_mask_minimality(data),
        "strict_square_congruence_gcd_certificate": check_strict_square_congruence_gcd(data),
    }


def observed_label(checks: dict[str, dict[str, Any]], expected: str) -> str:
    if checks.get(expected, {}).get("pass"):
        return expected
    for entry in REQUIRED_FIELD_TABLE:
        label = entry["claim_type"]
        if checks.get(label, {}).get("pass"):
            return label
    return "blocked_no_supported_classification"


def summarize_artifact(data: Any) -> dict[str, Any]:
    if isinstance(data, dict):
        summary = {"top_level_keys": sorted(data.keys())}
        if isinstance(data.get("rows"), list):
            summary["rows"] = row_field_summary(data["rows"])
        return summary
    if isinstance(data, str):
        return {
            "text_bytes": len(data.encode()),
            "line_count": len(data.splitlines()),
        }
    return {"type": type(data).__name__}


def build_report() -> dict[str, Any]:
    classifications = []
    for spec in SOURCE_ARTIFACTS:
        path = ROOT / spec["path"]
        data = load_artifact(spec)
        checks = claim_checks(data)
        label = observed_label(checks, spec["expected_label"])
        mismatch = label != spec["expected_label"]
        classifications.append(
            {
                "id": spec["id"],
                "path": spec["path"],
                "sha256": sha256_file(path),
                "expected_label": spec["expected_label"],
                "observed_label": label,
                "expected_boundary": spec["expected_boundary"],
                "expected_vs_observed_mismatch": mismatch,
                "artifact_summary": summarize_artifact(data),
                "claim_checks": checks,
                "primary_missing_fields": checks[spec["expected_label"]]["missing_fields"],
                "strict_replay_missing_fields": {
                    "strict_recorded_row_rank_replay": checks[
                        "strict_recorded_row_rank_replay"
                    ]["missing_fields"],
                    "strict_square_congruence_gcd_certificate": checks[
                        "strict_square_congruence_gcd_certificate"
                    ]["missing_fields"],
                },
            }
        )

    mismatch_count = sum(
        1 for row in classifications if row["expected_vs_observed_mismatch"]
    )
    return {
        "schema_version": 1,
        "problem_id": PROBLEM_ID,
        "work_order_id": WORK_ORDER_ID,
        "linter_boundary": (
            "Classifies retained source fields in named artifacts only; no "
            "relation generation, source-code recomputation, smoothness-yield "
            "claim, dependency-discovery claim, GNFS/lattice claim, or practical "
            "RSA-break claim is made."
        ),
        "required_field_table_path": str(REQUIRED_TABLE_JSON.relative_to(ROOT)),
        "source_artifact_count": len(classifications),
        "expected_vs_observed_mismatch_count": mismatch_count,
        "status": "pass" if mismatch_count == 0 else "blocked",
        "classifications": classifications,
    }


def write_required_table() -> None:
    REQUIRED_TABLE_JSON.write_text(
        json.dumps(
            {
                "schema_version": 1,
                "problem_id": PROBLEM_ID,
                "work_order_id": WORK_ORDER_ID,
                "claim_types": REQUIRED_FIELD_TABLE,
            },
            indent=2,
            sort_keys=True,
        )
        + "\n"
    )
    lines = [
        "# Required Field Table",
        "",
        "| claim type | required retained fields | sufficient for | not sufficient for |",
        "| --- | --- | --- | --- |",
    ]
    for row in REQUIRED_FIELD_TABLE:
        fields = "<br>".join(row["required_fields"])
        lines.append(
            f"| `{row['claim_type']}` | {fields} | "
            f"{row['sufficient_for']} | {row['not_sufficient_for']} |"
        )
    REQUIRED_TABLE_MD.write_text("\n".join(lines) + "\n")


def write_report() -> dict[str, Any]:
    write_required_table()
    report = build_report()
    REPORT_PATH.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    return report


def update_manifest() -> None:
    if MANIFEST_PATH.exists():
        manifest = json.loads(MANIFEST_PATH.read_text())
    else:
        manifest = {"problem": PROBLEM_ID, "artifacts": []}

    output_paths = [SCRIPT_PATH, REQUIRED_TABLE_JSON, REQUIRED_TABLE_MD, REPORT_PATH]
    if RESULT_PATH.exists():
        output_paths.append(RESULT_PATH)

    artifacts = []
    for path in output_paths:
        artifacts.append(
            {
                "path": str(path.relative_to(ROOT)),
                "sha256": sha256_file(path),
                "role": "P094 W01 linter output",
            }
        )

    source_paths = []
    for spec in SOURCE_ARTIFACTS:
        path = ROOT / spec["path"]
        source_paths.append(
            {
                "id": spec["id"],
                "path": spec["path"],
                "sha256": sha256_file(path),
                "expected_label": spec["expected_label"],
            }
        )

    entry = {
        "work_order_id": WORK_ORDER_ID,
        "status": "complete",
        "commands": [
            "python3 problem_94_relation_source_field_completeness_gate/workstreams/"
            "P094-W01-source-field-completeness-linter/"
            "source_field_completeness_linter.py --self-test",
            "python3 problem_94_relation_source_field_completeness_gate/workstreams/"
            "P094-W01-source-field-completeness-linter/"
            "source_field_completeness_linter.py",
            "python3 -m json.tool problem_94_relation_source_field_completeness_gate/"
            "workstreams/P094-W01-source-field-completeness-linter/"
            "source_field_completeness_report.json >/dev/null",
            "python3 -m json.tool problem_94_relation_source_field_completeness_gate/"
            "workstreams/P094-W01-source-field-completeness-linter/"
            "required_field_table.json >/dev/null",
            "python3 problem_94_relation_source_field_completeness_gate/workstreams/"
            "P094-W01-source-field-completeness-linter/"
            "source_field_completeness_linter.py --update-manifest",
            "python3 -m json.tool problem_94_relation_source_field_completeness_gate/"
            "artifacts/manifest.json >/dev/null",
        ],
        "parameters": {
            "classification_basis": "retained artifact fields only",
            "source_code_recomputation_counted_as_retained_field_pass": False,
        },
        "outputs": artifacts,
        "sources": source_paths,
    }

    manifest["problem"] = PROBLEM_ID
    manifest.setdefault("created_at", "2026-05-22T20:43:14Z")
    manifest["artifacts"] = [
        item
        for item in manifest.get("artifacts", [])
        if item.get("work_order_id") != WORK_ORDER_ID
    ]
    manifest["artifacts"].append(entry)
    MANIFEST_PATH.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n")


def self_test() -> None:
    report = write_report()
    assert report["expected_vs_observed_mismatch_count"] == 0, report
    rows = {row["id"]: row for row in report["classifications"]}
    assert rows["P018_W01_results"]["observed_label"] == "aggregate_only_relation_yield"
    assert rows["P036_W01_report"]["observed_label"] == "named_row_rank_threshold_replay"
    assert (
        rows["P061_W01_lean"]["observed_label"]
        == "supplied_finite_list_dependency_endpoint"
    )
    assert (
        rows["P073_W01_report"]["observed_label"]
        == "supplied_dependency_mask_minimality"
    )
    assert (
        rows["P073_W02_bridge_note"]["observed_label"]
        == "supplied_dependency_mask_minimality"
    )
    p018_missing = rows["P018_W01_results"]["strict_replay_missing_fields"][
        "strict_recorded_row_rank_replay"
    ]
    assert "per-relation exponent vector or GF(2) parity vector" in p018_missing
    assert "ordered relation stream" in p018_missing
    p036_missing = rows["P036_W01_report"]["strict_replay_missing_fields"][
        "strict_recorded_row_rank_replay"
    ]
    assert "per-relation exponent vector or GF(2) parity vector" in p036_missing


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--update-manifest", action="store_true")
    args = parser.parse_args()

    if args.self_test:
        self_test()
    else:
        write_report()

    if args.update_manifest:
        update_manifest()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
