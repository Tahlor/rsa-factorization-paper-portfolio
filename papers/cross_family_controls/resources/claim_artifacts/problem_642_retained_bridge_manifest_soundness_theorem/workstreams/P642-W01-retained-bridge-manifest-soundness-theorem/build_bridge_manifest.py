#!/usr/bin/env python3
"""Build the P642 retained-bridge manifest from named predecessor reports."""

from __future__ import annotations

import argparse
import csv
import json
import re
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any


WORK_ORDER_ID = "P642-W01-retained-bridge-manifest-soundness-theorem"
SCHEMA_VERSION = "p642_retained_bridge_manifest_soundness_v1"
VALIDATOR = Path(
    "problem_11_proof_carrying_factor_certificate_kernel/"
    "workstreams/P011-W02-certificate-format-spec/validate_certificates.py"
)


@dataclass(frozen=True)
class FamilyConfig:
    family_id: str
    family_label: str
    report_arg: str
    fixture_arg: str
    row_key: str
    fixture_counter_name: str
    retained_payload_fields: tuple[str, ...]


FAMILIES = (
    FamilyConfig(
        "P615",
        "cfrac",
        "p615_report",
        "p615_fixtures",
        "bridge_rows",
        "p011_generated_positive_fixtures",
        ("p437_certificate_id", "p545_witness_id", "source_digest"),
    ),
    FamilyConfig(
        "P616",
        "prime_lattice_relation_dependency",
        "p616_report",
        "p616_fixtures",
        "bridge_rows",
        "p011_generated_positive_fixtures",
        ("retained_aggregate_X", "retained_aggregate_Y", "row_id", "same_row_controls.source_row_identity_retained"),
    ),
    FamilyConfig(
        "P617",
        "coppersmith",
        "p617_report",
        "p617_fixtures",
        "accepted_sources",
        "p011_generated_exact_root_fixtures",
        ("root_payload_source_id", "source_p506_fixture_row_id", "witness_id"),
    ),
    FamilyConfig(
        "P618",
        "multiplier_factor_certificate",
        "p618_report",
        "p618_fixtures",
        "bridge_rows",
        "p011_generated_multiplier_fixtures",
        ("p465_row_id", "p523_source_row_represented", "fixture_id"),
    ),
    FamilyConfig(
        "P619",
        "square_gap_fermat",
        "p619_report",
        "p619_fixtures",
        "fixture_cases",
        "p011_generated_exact_witness_fixtures",
        ("source.exact_witness_payload", "source.source_status", "source.row_id"),
    ),
    FamilyConfig(
        "P621",
        "residue_modular_sqrt_discriminant",
        "p621_report",
        "p621_fixtures",
        "emitted_rows",
        "p011_generated_residue_fixtures",
        ("p480_witness_id", "p524_witness_id", "source_label", "source_p466_row_id"),
    ),
    FamilyConfig(
        "P622",
        "carry_bits_mixed_radix",
        "p622_report",
        "p622_fixtures",
        "emitted_fixture_rows",
        "p011_generated_carry_fixtures",
        ("p529_partition_row_id", "source_p456_row_id", "window_pattern"),
    ),
    FamilyConfig(
        "P623",
        "phi_lambda_reciprocal",
        "p623_report",
        "p623_fixtures",
        "emitted_rows",
        "p011_generated_phi_lambda_fixtures",
        ("source_problem", "source_row_id", "leakage_kind"),
    ),
)

SEARCH_COUNTER_NAMES = {
    "broad_factor_search_runs",
    "broad_residue_search_count",
    "carry_search_count",
    "cfrac_relation_generation_count",
    "coppersmith_execution_count",
    "coppersmith_execution_runs",
    "coppersmith_reduction_runs",
    "dependency_discovery_count",
    "dependency_solving_count",
    "divisor_search_count",
    "factor_search_count",
    "fermat_scan_count",
    "gnfs_execution_count",
    "gnfs_execution_runs",
    "hidden_bit_search_count",
    "lattice_reduction_execution_count",
    "lattice_reduction_runs",
    "leakage_search_count",
    "modular_sqrt_search_runs",
    "multiplier_search_count",
    "new_square_gap_search_count",
    "relation_generation_count",
    "remote_or_gpu_execution_count",
}

