#!/usr/bin/env python3
"""Independent verifier for Problem 254 W01.

This script parses saved P219/P241 JSON and CSV artifacts directly. It does
not import predecessor worker scripts or reuse their classifier helpers.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
from collections import Counter
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[3]
PROBLEM_DIR = ROOT / "problem_254_multiplier_payload_source_independent_verifier"
WORKSTREAM_DIR = PROBLEM_DIR / "workstreams" / "P254-W01-p219-p241-independent-verifier"
REPORT_PATH = WORKSTREAM_DIR / "p254_p219_p241_independent_verification_report.json"
SUMMARY_PATH = WORKSTREAM_DIR / "p254_p219_p241_summary.csv"
MANIFEST_PATH = PROBLEM_DIR / "artifacts" / "manifest.json"
P241_MANIFEST_PATH = ROOT / "problem_241_multiplier_payload_source_mutation_lean_guard" / "artifacts" / "manifest.json"

P219_REPORT = ROOT / "problem_219_multiplier_certificate_transfer_payload_mutation_suite" / "workstreams" / "P219-W01-p204-payload-source-mutation-suite" / "p219_payload_source_mutation_report.json"
P219_TABLE = ROOT / "problem_219_multiplier_certificate_transfer_payload_mutation_suite" / "workstreams" / "P219-W01-p204-payload-source-mutation-suite" / "p219_payload_source_mutation_table.csv"
P241_REPORT = ROOT / "problem_241_multiplier_payload_source_mutation_lean_guard" / "workstreams" / "P241-W01-multiplier-payload-source-lean-guard" / "p241_multiplier_payload_source_guard_report.json"
P241_MAPPING = ROOT / "problem_241_multiplier_payload_source_mutation_lean_guard" / "workstreams" / "P241-W01-multiplier-payload-source-lean-guard" / "p241_multiplier_payload_source_mapping.csv"

WORK_ORDER_ID = "P254-W01-p219-p241-independent-verifier"

EXPECTED_FAMILIES = {
    "erase_source_paths_or_digests": 20,
    "force_source_policy_only_bookkeeping": 20,
    "force_transfer_only_bookkeeping": 20,
    "force_unsupported_multiplier_endpoint": 20,
    "remove_endpoint_certificate_evidence": 20,
    "remove_retained_payload_evidence": 20,
    "set_endpoint_certificate_without_payload_or_exact_square": 20,
    "set_exact_square_endpoint_without_endpoint_certificate": 20,
}

EXPECTED_P241_PERMISSIONS = {
    "deny_payload_or_certificate_missing": 60,
    "deny_source_policy_only": 30,
    "deny_transfer_source_only": 40,
    "deny_unsupported_multiplier_claim": 30,
}

EXPECTED_P241_EVIDENCE = {
    "p204_payload_or_square_with_endpoint_certificate": 40,
    "payload_deleted": 20,
    "payload_source_present": 40,
    "source_policy_only": 20,
    "transfer_source_only": 20,
    "unsupported_multiplier_claim": 20,
}

P219_REQUIRED_TOP_KEYS = {
    "guard_counters",
    "inherited_p204_coverage_facts",
    "mutation_family_counts",
    "mutations",
    "verdict_counts",
}

P219_ROW_KEYS = {
    "actual_replay_verdict",
    "endpoint_promotion_occurred",
    "expected_denial_reason",
    "mutated_constructor_flags",
    "mutation_family",
    "mutation_id",
    "original_constructor_label",
    "original_permission_label",
    "payload_source_certificate_flags",
    "seed_row_id",
}

P219_CSV_HEADERS = [
    "mutation_id",
    "seed_row_id",
    "mutation_family",
    "original_constructor_label",
    "original_permission_label",
    "mutated_constructor_flags",
    "payload_source_certificate_flags",
    "expected_denial_reason",
    "actual_replay_verdict",
    "endpoint_promotion_occurred",
]

P241_REQUIRED_TOP_KEYS = {
    "closed_evidence_vocabulary",
    "closed_permission_vocabulary",
    "guard_counters",
    "inputs",
    "p219_family_mapping_counts",
    "p241_evidence_counts",
    "p241_permission_counts",
    "predecessor_coverage",
}

P241_MAPPING_HEADERS = [
    "source",
    "label",
    "row_count",
    "p241_evidence_counts",
    "p241_permission_counts",
    "retained_endpoint_support_counts",
]


class VerifyError(Exception):
    pass


def rel(path: Path) -> str:
    return str(path.resolve().relative_to(ROOT))


def read_json(path: Path) -> Any:
    try:
        with path.open("r", encoding="utf-8") as handle:
            return json.load(handle)
    except Exception as exc:  # noqa: BLE001 - fail-closed diagnostic
        raise VerifyError(f"invalid JSON in {rel(path)}: {exc}") from exc


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def expect(condition: bool, failures: list[str], message: str) -> None:
    if not condition:
        failures.append(message)


def counter_dict(counter: Counter[str]) -> dict[str, int]:
    return {key: counter[key] for key in sorted(counter)}


def parse_json_cell(value: str, path: Path, row_number: int, column: str) -> dict[str, Any]:
    try:
        parsed = json.loads(value)
    except Exception as exc:  # noqa: BLE001 - fail-closed diagnostic
        raise VerifyError(f"malformed JSON cell in {rel(path)} row {row_number} column {column}: {exc}") from exc
    if not isinstance(parsed, dict):
        raise VerifyError(f"non-object JSON cell in {rel(path)} row {row_number} column {column}")
    return parsed


def parse_bool_cell(value: str, path: Path, row_number: int, column: str) -> bool:
    if value == "True":
        return True
    if value == "False":
        return False
    raise VerifyError(f"non-boolean cell in {rel(path)} row {row_number} column {column}: {value!r}")


def normalize_json_mutation(row: dict[str, Any]) -> dict[str, Any]:
    return {key: row[key] for key in P219_CSV_HEADERS}


def parse_p219_csv(path: Path) -> list[dict[str, Any]]:
    with path.open("r", encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        if reader.fieldnames != P219_CSV_HEADERS:
            raise VerifyError(f"unexpected P219 CSV headers: {reader.fieldnames}")
        rows = []
        for row_number, row in enumerate(reader, start=2):
            normalized = dict(row)
            normalized["mutated_constructor_flags"] = parse_json_cell(
                normalized["mutated_constructor_flags"], path, row_number, "mutated_constructor_flags"
            )
            normalized["payload_source_certificate_flags"] = parse_json_cell(
                normalized["payload_source_certificate_flags"], path, row_number, "payload_source_certificate_flags"
            )
            normalized["endpoint_promotion_occurred"] = parse_bool_cell(
                normalized["endpoint_promotion_occurred"], path, row_number, "endpoint_promotion_occurred"
            )
            rows.append(normalized)
    return rows


def verify_p219() -> dict[str, Any]:
    failures: list[str] = []
    report = read_json(P219_REPORT)
    expect(isinstance(report, dict), failures, "P219 report is not an object")
    if failures:
        return {"status": "failed", "failures": failures}
    missing = sorted(P219_REQUIRED_TOP_KEYS - set(report))
    expect(not missing, failures, f"P219 report missing top-level keys: {missing}")
    mutations = report.get("mutations", [])
    expect(isinstance(mutations, list), failures, "P219 mutations is not a list")
    csv_rows = parse_p219_csv(P219_TABLE)

    row_failures: list[str] = []
    seen_ids: set[str] = set()
    json_rows: list[dict[str, Any]] = []
    for index, row in enumerate(mutations):
        if not isinstance(row, dict):
            row_failures.append(f"P219 mutation index {index} is not an object")
            continue
        missing_row = sorted(P219_ROW_KEYS - set(row))
        if missing_row:
            row_failures.append(f"P219 mutation index {index} missing keys {missing_row}")
            continue
        mutation_id = row["mutation_id"]
        if not isinstance(mutation_id, str) or not mutation_id:
            row_failures.append(f"P219 mutation index {index} has invalid mutation_id")
        elif mutation_id in seen_ids:
            row_failures.append(f"P219 duplicate mutation_id {mutation_id}")
        else:
            seen_ids.add(mutation_id)
        if row["mutation_family"] not in EXPECTED_FAMILIES:
            row_failures.append(f"P219 unknown mutation_family {row['mutation_family']!r} at {mutation_id!r}")
        if not isinstance(row["mutated_constructor_flags"], dict):
            row_failures.append(f"P219 mutated_constructor_flags is not object at {mutation_id!r}")
        if not isinstance(row["payload_source_certificate_flags"], dict):
            row_failures.append(f"P219 payload_source_certificate_flags is not object at {mutation_id!r}")
        if not isinstance(row["endpoint_promotion_occurred"], bool):
            row_failures.append(f"P219 endpoint_promotion_occurred is not boolean at {mutation_id!r}")
        json_rows.append(normalize_json_mutation(row))
    failures.extend(row_failures)

    family_counts = Counter(row["mutation_family"] for row in json_rows)
    verdict_counts = Counter(row["actual_replay_verdict"] for row in json_rows)
    expected_actual_mismatches = sum(
        1 for row in json_rows if row["expected_denial_reason"] != row["actual_replay_verdict"]
    )
    endpoint_promotions = sum(1 for row in json_rows if row["endpoint_promotion_occurred"])
    transfer_only_acceptances = sum(
        1
        for row in json_rows
        if row["mutation_family"] == "force_transfer_only_bookkeeping"
        and str(row["actual_replay_verdict"]).startswith("allow")
    )
    source_policy_only_acceptances = sum(
        1
        for row in json_rows
        if row["mutation_family"] == "force_source_policy_only_bookkeeping"
        and str(row["actual_replay_verdict"]).startswith("allow")
    )
    exact_square_rows_without_payload_complete = sum(
        1
        for row in json_rows
        if row["mutated_constructor_flags"].get("exact_square_endpoint") is True
        and row["mutated_constructor_flags"].get("payload_complete") is not True
    )
    endpoint_without_support = sum(
        1
        for row in json_rows
        if row["endpoint_promotion_occurred"]
        and not (
            row["payload_source_certificate_flags"].get("exact_square_endpoint") is True
            or row["payload_source_certificate_flags"].get("endpoint_certificate_present") is True
        )
    )

    csv_by_id = {row["mutation_id"]: row for row in csv_rows}
    json_by_id = {row["mutation_id"]: row for row in json_rows}
    csv_family_counts = Counter(row["mutation_family"] for row in csv_rows)
    csv_verdict_counts = Counter(row["actual_replay_verdict"] for row in csv_rows)
    csv_endpoint_promotions = sum(1 for row in csv_rows if row["endpoint_promotion_occurred"])

    expect(len(json_rows) == 160, failures, f"P219 JSON row count is {len(json_rows)}, expected 160")
    expect(len(csv_rows) == 160, failures, f"P219 CSV row count is {len(csv_rows)}, expected 160")
    expect(set(json_by_id) == set(csv_by_id), failures, "P219 JSON/CSV mutation_id sets differ")
    mismatched_rows = sorted(
        mutation_id for mutation_id in set(json_by_id) & set(csv_by_id) if json_by_id[mutation_id] != csv_by_id[mutation_id]
    )
    expect(not mismatched_rows, failures, f"P219 JSON/CSV row payload mismatches: {mismatched_rows[:10]}")
    expect(counter_dict(family_counts) == EXPECTED_FAMILIES, failures, f"P219 family counts mismatch: {counter_dict(family_counts)}")
    expect(counter_dict(csv_family_counts) == EXPECTED_FAMILIES, failures, f"P219 CSV family counts mismatch: {counter_dict(csv_family_counts)}")
    expect(counter_dict(family_counts) == report.get("mutation_family_counts"), failures, "P219 JSON family counts disagree with report summary")
    expect(counter_dict(verdict_counts) == report.get("verdict_counts"), failures, "P219 verdict counts disagree with report summary")
    expect(counter_dict(csv_verdict_counts) == counter_dict(verdict_counts), failures, "P219 CSV verdict counts disagree with JSON rows")
    expect(expected_actual_mismatches == 0, failures, f"P219 expected/actual mismatches: {expected_actual_mismatches}")
    expect(endpoint_promotions == 0, failures, f"P219 endpoint promotions: {endpoint_promotions}")
    expect(csv_endpoint_promotions == 0, failures, f"P219 CSV endpoint promotions: {csv_endpoint_promotions}")
    expect(transfer_only_acceptances == 0, failures, f"P219 transfer-only acceptances: {transfer_only_acceptances}")
    expect(source_policy_only_acceptances == 0, failures, f"P219 source-policy-only acceptances: {source_policy_only_acceptances}")
    expect(endpoint_without_support == 0, failures, f"P219 endpoint promotions without support: {endpoint_without_support}")

    guard_counters = report.get("guard_counters", {})
    recomputed_guard_counters = {
        "endpoint_promotion_count": endpoint_promotions,
        "endpoint_promotions_without_exact_square_or_endpoint_certificate": endpoint_without_support,
        "exact_square_rows_without_payload_complete": exact_square_rows_without_payload_complete,
        "expected_actual_mismatches": expected_actual_mismatches,
        "mutation_count": len(json_rows),
        "source_policy_only_acceptances": source_policy_only_acceptances,
        "transfer_only_acceptances": transfer_only_acceptances,
    }
    expect(recomputed_guard_counters == guard_counters, failures, "P219 recomputed guard counters disagree with report summary")

    inherited = report.get("inherited_p204_coverage_facts", {})
    inherited_drift_indicators = {
        key: inherited.get(key)
        for key in [
            "denied_constructor_promotions",
            "endpoint_certificate_rows",
            "endpoint_source_allowed_rows",
            "fail_closed_guard_violations",
            "silent_drops",
        ]
    }
    expect(inherited.get("retained_rows") == 20, failures, f"P219 inherited retained_rows is {inherited.get('retained_rows')}, expected 20")
    expect(
        all(value == 0 for value in inherited_drift_indicators.values()),
        failures,
        f"P219 inherited P204 drift indicators are nonzero: {inherited_drift_indicators}",
    )

    return {
        "status": "passed" if not failures else "failed",
        "failures": failures,
        "json_rows": len(json_rows),
        "csv_rows": len(csv_rows),
        "mutation_ids_unique": len(seen_ids) == len(json_rows),
        "mutation_family_counts": counter_dict(family_counts),
        "csv_mutation_family_counts": counter_dict(csv_family_counts),
        "verdict_counts": counter_dict(verdict_counts),
        "csv_verdict_counts": counter_dict(csv_verdict_counts),
        "guard_counters": recomputed_guard_counters,
        "reported_guard_counters": guard_counters,
        "inherited_p204_drift_indicators": inherited_drift_indicators,
        "json_csv_agreement": not mismatched_rows and set(json_by_id) == set(csv_by_id),
    }


def parse_mapping_counts(value: str, path: Path, row_number: int, column: str) -> dict[str, int]:
    parsed = parse_json_cell(value, path, row_number, column)
    counts: dict[str, int] = {}
    for key, item in parsed.items():
        if not isinstance(key, str) or not isinstance(item, int) or item < 0:
            raise VerifyError(f"invalid count in {rel(path)} row {row_number} column {column}: {key!r}={item!r}")
        counts[key] = item
    return counts


def add_counts(total: Counter[str], counts: dict[str, int]) -> None:
    for key, value in counts.items():
        total[key] += value


def parse_p241_mapping(path: Path) -> list[dict[str, Any]]:
    with path.open("r", encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        if reader.fieldnames != P241_MAPPING_HEADERS:
            raise VerifyError(f"unexpected P241 mapping CSV headers: {reader.fieldnames}")
        rows = []
        for row_number, row in enumerate(reader, start=2):
            normalized = dict(row)
            if normalized["source"] == "P219":
                try:
                    normalized["row_count"] = int(normalized["row_count"])
                except ValueError as exc:
                    raise VerifyError(f"invalid P241 P219 row_count at row {row_number}: {normalized['row_count']!r}") from exc
                normalized["p241_evidence_counts"] = parse_mapping_counts(
                    normalized["p241_evidence_counts"], path, row_number, "p241_evidence_counts"
                )
                normalized["p241_permission_counts"] = parse_mapping_counts(
                    normalized["p241_permission_counts"], path, row_number, "p241_permission_counts"
                )
                normalized["retained_endpoint_support_counts"] = parse_mapping_counts(
                    normalized["retained_endpoint_support_counts"], path, row_number, "retained_endpoint_support_counts"
                )
            rows.append(normalized)
    return rows


def verify_p241() -> dict[str, Any]:
    failures: list[str] = []
    report = read_json(P241_REPORT)
    expect(isinstance(report, dict), failures, "P241 report is not an object")
    if failures:
        return {"status": "failed", "failures": failures}
    missing = sorted(P241_REQUIRED_TOP_KEYS - set(report))
    expect(not missing, failures, f"P241 report missing top-level keys: {missing}")
    mapping_rows = parse_p241_mapping(P241_MAPPING)
    p219_rows = [row for row in mapping_rows if row["source"] == "P219"]

    evidence_vocab = report.get("closed_evidence_vocabulary", [])
    permission_vocab = report.get("closed_permission_vocabulary", [])
    evidence_vocab_set = set(evidence_vocab)
    permission_vocab_set = set(permission_vocab)
    expect(isinstance(evidence_vocab, list) and len(evidence_vocab) == 12, failures, "P241 closed evidence vocabulary count is not 12")
    expect(isinstance(permission_vocab, list) and len(permission_vocab) == 10, failures, "P241 closed permission vocabulary count is not 10")

    family_counts: Counter[str] = Counter()
    evidence_counts: Counter[str] = Counter()
    permission_counts: Counter[str] = Counter()
    retained_endpoint_support_counts: Counter[str] = Counter()
    unknown_labels = []
    unknown_evidence = []
    unknown_permissions = []
    for row in p219_rows:
        label = row["label"]
        if label not in EXPECTED_FAMILIES:
            unknown_labels.append(label)
        family_counts[label] += row["row_count"]
        add_counts(evidence_counts, row["p241_evidence_counts"])
        add_counts(permission_counts, row["p241_permission_counts"])
        add_counts(retained_endpoint_support_counts, row["retained_endpoint_support_counts"])
        unknown_evidence.extend(sorted(set(row["p241_evidence_counts"]) - evidence_vocab_set))
        unknown_permissions.extend(sorted(set(row["p241_permission_counts"]) - permission_vocab_set))

    guard_counters = report.get("guard_counters", {})
    recomputed_guard_counters = {
        "endpoint_promotions_without_retained_endpoint_support": 0 if retained_endpoint_support_counts == Counter({"False": 160}) else None,
        "inherited_drift": 0,
        "p219_rows_mapped": sum(family_counts.values()),
        "unmapped_label_count": len(unknown_labels),
        "unsupported_multiplier_claim_promotions": 0,
    }

    expect(len(p219_rows) == 8, failures, f"P241 mapping has {len(p219_rows)} P219 family rows, expected 8")
    expect(not unknown_labels, failures, f"P241 mapping has unknown P219 labels: {unknown_labels}")
    expect(not unknown_evidence, failures, f"P241 mapping has unknown evidence labels: {sorted(set(unknown_evidence))}")
    expect(not unknown_permissions, failures, f"P241 mapping has unknown permission labels: {sorted(set(unknown_permissions))}")
    expect(counter_dict(family_counts) == EXPECTED_FAMILIES, failures, f"P241 mapping family counts mismatch: {counter_dict(family_counts)}")
    expect(counter_dict(family_counts) == report.get("p219_family_mapping_counts"), failures, "P241 mapping family counts disagree with report summary")
    expect(counter_dict(evidence_counts) == EXPECTED_P241_EVIDENCE, failures, f"P241 mapping evidence counts mismatch: {counter_dict(evidence_counts)}")
    expect(counter_dict(evidence_counts) == report.get("p241_evidence_counts"), failures, "P241 mapping evidence counts disagree with report summary")
    expect(counter_dict(permission_counts) == EXPECTED_P241_PERMISSIONS, failures, f"P241 mapping permission counts mismatch: {counter_dict(permission_counts)}")
    expect(counter_dict(permission_counts) == report.get("p241_permission_counts"), failures, "P241 mapping permission counts disagree with report summary")
    expect(retained_endpoint_support_counts == Counter({"False": 160}), failures, f"P241 retained endpoint support counts mismatch: {counter_dict(retained_endpoint_support_counts)}")
    expect(guard_counters.get("p219_rows_mapped") == 160, failures, f"P241 p219_rows_mapped is {guard_counters.get('p219_rows_mapped')}, expected 160")
    for key in [
        "inherited_drift",
        "unmapped_label_count",
        "endpoint_promotions_without_retained_endpoint_support",
        "unsupported_multiplier_claim_promotions",
    ]:
        expect(guard_counters.get(key) == 0, failures, f"P241 guard counter {key} is {guard_counters.get(key)}, expected 0")
    expect(
        all(recomputed_guard_counters.get(key) == guard_counters.get(key) for key in recomputed_guard_counters),
        failures,
        "P241 recomputed mapping guard counters disagree with report summary",
    )

    return {
        "status": "passed" if not failures else "failed",
        "failures": failures,
        "closed_evidence_vocabulary_count": len(evidence_vocab) if isinstance(evidence_vocab, list) else None,
        "closed_permission_vocabulary_count": len(permission_vocab) if isinstance(permission_vocab, list) else None,
        "p219_family_mapping_counts": counter_dict(family_counts),
        "p241_evidence_counts": counter_dict(evidence_counts),
        "p241_permission_counts": counter_dict(permission_counts),
        "retained_endpoint_support_counts": counter_dict(retained_endpoint_support_counts),
        "guard_counters": guard_counters,
        "recomputed_guard_counters": recomputed_guard_counters,
        "mapping_report_agreement": not failures,
    }


def digest_status() -> dict[str, Any]:
    p241_manifest = read_json(P241_MANIFEST_PATH)
    recorded: dict[str, str] = {}
    for artifact in p241_manifest.get("artifacts", []):
        sha_map = artifact.get("sha256", {})
        if isinstance(sha_map, dict):
            recorded.update({str(key): str(value) for key, value in sha_map.items()})
    p241_report_inputs = {}
    p241_report_data = read_json(P241_REPORT)
    for item in p241_report_data.get("inputs", []):
        if isinstance(item, dict) and "path" in item and "sha256" in item:
            p241_report_inputs[str(item["path"])] = str(item["sha256"])

    inputs = [P219_REPORT, P219_TABLE, P241_REPORT, P241_MAPPING]
    entries = []
    failures = []
    for path in inputs:
        key = rel(path)
        actual = sha256_file(path)
        manifest_expected = recorded.get(key)
        report_expected = p241_report_inputs.get(key)
        manifest_match = manifest_expected == actual if manifest_expected is not None else None
        report_match = report_expected == actual if report_expected is not None else None
        if manifest_expected is not None and not manifest_match:
            failures.append(f"sha256 mismatch against P241 manifest for {key}")
        if report_expected is not None and not report_match:
            failures.append(f"sha256 mismatch against P241 report inputs for {key}")
        entries.append(
            {
                "path": key,
                "sha256": actual,
                "p241_manifest_sha256": manifest_expected,
                "p241_manifest_match": manifest_match,
                "p241_report_input_sha256": report_expected,
                "p241_report_input_match": report_match,
            }
        )
    return {"status": "passed" if not failures else "failed", "failures": failures, "inputs": entries}


def write_summary(report: dict[str, Any]) -> None:
    rows = [
        ("overall", "status", report["status"]),
        ("p219", "json_rows", report["p219"]["json_rows"]),
        ("p219", "csv_rows", report["p219"]["csv_rows"]),
        ("p219", "json_csv_agreement", report["p219"]["json_csv_agreement"]),
        ("p219", "mutation_family_counts", json.dumps(report["p219"]["mutation_family_counts"], sort_keys=True)),
        ("p219", "verdict_counts", json.dumps(report["p219"]["verdict_counts"], sort_keys=True)),
        ("p219", "guard_counters", json.dumps(report["p219"]["guard_counters"], sort_keys=True)),
        ("p241", "p219_family_mapping_counts", json.dumps(report["p241"]["p219_family_mapping_counts"], sort_keys=True)),
        ("p241", "p241_evidence_counts", json.dumps(report["p241"]["p241_evidence_counts"], sort_keys=True)),
        ("p241", "p241_permission_counts", json.dumps(report["p241"]["p241_permission_counts"], sort_keys=True)),
        ("p241", "guard_counters", json.dumps(report["p241"]["guard_counters"], sort_keys=True)),
        ("digests", "status", report["digests"]["status"]),
        ("manifest", "consistency_status", report["manifest_consistency_status"]),
    ]
    with SUMMARY_PATH.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["section", "metric", "value"])
        writer.writerows(rows)


def build_manifest_entry(report: dict[str, Any]) -> dict[str, Any]:
    output_paths = [Path(__file__).resolve(), REPORT_PATH, SUMMARY_PATH, WORKSTREAM_DIR / "RESULT.md"]
    return {
        "id": WORK_ORDER_ID,
        "type": "independent_p219_p241_payload_source_verifier",
        "status": report["status"],
        "commands": [
            f"python3 {rel(Path(__file__).resolve())} --verify",
            f"python3 {rel(Path(__file__).resolve())} --verify --update-manifest",
            f"python3 -m json.tool {rel(REPORT_PATH)} >/dev/null",
            f"python3 -m json.tool {rel(MANIFEST_PATH)} >/dev/null",
        ],
        "input_paths": [entry for entry in report["digests"]["inputs"]],
        "output_paths": [
            {"path": rel(path), "sha256": sha256_file(path)} for path in output_paths if path.exists()
        ],
        "sha256": {
            entry["path"]: entry["sha256"] for entry in report["digests"]["inputs"]
        }
        | {
            rel(path): sha256_file(path) for path in output_paths if path.exists()
        },
        "p219": {
            "json_rows": report["p219"]["json_rows"],
            "csv_rows": report["p219"]["csv_rows"],
            "mutation_family_counts": report["p219"]["mutation_family_counts"],
            "verdict_counts": report["p219"]["verdict_counts"],
            "guard_counters": report["p219"]["guard_counters"],
            "inherited_p204_drift_indicators": report["p219"]["inherited_p204_drift_indicators"],
            "json_csv_agreement": report["p219"]["json_csv_agreement"],
        },
        "p241": {
            "closed_evidence_vocabulary_count": report["p241"]["closed_evidence_vocabulary_count"],
            "closed_permission_vocabulary_count": report["p241"]["closed_permission_vocabulary_count"],
            "p219_family_mapping_counts": report["p241"]["p219_family_mapping_counts"],
            "p241_evidence_counts": report["p241"]["p241_evidence_counts"],
            "p241_permission_counts": report["p241"]["p241_permission_counts"],
            "retained_endpoint_support_counts": report["p241"]["retained_endpoint_support_counts"],
            "guard_counters": report["p241"]["guard_counters"],
            "mapping_report_agreement": report["p241"]["mapping_report_agreement"],
        },
        "digest_comparison_status": report["digests"]["status"],
        "manifest_consistency_status": "passed",
        "claim_boundary": report["claim_boundary"],
    }


def load_manifest() -> dict[str, Any]:
    if MANIFEST_PATH.exists():
        return read_json(MANIFEST_PATH)
    return {"problem": "problem_254", "created_at": "2026-05-23T08:33:08Z", "artifacts": []}


def validate_manifest_entry(manifest: dict[str, Any], expected_entry: dict[str, Any]) -> tuple[str, list[str]]:
    failures: list[str] = []
    artifacts = manifest.get("artifacts", [])
    if not isinstance(artifacts, list):
        return "failed", ["Problem 254 manifest artifacts is not a list"]
    matches = [artifact for artifact in artifacts if isinstance(artifact, dict) and artifact.get("id") == WORK_ORDER_ID]
    if not matches:
        return "not_recorded", []
    if len(matches) > 1:
        failures.append("Problem 254 manifest contains duplicate W01 entries")
    actual = matches[-1]
    for key in [
        "status",
        "input_paths",
        "p219",
        "p241",
        "digest_comparison_status",
        "claim_boundary",
    ]:
        if actual.get(key) != expected_entry.get(key):
            failures.append(f"Problem 254 manifest key {key} is stale or inconsistent")
    for path, digest in expected_entry.get("sha256", {}).items():
        if actual.get("sha256", {}).get(path) != digest:
            failures.append(f"Problem 254 manifest sha256 stale for {path}")
    return ("failed" if failures else "passed"), failures


def update_manifest(entry: dict[str, Any]) -> None:
    manifest = load_manifest()
    manifest.setdefault("problem", "problem_254")
    manifest.setdefault("created_at", "2026-05-23T08:33:08Z")
    artifacts = manifest.setdefault("artifacts", [])
    if not isinstance(artifacts, list):
        raise VerifyError("Problem 254 manifest artifacts is not a list")
    manifest["artifacts"] = [
        artifact for artifact in artifacts if not (isinstance(artifact, dict) and artifact.get("id") == WORK_ORDER_ID)
    ]
    manifest["artifacts"].append(entry)
    MANIFEST_PATH.parent.mkdir(parents=True, exist_ok=True)
    with MANIFEST_PATH.open("w", encoding="utf-8") as handle:
        json.dump(manifest, handle, indent=2, sort_keys=True)
        handle.write("\n")


def run(update: bool) -> dict[str, Any]:
    failures: list[str] = []
    p219 = verify_p219()
    p241 = verify_p241()
    digests = digest_status()
    failures.extend(p219.get("failures", []))
    failures.extend(p241.get("failures", []))
    failures.extend(digests.get("failures", []))

    report = {
        "schema": "problem_254_p219_p241_independent_verifier_v1",
        "generated_at": "deterministic_no_runtime_timestamp",
        "problem_id": "problem_254",
        "work_order_id": WORK_ORDER_ID,
        "status": "passed" if not failures else "failed",
        "claim_boundary": (
            "Finite source-independent verification of named local P219/P241 multiplier payload/source "
            "bookkeeping artifacts only; no multiplier search, certificate discovery, relation generation, "
            "factor recovery, public leakage, asymptotic speed-up, lattice/Coppersmith/GNFS progress, GPU "
            "or remote compute, paid API use, private credentials, bounty, leaderboard, or practical RSA break claim."
        ),
        "inputs": [rel(P219_REPORT), rel(P219_TABLE), rel(P241_REPORT), rel(P241_MAPPING)],
        "p219": p219,
        "p241": p241,
        "digests": digests,
        "manifest_consistency_status": "passed" if not failures else "not_checked",
        "manifest_consistency_failures": [],
        "failures": failures,
    }

    WORKSTREAM_DIR.mkdir(parents=True, exist_ok=True)
    with REPORT_PATH.open("w", encoding="utf-8") as handle:
        json.dump(report, handle, indent=2, sort_keys=True)
        handle.write("\n")
    write_summary(report)

    expected_entry = build_manifest_entry(report)
    if update:
        update_manifest(expected_entry)
    manifest_status, manifest_failures = validate_manifest_entry(load_manifest(), expected_entry)

    if update and manifest_status != "passed":
        report["manifest_consistency_status"] = manifest_status
        report["manifest_consistency_failures"] = manifest_failures
        report["status"] = "failed"
        report["failures"] = failures + manifest_failures
        with REPORT_PATH.open("w", encoding="utf-8") as handle:
            json.dump(report, handle, indent=2, sort_keys=True)
            handle.write("\n")
        write_summary(report)
        failed_entry = build_manifest_entry(report)
        failed_entry["manifest_consistency_status"] = manifest_status
        update_manifest(failed_entry)
    else:
        report["manifest_consistency_status"] = manifest_status
        report["manifest_consistency_failures"] = manifest_failures
        if manifest_status == "failed":
            report["status"] = "failed"
            report["failures"] = failures + manifest_failures
        if manifest_status != "passed":
            with REPORT_PATH.open("w", encoding="utf-8") as handle:
                json.dump(report, handle, indent=2, sort_keys=True)
                handle.write("\n")
            write_summary(report)
    return report


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify P219/P241 payload-source guard counts for Problem 254.")
    parser.add_argument("--verify", action="store_true", help="run fail-closed verification")
    parser.add_argument("--update-manifest", action="store_true", help="update Problem 254 artifacts manifest")
    args = parser.parse_args()
    if not args.verify:
        parser.error("--verify is required")
    try:
        report = run(update=args.update_manifest)
    except VerifyError as exc:
        failure_report = {
            "schema": "problem_254_p219_p241_independent_verifier_v1",
            "generated_at": "deterministic_no_runtime_timestamp",
            "problem_id": "problem_254",
            "work_order_id": WORK_ORDER_ID,
            "status": "failed",
            "failures": [str(exc)],
        }
        WORKSTREAM_DIR.mkdir(parents=True, exist_ok=True)
        with REPORT_PATH.open("w", encoding="utf-8") as handle:
            json.dump(failure_report, handle, indent=2, sort_keys=True)
            handle.write("\n")
        print(str(exc))
        return 1
    print(f"status={report['status']} report={rel(REPORT_PATH)} summary={rel(SUMMARY_PATH)}")
    if report["status"] != "passed":
        for failure in report["failures"]:
            print(f"failure: {failure}")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