OPTIONAL_COUNTER_NAMES = sorted(
    SEARCH_COUNTER_NAMES
    | {
        "field_inferred_count",
        "field_inferred_count",
        "invented_cofactor_count",
        "invented_counter_count",
        "invented_exact_root_count",
        "invented_factor_pair_count",
        "invented_field_acceptances",
        "invented_gap_count",
        "invented_identity_acceptances",
        "invented_identity_count",
        "invented_join_key_count",
        "invented_lift_payload_count",
        "invented_midpoint_count",
        "invented_payload_count",
        "invented_payload_field_count",
        "invented_product_check_count",
        "invented_relation_identity",
        "invented_row_identity_acceptances",
        "invented_row_identity_count",
        "invented_row_identity_acceptances",
        "invented_row_identity_count",
        "invalid_fixture_output_count",
        "unsupported_factor_claims",
    }
)

CSV_COLUMNS = [
    "family_id",
    "problem_id",
    "family_label",
    "report_path",
    "fixture_json_path",
    "report_status",
    "schema_version",
    "emitted_bridge_or_fixture_row_count",
    "fixture_case_count",
    "p011_fixture_family_count",
    "accepted_p011_validator_case_count",
    "invalid_fixture_output_count",
    "retained_payload_evidence_field_names",
    "fixture_family_output_field_names",
    "search_counter_names",
    "search_counter_total",
    "unsupported_factor_counter_names",
    "unsupported_factor_claims",
    "invented_or_inferred_counter_names",
    "invented_counter_count",
    "absent_counter_names",
    "blocker_verdict",
    "blocker_reasons",
]


class ManifestError(Exception):
    pass


def load_json(path: Path) -> Any:
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def get_path(obj: Any, dotted: str) -> Any:
    current = obj
    for part in dotted.split("."):
        if not isinstance(current, dict) or part not in current:
            return None
        current = current[part]
    return current


def counter_maps(report: dict[str, Any]) -> list[dict[str, Any]]:
    maps = []
    for key in ("counters", "aggregate_counters"):
        value = report.get(key)
        if isinstance(value, dict):
            maps.append(value)
    return maps


def counter_value(report: dict[str, Any], name: str) -> int | None:
    for counters in counter_maps(report):
        if name in counters:
            value = counters[name]
            if isinstance(value, bool) or not isinstance(value, int):
                raise ManifestError(f"{name} is not an integer counter")
            return value
    return None


def collect_counters(report: dict[str, Any], names: set[str] | None = None) -> dict[str, int]:
    found: dict[str, int] = {}
    for counters in counter_maps(report):
        for name, value in counters.items():
            if names is not None and name not in names:
                continue
            if isinstance(value, bool) or not isinstance(value, int):
                continue
            found[name] = value
    return found


def fixture_case_fields(fixtures: dict[str, Any]) -> list[str]:
    fields: set[str] = set()
    for top_key in fixtures:
        if top_key != "cases":
            fields.add(top_key)
    cases = fixtures.get("cases")
    if isinstance(cases, list) and cases and isinstance(cases[0], dict):
        for key in cases[0]:
            fields.add(f"cases[].{key}")
        cert = cases[0].get("certificate")
        if isinstance(cert, dict):
            for key in cert:
                fields.add(f"cases[].certificate.{key}")
    return sorted(fields)


def fixture_variants(fixtures: dict[str, Any]) -> list[str]:
    variants: set[str] = set()
    for case in fixtures.get("cases", []):
        if not isinstance(case, dict):
            continue
        cert = case.get("certificate")
        if isinstance(cert, dict) and isinstance(cert.get("variant"), str):
            variants.add(cert["variant"])
    return sorted(variants)


def run_p011_validator(fixture_path: Path) -> dict[str, Any]:
    completed = subprocess.run(
        [sys.executable, str(VALIDATOR), str(fixture_path)],
        check=False,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    summary = re.search(
        r"summary: accepted=(?P<accepted>\d+) rejected=(?P<rejected>\d+) failures=(?P<failures>\d+)",
        completed.stdout,
    )
    parsed = {name: None for name in ("accepted", "rejected", "failures")}
    if summary:
        parsed = {name: int(summary.group(name)) for name in parsed}
    return {
        "command": f"{sys.executable} {VALIDATOR} {fixture_path}",
        "returncode": completed.returncode,
        "stdout": completed.stdout,
        "stderr": completed.stderr,
        **parsed,
    }


def normalize_family(config: FamilyConfig, args: argparse.Namespace) -> dict[str, Any]:
    report_path = Path(getattr(args, config.report_arg))
    fixture_path = Path(getattr(args, config.fixture_arg))
    blocker_reasons: list[str] = []

    try:
        report = load_json(report_path)
    except Exception as exc:  # noqa: BLE001 - report must fail closed with reason.
        return missing_row(config, report_path, fixture_path, f"missing_or_unparsable_report:{exc}")
    try:
        fixtures = load_json(fixture_path)
    except Exception as exc:  # noqa: BLE001 - fixture must fail closed with reason.
        return missing_row(config, report_path, fixture_path, f"missing_or_unparsable_fixture:{exc}")

    if not isinstance(report, dict):
        return missing_row(config, report_path, fixture_path, "report_json_not_object")
    if not isinstance(fixtures, dict):
        return missing_row(config, report_path, fixture_path, "fixture_json_not_object")

    rows = report.get(config.row_key)
    if not isinstance(rows, list):
        blocker_reasons.append(f"missing_required_row_list:{config.row_key}")
        rows = []
    row_count = len(rows)
    first_row = rows[0] if rows and isinstance(rows[0], dict) else {}

    cases = fixtures.get("cases")
    if not isinstance(cases, list):
        blocker_reasons.append("missing_fixture_cases")
        cases = []
    fixture_case_count = len(cases)

    validator = run_p011_validator(fixture_path)
    if validator["returncode"] != 0 or validator["failures"] not in (0, None):
        blocker_reasons.append("p011_validator_failed")

    retained_fields = [
        field for field in config.retained_payload_fields if get_path(first_row, field) is not None
    ]
    if not retained_fields:
        blocker_reasons.append("missing_required_retained_payload_evidence")

    report_status = report.get("status")
    if not isinstance(report_status, str):
        blocker_reasons.append("missing_required_report_status")
        report_status = ""
    elif report_status not in {"pass", "passed", "complete"}:
        blocker_reasons.append(f"nonpassing_report_status:{report_status}")

    invalid_fixture_output_count = counter_value(report, "invalid_fixture_output_count")
    if invalid_fixture_output_count is None:
        blocker_reasons.append("missing_required_invalid_fixture_output_count")
        invalid_fixture_output_count = -1
    elif invalid_fixture_output_count != 0:
        blocker_reasons.append("nonzero_invalid_fixture_output_count")

    factor_search_count = counter_value(report, "factor_search_count")
    if factor_search_count is None:
        blocker_reasons.append("missing_required_factor_search_count")

    unsupported_factor_claims = counter_value(report, "unsupported_factor_claims")
    if unsupported_factor_claims is None:
        blocker_reasons.append("missing_required_unsupported_factor_claims")
        unsupported_factor_claims = -1
    elif unsupported_factor_claims != 0:
        blocker_reasons.append("nonzero_unsupported_factor_claims")

    search_counters = collect_counters(report, SEARCH_COUNTER_NAMES)
    search_counter_total = sum(search_counters.values())
    if search_counter_total != 0:
        blocker_reasons.append("nonzero_search_or_execution_counters")

    invented_counters = {
        name: value
        for name, value in collect_counters(report).items()
        if "invented" in name or "inferred" in name
    }
    invented_counter_count = sum(invented_counters.values())
    if invented_counter_count != 0:
        blocker_reasons.append("nonzero_invented_or_inferred_counters")

    variants = fixture_variants(fixtures)
    p011_compatible_fixture_output = bool(cases) and all(
        variant in {"direct_product", "square_congruence_gcd_minus", "square_congruence_gcd_plus"}
        for variant in variants
    )
    if not p011_compatible_fixture_output:
        blocker_reasons.append("fixture_output_not_p011_compatible")

    all_counter_names = set().union(*(counters.keys() for counters in counter_maps(report))) if counter_maps(report) else set()
    absent_counter_names = sorted(name for name in OPTIONAL_COUNTER_NAMES if name not in all_counter_names)

    blocker_verdict = "pass" if not blocker_reasons else "blocker"
    return {
        "family_id": config.family_id,
        "problem_id": report.get("problem_id", f"problem_{config.family_id[1:]}"),
        "family_label": config.family_label,
        "report_arg": config.report_arg,
        "fixture_arg": config.fixture_arg,
        "report_path": str(report_path),
        "fixture_json_path": str(fixture_path),
        "report_status": report_status,
        "schema_version": report.get("schema_version", fixtures.get("schema_version", "")),
        "emitted_bridge_or_fixture_row_count": row_count,
        "fixture_case_count": fixture_case_count,
        "p011_fixture_family_count": 1 if cases else 0,
        "accepted_p011_validator_case_count": validator["accepted"],
        "p011_validator": validator,
        "invalid_fixture_output_count": invalid_fixture_output_count,
        "retained_payload_evidence_field_names": retained_fields,
        "configured_retained_payload_evidence_field_names": list(config.retained_payload_fields),
        "fixture_family_output_field_names": fixture_case_fields(fixtures),
        "fixture_variants": variants,
        "search_counter_names": sorted(search_counters),
        "search_counters": search_counters,
        "search_counter_total": search_counter_total,
        "unsupported_factor_counter_names": ["unsupported_factor_claims"],
        "unsupported_factor_claims": unsupported_factor_claims,
        "invented_or_inferred_counter_names": sorted(invented_counters),
        "invented_or_inferred_counters": invented_counters,
        "invented_counter_count": invented_counter_count,
        "absent_counter_names": absent_counter_names,
        "p011_compatible_fixture_output": p011_compatible_fixture_output,
        "retained_payload_evidence_present": bool(retained_fields),
        "blocker_verdict": blocker_verdict,
        "blocker_reasons": blocker_reasons,
    }


def missing_row(config: FamilyConfig, report_path: Path, fixture_path: Path, reason: str) -> dict[str, Any]:
    missing_report = "report" in reason
    missing_fixture = "fixture" in reason
    return {
        "family_id": config.family_id,
        "problem_id": f"problem_{config.family_id[1:]}",
        "family_label": config.family_label,
        "report_arg": config.report_arg,
        "fixture_arg": config.fixture_arg,
        "report_path": str(report_path),
        "fixture_json_path": str(fixture_path),
        "report_status": "",
        "schema_version": "",
        "emitted_bridge_or_fixture_row_count": 0,
        "fixture_case_count": 0,
        "p011_fixture_family_count": 0,
        "accepted_p011_validator_case_count": 0,
        "p011_validator": None,
        "invalid_fixture_output_count": -1,
        "retained_payload_evidence_field_names": [],
        "configured_retained_payload_evidence_field_names": list(config.retained_payload_fields),
        "fixture_family_output_field_names": [],
        "fixture_variants": [],
        "search_counter_names": [],
        "search_counters": {},
        "search_counter_total": 0,
        "unsupported_factor_counter_names": [],
        "unsupported_factor_claims": -1,
        "invented_or_inferred_counter_names": [],
        "invented_or_inferred_counters": {},
        "invented_counter_count": 0,
        "absent_counter_names": OPTIONAL_COUNTER_NAMES,
        "p011_compatible_fixture_output": False,
        "retained_payload_evidence_present": False,
        "blocker_verdict": "blocker",
        "blocker_reasons": [reason],
        "missing_report": missing_report,
        "missing_fixture": missing_fixture,
    }


def summarize(rows: list[dict[str, Any]]) -> dict[str, Any]:
    return {
        "bridge_count": len(rows),
        "p011_fixture_family_count": sum(row["p011_fixture_family_count"] for row in rows),
        "fixture_case_count": sum(row["fixture_case_count"] for row in rows),
        "accepted_p011_validator_case_count": sum(row["accepted_p011_validator_case_count"] or 0 for row in rows),
        "missing_report_count": sum(1 for row in rows if row.get("missing_report")),
        "missing_fixture_count": sum(1 for row in rows if row.get("missing_fixture")),
        "retained_payload_missing_count": sum(1 for row in rows if not row["retained_payload_evidence_present"]),
        "search_counter_total": sum(row["search_counter_total"] for row in rows),
        "unsupported_factor_claims_total": sum(
            row["unsupported_factor_claims"] for row in rows if row["unsupported_factor_claims"] > 0
        ),
        "invalid_fixture_output_total": sum(
            row["invalid_fixture_output_count"] for row in rows if row["invalid_fixture_output_count"] > 0
        ),
        "invented_counter_count": sum(row["invented_counter_count"] for row in rows),
        "blocker_row_count": sum(1 for row in rows if row["blocker_verdict"] != "pass"),
    }


def load_p632_boundary(path: str) -> dict[str, Any]:
    try:
        report = load_json(Path(path))
    except Exception as exc:  # noqa: BLE001 - boundary note should not hide P642 rows.
        return {"status": "unavailable", "path": path, "error": str(exc)}
    return {
        "status": "loaded",
        "path": path,
        "artifact_kind": report.get("artifact_kind"),
        "claim_boundary": report.get("claim_boundary"),
        "mutation_row_count": len(report.get("normalized_rows", []))
        if isinstance(report.get("normalized_rows"), list)
        else None,
        "boundary_separation": (
            "P632 covers post-bridge mutation-suite reports; P642 covers retained "
            "bridge report manifest predicates and does not replay P632 mutation rows."
        ),
    }


def write_csv(rows: list[dict[str, Any]], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=CSV_COLUMNS)
        writer.writeheader()
        for row in rows:
            writer.writerow(
                {
                    column: serialize_cell(row.get(column, ""))
                    for column in CSV_COLUMNS
                }
            )


def serialize_cell(value: Any) -> str:
    if isinstance(value, list):
        return ";".join(str(item) for item in value)
    if isinstance(value, dict):
        return ";".join(f"{key}={value[key]}" for key in sorted(value))
    if value is None:
        return ""
    return str(value)


def lean_bool(value: bool) -> str:
    return "true" if value else "false"


def write_lean(rows: list[dict[str, Any]], totals: dict[str, Any], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    row_terms = []
    for row in rows:
        row_terms.append(
            "  { "
            f"retainedPayloadEvidence := {lean_bool(row['retained_payload_evidence_present'])}, "
            f"p011FixtureOutput := {lean_bool(row['p011_compatible_fixture_output'])}, "
            f"invalidFixtureOutputCount := {max(row['invalid_fixture_output_count'], 0)}, "
            f"searchCounterTotal := {row['search_counter_total']}, "
            f"unsupportedFactorClaims := {max(row['unsupported_factor_claims'], 0)}, "
            f"inventedCounterCount := {row['invented_counter_count']}, "
            f"blockerRow := {lean_bool(row['blocker_verdict'] != 'pass')} "
            "}"
        )
    rows_text = ",\n".join(row_terms)
    path.write_text(
        "\n".join(
            [
                "import Std",
                "",
                "namespace P642",
                "",
                "structure BridgeRow where",
                "  retainedPayloadEvidence : Bool",
                "  p011FixtureOutput : Bool",
                "  invalidFixtureOutputCount : Nat",
                "  searchCounterTotal : Nat",
                "  unsupportedFactorClaims : Nat",
                "  inventedCounterCount : Nat",
                "  blockerRow : Bool",
                "deriving DecidableEq, Repr",
                "",
                "def BridgeRow.soundBool (r : BridgeRow) : Bool :=",
                "  r.retainedPayloadEvidence && r.p011FixtureOutput &&",
                "  r.invalidFixtureOutputCount == 0 && r.searchCounterTotal == 0 &&",
                "  r.unsupportedFactorClaims == 0 && r.inventedCounterCount == 0 && !r.blockerRow",
                "",
                "def BridgeRow.sound (r : BridgeRow) : Prop := r.soundBool = true",
                "",
                "def retainedBridgeRows : List BridgeRow := [",
                rows_text,
                "]",
                "",
                f"def bridgeCount : Nat := {totals['bridge_count']}",
                f"def p011FixtureFamilyCount : Nat := {totals['p011_fixture_family_count']}",
                f"def retainedPayloadMissingCount : Nat := {totals['retained_payload_missing_count']}",
                f"def searchCounterTotal : Nat := {totals['search_counter_total']}",
                f"def unsupportedFactorClaimsTotal : Nat := {totals['unsupported_factor_claims_total']}",
                f"def invalidFixtureOutputTotal : Nat := {totals['invalid_fixture_output_total']}",
                f"def inventedCounterCount : Nat := {totals['invented_counter_count']}",
                f"def blockerRowCount : Nat := {totals['blocker_row_count']}",
                "",
                "theorem bridge_count_eight : bridgeCount = 8 := by native_decide",
                "theorem retained_bridge_rows_length : retainedBridgeRows.length = 8 := by native_decide",
                "theorem retained_bridge_manifest_sound :",
                "    retainedBridgeRows.all BridgeRow.soundBool = true :=",
                "  by native_decide",
                "theorem retained_bridge_manifest_totals_sound :",
                "    retainedPayloadMissingCount = 0 ∧ searchCounterTotal = 0 ∧",
                "    unsupportedFactorClaimsTotal = 0 ∧ invalidFixtureOutputTotal = 0 ∧",
                "    inventedCounterCount = 0 ∧ blockerRowCount = 0 :=",
                "  by native_decide",
                "",
                "end P642",
                "",
            ]
        ),
        encoding="utf-8",
    )


def write_report(rows: list[dict[str, Any]], totals: dict[str, Any], args: argparse.Namespace) -> None:
    report = {
        "schema_version": SCHEMA_VERSION,
        "problem_id": "problem_642",
        "work_order_id": WORK_ORDER_ID,
        "artifact_kind": "retained_bridge_manifest_soundness_theorem",
        "status": "pass" if totals["blocker_row_count"] == 0 else "blocked",
        "claim_boundary": (
            "Cross-family retained-bridge manifest theorem over the eight completed "
            "local toy proof-carrying bridge reports P615/P616/P617/P618/P619/P621/P622/P623 only."
        ),
        "soundness_predicate": {
            "defined_before_totals": True,
            "required_fields": [
                "report_status",
                "fixture output path",
                "retained-payload evidence",
                "invalid-fixture counter",
                "factor-search counter",
                "unsupported-factor counter",
            ],
            "row_satisfies_p642_if": [
                "retained certificate payload source is present",
                "P011-compatible direct-product or square-congruence fixture output is present",
                "invalid fixture output count is zero",
                "factor-search and factor-recovery counters are zero",
                "Coppersmith/lattice/GNFS/search execution counters are zero",
                "unsupported factor claims are zero",
                "invented-field or inferred-field acceptances are zero",
                "no blocker row is recorded",
            ],
            "optional_counter_absence_policy": "record absent_counter_names without inventing values",
            "required_counter_absence_policy": "blocker_row",
        },
        "duplicate_boundary": {
            "portfolio_graph_status": (
                "P642 is dashboard-active and not listed among active duplicate/supersession alerts "
                "in the 2026-05-24T23:43:50+00:00 generated graph."
            ),
            "p632_boundary": load_p632_boundary(args.p632_report),
            "per_family_bridge_replays": 0,
            "p632_mutation_rows_replayed": 0,
        },
        "totals": totals,
        "normalized_rows": rows,
        "outputs": {
            "report_json": str(args.out_json),
            "retained_bridge_manifest_rows_csv": str(args.out_csv),
            "lean_file": str(args.out_lean),
        },
    }
    Path(args.out_json).parent.mkdir(parents=True, exist_ok=True)
    Path(args.out_json).write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    for config in FAMILIES:
        parser.add_argument(f"--{config.report_arg.replace('_', '-')}", required=True)
        parser.add_argument(f"--{config.fixture_arg.replace('_', '-')}", required=True)
    parser.add_argument("--p632-report", required=True)
    parser.add_argument("--out-json", required=True)
    parser.add_argument("--out-csv", required=True)
    parser.add_argument("--out-lean", required=True)
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    if not VALIDATOR.exists():
        print(f"missing P011 validator: {VALIDATOR}", file=sys.stderr)
        return 2
    rows = [normalize_family(config, args) for config in FAMILIES]
    totals = summarize(rows)
    write_csv(rows, Path(args.out_csv))
    write_lean(rows, totals, Path(args.out_lean))
    write_report(rows, totals, args)
    return 0 if totals["blocker_row_count"] == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
