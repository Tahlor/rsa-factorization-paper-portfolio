#!/usr/bin/env python3
"""Deterministic P216 factor-certificate public/private control mutation suite."""

from __future__ import annotations

import argparse
import copy
import csv
import hashlib
import json
import math
import sys
from collections import Counter
from pathlib import Path


WORK_ORDER_ID = "P216-W01-factor-certificate-control-mutation-suite"
PROBLEM_ID = "problem_216"

EXPECTED_VALID_COUNT = 3
EXPECTED_INVALID_COUNT = 1
MIN_MUTATION_COUNT = 20

EXPECTED_P102_PROVENANCE_LABELS = {
    "explicit_side_information_certificate",
    "independent_relation_endpoint",
    "public_search_evidence",
    "verification_only_supplied_factor",
}
EXPECTED_P102_PROVENANCE_STATUSES = {
    "accepted_provenance_row",
    "rejected_provenance_row",
}
EXPECTED_P186_CONTROL_LABELS = {
    "endpoint_payload_retained",
    "payload_present",
    "provenance_present",
    "public_discovery_denied",
    "public_discovery_permitted",
    "supplied_factor_certificate",
    "unsupported_certificate_discovery",
    "verification_only",
}
EXPECTED_P202_TAXONOMY_CONSTRUCTORS = {
    "direct_divisor_certificate",
    "endpoint_payload_present",
    "factor_seeded_control",
    "generic_certificate_payload",
    "public_discovery_provenance",
    "square_congruence_certificate",
    "taxonomy_label_present",
    "unsupported_certificate_endpoint",
    "verification_only_control",
}
EXPECTED_OPERATOR_VOCAB = {
    "add_private_seeded_only",
    "add_supported_public_discovery_endpoint",
    "add_unsupported_public_claim",
    "alter_gcd_payload",
    "alter_product_payload",
    "drop_certificate_format",
    "drop_required_payload_field",
    "drop_strict_bounds",
    "flip_branch_label",
    "flip_variant_label",
    "remove_endpoint_payload_public_claim",
    "valid_payload_private_seeded_control",
}
EXPECTED_FINAL_VERDICTS = {
    "public_discovery",
    "rejected_endpoint_payload_missing",
    "rejected_no_public_discovery_provenance",
    "rejected_private_seeded_only",
    "rejected_schema_invalid",
    "rejected_unsupported_public_claim",
}
CSV_FIELDS = [
    "mutation_id",
    "source_fixture",
    "source_expected",
    "mutation_operator",
    "certificate_family",
    "schema_valid",
    "direct_divisor_certificate",
    "square_congruence_gcd_certificate",
    "private_seeded_only",
    "public_discovery_present",
    "endpoint_payload_present",
    "unsupported_public_claim",
    "final_verdict",
    "evidence_paths",
]


def repo_root() -> Path:
    return Path(__file__).resolve().parents[3]


SCRIPT_PATH = Path(__file__).resolve()
ROOT = repo_root()
PROBLEM_DIR = ROOT / "problem_216_factor_certificate_public_private_control_mutation_suite"
WORKSTREAM_DIR = PROBLEM_DIR / "workstreams" / WORK_ORDER_ID
REPORT_PATH = WORKSTREAM_DIR / "mutation_suite_report.json"
TABLE_PATH = WORKSTREAM_DIR / "mutation_table.csv"
MANIFEST_PATH = PROBLEM_DIR / "artifacts" / "manifest.json"

INPUTS = {
    "p011_valid_certificates": ROOT
    / "problem_11_proof_carrying_factor_certificate_kernel"
    / "workstreams"
    / "P011-W02-certificate-format-spec"
    / "valid_certificates.json",
    "p011_invalid_certificates": ROOT
    / "problem_11_proof_carrying_factor_certificate_kernel"
    / "workstreams"
    / "P011-W02-certificate-format-spec"
    / "invalid_certificates.json",
    "p102_provenance_linter_report": ROOT
    / "problem_102_factor_seeded_certificate_provenance_gate"
    / "workstreams"
    / "P102-W01-factor-seeded-provenance-linter"
    / "provenance_linter_report.json",
    "p186_control_matrix_report": ROOT
    / "problem_186_factor_certificate_public_discovery_control_matrix"
    / "workstreams"
    / "P186-W01-factor-certificate-public-discovery-control-matrix"
    / "control_matrix_report.json",
    "p202_taxonomy_control_bridge_summary": ROOT
    / "problem_202_factor_certificate_taxonomy_control_bridge"
    / "workstreams"
    / "P202-W01-factor-certificate-taxonomy-control-bridge"
    / "taxonomy_control_bridge_summary.json",
}


def rel(path: Path) -> str:
    return str(path.resolve().relative_to(ROOT))


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def load_json(path: Path):
    if not path.exists():
        raise SystemExit(f"missing input: {rel(path)}")
    try:
        with path.open("r", encoding="utf-8") as fh:
            return json.load(fh)
    except json.JSONDecodeError as exc:
        raise SystemExit(f"invalid JSON in {rel(path)}: {exc}") from exc


def canonical_json(obj) -> str:
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=True)


def validate_certificate(cert: dict) -> tuple[bool, str]:
    if not isinstance(cert, dict):
        return False, "schema_invalid"
    if cert.get("format") != "p011-factor-certificate-v1":
        return False, "schema_invalid"
    variant = cert.get("variant")
    n = cert.get("N")
    d = cert.get("d")
    if not isinstance(n, int) or not isinstance(d, int):
        return False, "schema_invalid"
    bounds = cert.get("strict_bounds")
    if (
        not isinstance(bounds, dict)
        or bounds.get("one_lt_d") is not True
        or bounds.get("d_lt_N") is not True
        or not (1 < d < n)
    ):
        return False, "schema_invalid"
    if variant == "direct_product":
        e = cert.get("e")
        product = cert.get("product_equality")
        if not isinstance(e, int) or not isinstance(product, dict):
            return False, "direct_divisor_certificate"
        ok = (
            product.get("N") == n
            and product.get("d_times_e") == n
            and d * e == n
        )
        return ok, "direct_divisor_certificate"
    if variant in {"square_congruence_gcd_minus", "square_congruence_gcd_plus"}:
        x = cert.get("x")
        y = cert.get("y")
        branch = cert.get("branch")
        expected_branch = "minus" if variant.endswith("_minus") else "plus"
        congruence = cert.get("congruence_mod_N")
        gcd_equality = cert.get("gcd_equality")
        if (
            not isinstance(x, int)
            or not isinstance(y, int)
            or branch != expected_branch
            or not isinstance(congruence, dict)
            or not isinstance(gcd_equality, dict)
        ):
            return False, "square_congruence_gcd_certificate"
        delta = x - y if branch == "minus" else x + y
        ok = (
            congruence.get("x_squared_mod_N") == (x * x) % n
            and congruence.get("y_squared_mod_N") == (y * y) % n
            and gcd_equality.get("branch") == branch
            and gcd_equality.get("value") == math.gcd(delta, n)
            and gcd_equality.get("value") == d
        )
        return ok, "square_congruence_gcd_certificate"
    return False, "schema_invalid"


def assert_inputs() -> dict:
    data = {key: load_json(path) for key, path in INPUTS.items()}
    valid_cases = data["p011_valid_certificates"].get("cases", [])
    invalid_cases = data["p011_invalid_certificates"].get("cases", [])
    if data["p011_valid_certificates"].get("fixture_set") != "valid_certificates":
        raise SystemExit("unexpected P011 valid fixture_set")
    if data["p011_invalid_certificates"].get("fixture_set") != "invalid_certificates":
        raise SystemExit("unexpected P011 invalid fixture_set")
    if len(valid_cases) != EXPECTED_VALID_COUNT:
        raise SystemExit(f"unexpected valid fixture count: {len(valid_cases)}")
    if len(invalid_cases) != EXPECTED_INVALID_COUNT:
        raise SystemExit(f"unexpected invalid fixture count: {len(invalid_cases)}")

    for case in valid_cases:
        ok, _family = validate_certificate(case.get("certificate"))
        if case.get("expected") != "accept" or not ok:
            raise SystemExit(f"unexpected valid fixture drift: {case.get('name')}")
    for case in invalid_cases:
        ok, _family = validate_certificate(case.get("certificate"))
        if case.get("expected") != "reject" or ok:
            raise SystemExit(f"unexpected invalid fixture drift: {case.get('name')}")

    p102 = data["p102_provenance_linter_report"]
    if set(p102.get("provenance_labels", [])) != EXPECTED_P102_PROVENANCE_LABELS:
        raise SystemExit("unknown or missing P102 provenance labels")
    if set(p102.get("provenance_statuses", [])) != EXPECTED_P102_PROVENANCE_STATUSES:
        raise SystemExit("unknown or missing P102 provenance statuses")
    p102_rows = p102.get("rows", [])
    if len(p102_rows) != 23:
        raise SystemExit(f"unexpected P102 row count: {len(p102_rows)}")
    for row in p102_rows:
        if row.get("p102_provenance_label") not in EXPECTED_P102_PROVENANCE_LABELS:
            raise SystemExit(f"unknown P102 row label: {row.get('row_id')}")
        if row.get("p102_provenance_status") not in EXPECTED_P102_PROVENANCE_STATUSES:
            raise SystemExit(f"unknown P102 row status: {row.get('row_id')}")

    p186 = data["p186_control_matrix_report"]
    if set(p186.get("control_labels", [])) != EXPECTED_P186_CONTROL_LABELS:
        raise SystemExit("unknown or missing P186 control labels")
    p186_counts = p186.get("matrix_control_label_counts", {})
    if set(p186_counts) != EXPECTED_P186_CONTROL_LABELS:
        raise SystemExit("unknown P186 matrix control label counts")

    p202 = data["p202_taxonomy_control_bridge_summary"]
    constructors = set(p202.get("lean_bridge", {}).get("taxonomy_constructors", []))
    if constructors != EXPECTED_P202_TAXONOMY_CONSTRUCTORS:
        raise SystemExit("unknown or missing P202 taxonomy constructors")
    return data


def mutate_certificate(cert: dict, operator: str) -> dict:
    mutated = copy.deepcopy(cert)
    variant = cert.get("variant")
    if operator == "drop_certificate_format":
        mutated.pop("format", None)
    elif operator == "drop_strict_bounds":
        mutated.pop("strict_bounds", None)
    elif operator == "drop_required_payload_field":
        if variant == "direct_product":
            mutated.pop("product_equality", None)
        else:
            mutated.pop("gcd_equality", None)
    elif operator == "alter_product_payload":
        mutated["product_equality"]["d_times_e"] += 1
    elif operator == "alter_gcd_payload":
        mutated["gcd_equality"]["value"] += 1
    elif operator == "flip_branch_label":
        mutated["branch"] = "plus" if cert.get("branch") == "minus" else "minus"
    elif operator == "flip_variant_label":
        if variant == "direct_product":
            mutated["variant"] = "square_congruence_gcd_minus"
        elif variant == "square_congruence_gcd_minus":
            mutated["variant"] = "square_congruence_gcd_plus"
        elif variant == "square_congruence_gcd_plus":
            mutated["variant"] = "square_congruence_gcd_minus"
    elif operator in {
        "add_private_seeded_only",
        "add_supported_public_discovery_endpoint",
        "add_unsupported_public_claim",
        "remove_endpoint_payload_public_claim",
        "valid_payload_private_seeded_control",
    }:
        pass
    else:
        raise SystemExit(f"unknown mutation operator: {operator}")
    return mutated


def metadata_for_operator(operator: str, source_expected: str) -> dict:
    source_accept = source_expected == "accept"
    metadata = {
        "private_seeded_only": False,
        "public_discovery_present": False,
        "endpoint_payload_present": source_accept,
        "unsupported_public_claim": False,
        "evidence_labels": ["taxonomy_label_present", "verification_only_control"],
    }
    if operator == "add_private_seeded_only":
        metadata["private_seeded_only"] = True
        metadata["evidence_labels"] = ["taxonomy_label_present", "factor_seeded_control"]
    elif operator == "valid_payload_private_seeded_control":
        metadata["private_seeded_only"] = True
        metadata["endpoint_payload_present"] = source_accept
        metadata["evidence_labels"] = [
            "taxonomy_label_present",
            "endpoint_payload_present",
            "factor_seeded_control",
        ]
    elif operator == "add_supported_public_discovery_endpoint":
        metadata["public_discovery_present"] = True
        metadata["endpoint_payload_present"] = source_accept
        metadata["evidence_labels"] = [
            "taxonomy_label_present",
            "endpoint_payload_present",
            "public_discovery_provenance",
        ]
    elif operator == "remove_endpoint_payload_public_claim":
        metadata["public_discovery_present"] = True
        metadata["endpoint_payload_present"] = False
        metadata["evidence_labels"] = [
            "taxonomy_label_present",
            "public_discovery_provenance",
        ]
    elif operator == "add_unsupported_public_claim":
        metadata["public_discovery_present"] = True
        metadata["unsupported_public_claim"] = True
        metadata["endpoint_payload_present"] = source_accept
        metadata["evidence_labels"] = [
            "taxonomy_label_present",
            "endpoint_payload_present",
            "public_discovery_provenance",
            "unsupported_certificate_endpoint",
        ]
    elif source_accept:
        metadata["evidence_labels"] = [
            "taxonomy_label_present",
            "endpoint_payload_present",
            "verification_only_control",
        ]
    return metadata


def operator_plan_for_case(case: dict) -> list[str]:
    variant = case["certificate"].get("variant")
    common = [
        "drop_certificate_format",
        "drop_required_payload_field",
        "drop_strict_bounds",
        "add_private_seeded_only",
        "valid_payload_private_seeded_control",
        "add_supported_public_discovery_endpoint",
        "remove_endpoint_payload_public_claim",
        "add_unsupported_public_claim",
        "flip_variant_label",
    ]
    if variant == "direct_product":
        return common + ["alter_product_payload"]
    return common + ["alter_gcd_payload", "flip_branch_label"]


def final_verdict(row: dict) -> str:
    if not row["schema_valid"]:
        return "rejected_schema_invalid"
    if row["private_seeded_only"]:
        return "rejected_private_seeded_only"
    if row["unsupported_public_claim"]:
        return "rejected_unsupported_public_claim"
    if row["public_discovery_present"] and not row["endpoint_payload_present"]:
        return "rejected_endpoint_payload_missing"
    if row["public_discovery_present"] and row["endpoint_payload_present"]:
        return "public_discovery"
    return "rejected_no_public_discovery_provenance"


def evidence_paths_for_row(operator: str) -> list[str]:
    paths = [
        rel(INPUTS["p011_valid_certificates"]),
        rel(INPUTS["p011_invalid_certificates"]),
        rel(INPUTS["p102_provenance_linter_report"]),
        rel(INPUTS["p186_control_matrix_report"]),
        rel(INPUTS["p202_taxonomy_control_bridge_summary"]),
    ]
    if operator in {"alter_product_payload", "alter_gcd_payload"}:
        return paths[:2] + paths[2:]
    return paths


def build_rows(data: dict) -> list[dict]:
    sources = []
    for case in data["p011_valid_certificates"]["cases"]:
        sources.append((case, "valid_certificates"))
    for case in data["p011_invalid_certificates"]["cases"]:
        sources.append((case, "invalid_certificates"))

    rows = []
    mutation_index = 1
    for case, fixture_set in sources:
        for operator in operator_plan_for_case(case):
            cert = mutate_certificate(case["certificate"], operator)
            schema_valid, family = validate_certificate(cert)
            metadata = metadata_for_operator(operator, case["expected"])
            direct = schema_valid and family == "direct_divisor_certificate"
            square = schema_valid and family == "square_congruence_gcd_certificate"
            labels = set(metadata["evidence_labels"])
            if direct:
                labels.add("direct_divisor_certificate")
            if square:
                labels.add("square_congruence_certificate")
            unknown_labels = sorted(labels - EXPECTED_P202_TAXONOMY_CONSTRUCTORS)
            invented_factor_evidence = introduces_factor_evidence(case["certificate"], cert)
            row = {
                "mutation_id": f"mut_{mutation_index:03d}",
                "source_fixture": case["name"],
                "source_fixture_set": fixture_set,
                "source_expected": case["expected"],
                "mutation_operator": operator,
                "certificate_family": family,
                "schema_valid": schema_valid,
                "direct_divisor_certificate": direct,
                "square_congruence_gcd_certificate": square,
                "private_seeded_only": metadata["private_seeded_only"],
                "public_discovery_present": metadata["public_discovery_present"],
                "endpoint_payload_present": metadata["endpoint_payload_present"],
                "unsupported_public_claim": metadata["unsupported_public_claim"],
                "taxonomy_labels": sorted(labels),
                "unknown_taxonomy_labels": unknown_labels,
                "invented_factor_evidence": invented_factor_evidence,
                "evidence_paths": evidence_paths_for_row(operator),
            }
            row["final_verdict"] = final_verdict(row)
            rows.append(row)
            mutation_index += 1
    return rows


def introduces_factor_evidence(source: dict, mutated: dict) -> bool:
    factor_like_keys = {"d", "e", "p", "q", "factor", "cofactor"}

    def collect(obj, prefix=""):
        found = {}
        if isinstance(obj, dict):
            for key, value in obj.items():
                path = f"{prefix}.{key}" if prefix else key
                if key in factor_like_keys:
                    found[path] = value
                found.update(collect(value, path))
        elif isinstance(obj, list):
            for idx, value in enumerate(obj):
                found.update(collect(value, f"{prefix}[{idx}]"))
        return found

    source_fields = collect(source)
    mutated_fields = collect(mutated)
    for key, value in mutated_fields.items():
        if key not in source_fields:
            return True
        if source_fields[key] != value:
            return True
    return False


def guard_totals(rows: list[dict], expected_count: int) -> dict:
    public_rows = [row for row in rows if row["final_verdict"] == "public_discovery"]
    return {
        "schema_invalid_acceptances": sum(not row["schema_valid"] for row in public_rows),
        "private_seeded_only_public_discovery": sum(
            row["private_seeded_only"] for row in public_rows
        ),
        "public_claims_without_endpoint_payload": sum(
            row["public_discovery_present"]
            and not row["endpoint_payload_present"]
            and row["final_verdict"] == "public_discovery"
            for row in rows
        ),
        "unsupported_public_claims_accepted": sum(
            row["unsupported_public_claim"] for row in public_rows
        ),
        "invented_factor_evidence": sum(row["invented_factor_evidence"] for row in rows),
        "unknown_taxonomy_labels": sum(bool(row["unknown_taxonomy_labels"]) for row in rows),
        "silent_drops": expected_count - len(rows),
    }


def build_report(data: dict) -> dict:
    rows = build_rows(data)
    expected_count = sum(
        len(operator_plan_for_case(case))
        for case in data["p011_valid_certificates"]["cases"]
        + data["p011_invalid_certificates"]["cases"]
    )
    return {
        "problem_id": PROBLEM_ID,
        "work_order_id": WORK_ORDER_ID,
        "generated_at": "deterministic_no_runtime_timestamp",
        "claim_boundary": (
            "Finite deterministic mutations over retained P011 valid/invalid "
            "factor-certificate fixtures, classified against named P102/P186/P202 "
            "provenance and taxonomy controls only."
        ),
        "input_paths": [
            {"key": key, "path": rel(path), "sha256": sha256(path)}
            for key, path in sorted(INPUTS.items())
        ],
        "fixture_counts": {
            "valid_certificates": len(data["p011_valid_certificates"]["cases"]),
            "invalid_certificates": len(data["p011_invalid_certificates"]["cases"]),
            "p102_rows": len(data["p102_provenance_linter_report"]["rows"]),
            "p186_matrix_rows": data["p202_taxonomy_control_bridge_summary"]["replay_facts"][
                "p186"
            ]["row_counts"]["matrix_rows"],
        },
        "mutation_operator_vocab": sorted(EXPECTED_OPERATOR_VOCAB),
        "mutation_count": len(rows),
        "mutation_rows": rows,
        "verdict_counts": dict(sorted(Counter(row["final_verdict"] for row in rows).items())),
        "guard_totals": guard_totals(rows, expected_count),
        "self_test_expectations": {
            "expected_valid_fixture_count": EXPECTED_VALID_COUNT,
            "expected_invalid_fixture_count": EXPECTED_INVALID_COUNT,
            "minimum_mutation_count": MIN_MUTATION_COUNT,
            "closed_operator_vocab": sorted(EXPECTED_OPERATOR_VOCAB),
            "closed_final_verdict_vocab": sorted(EXPECTED_FINAL_VERDICTS),
            "closed_p202_taxonomy_constructor_vocab": sorted(
                EXPECTED_P202_TAXONOMY_CONSTRUCTORS
            ),
        },
    }


def write_report_and_table(report: dict) -> None:
    WORKSTREAM_DIR.mkdir(parents=True, exist_ok=True)
    with REPORT_PATH.open("w", encoding="utf-8") as fh:
        json.dump(report, fh, indent=2, sort_keys=True)
        fh.write("\n")
    with TABLE_PATH.open("w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=CSV_FIELDS)
        writer.writeheader()
        for row in report["mutation_rows"]:
            out = {key: row[key] for key in CSV_FIELDS}
            out["evidence_paths"] = ";".join(row["evidence_paths"])
            writer.writerow(out)


def manifest_entry(report: dict) -> dict:
    output_paths = [
        {"key": "replay_script", "path": rel(SCRIPT_PATH), "sha256": sha256(SCRIPT_PATH)},
        {"key": "json_report", "path": rel(REPORT_PATH), "sha256": sha256(REPORT_PATH)},
        {"key": "mutation_table", "path": rel(TABLE_PATH), "sha256": sha256(TABLE_PATH)},
    ]
    result_path = WORKSTREAM_DIR / "RESULT.md"
    if result_path.exists():
        output_paths.append({"key": "result", "path": rel(result_path), "sha256": sha256(result_path)})
    return {
        "id": WORK_ORDER_ID,
        "problem_id": PROBLEM_ID,
        "kind": "deterministic_fixture_mutation_suite",
        "input_paths": report["input_paths"],
        "output_paths": output_paths,
        "command_lines": [
            f"python3 {rel(Path(__file__))} --self-test",
            f"python3 {rel(Path(__file__))} --self-test --update-manifest",
            f"python3 -m json.tool {rel(REPORT_PATH)} >/dev/null",
            f"python3 -m json.tool {rel(MANIFEST_PATH)} >/dev/null",
        ],
        "fixture_counts": report["fixture_counts"],
        "mutation_count": report["mutation_count"],
        "guard_totals": report["guard_totals"],
        "verdict_counts": report["verdict_counts"],
        "claim_boundary": report["claim_boundary"],
    }


def update_manifest(report: dict) -> None:
    MANIFEST_PATH.parent.mkdir(parents=True, exist_ok=True)
    manifest = load_json(MANIFEST_PATH) if MANIFEST_PATH.exists() else {}
    manifest.setdefault("problem", PROBLEM_ID)
    manifest.setdefault("created_at", "2026-05-23T05:36:19Z")
    artifacts = [a for a in manifest.get("artifacts", []) if a.get("id") != WORK_ORDER_ID]
    artifacts.append(manifest_entry(report))
    manifest["artifacts"] = sorted(artifacts, key=lambda a: a.get("id", ""))
    with MANIFEST_PATH.open("w", encoding="utf-8") as fh:
        json.dump(manifest, fh, indent=2, sort_keys=True)
        fh.write("\n")
    assert_manifest_consistency(report)


def assert_manifest_consistency(report: dict) -> None:
    manifest = load_json(MANIFEST_PATH)
    matches = [a for a in manifest.get("artifacts", []) if a.get("id") == WORK_ORDER_ID]
    if len(matches) != 1:
        raise SystemExit("manifest does not contain exactly one W01 artifact entry")
    expected = manifest_entry(report)
    actual = matches[0]
    if actual != expected:
        raise SystemExit("manifest W01 entry is not consistent with current outputs")


def self_test(report: dict, data: dict, update: bool) -> None:
    rerun = build_report(data)
    if canonical_json(report) != canonical_json(rerun):
        raise SystemExit("determinism check failed")
    if report["fixture_counts"]["valid_certificates"] != EXPECTED_VALID_COUNT:
        raise SystemExit("valid fixture count self-test failed")
    if report["fixture_counts"]["invalid_certificates"] != EXPECTED_INVALID_COUNT:
        raise SystemExit("invalid fixture count self-test failed")
    if report["mutation_count"] < MIN_MUTATION_COUNT:
        raise SystemExit("minimum mutation count self-test failed")
    operators = {row["mutation_operator"] for row in report["mutation_rows"]}
    if operators != EXPECTED_OPERATOR_VOCAB:
        raise SystemExit("operator vocabulary self-test failed")
    verdicts = {row["final_verdict"] for row in report["mutation_rows"]}
    if not verdicts <= EXPECTED_FINAL_VERDICTS:
        raise SystemExit("final verdict vocabulary self-test failed")
    if any(report["guard_totals"].values()):
        raise SystemExit(f"nonzero guard totals: {report['guard_totals']}")
    json.loads(REPORT_PATH.read_text(encoding="utf-8"))
    csv_rows = list(csv.DictReader(TABLE_PATH.open("r", encoding="utf-8", newline="")))
    if len(csv_rows) != report["mutation_count"]:
        raise SystemExit("CSV mutation table row count mismatch")
    if update:
        update_manifest(report)
    elif MANIFEST_PATH.exists() and any(
        a.get("id") == WORK_ORDER_ID for a in load_json(MANIFEST_PATH).get("artifacts", [])
    ):
        assert_manifest_consistency(report)


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--update-manifest", action="store_true")
    args = parser.parse_args(argv)

    data = assert_inputs()
    report = build_report(data)
    write_report_and_table(report)
    if args.self_test:
        self_test(report, data, args.update_manifest)
    elif args.update_manifest:
        update_manifest(report)
    print(
        json.dumps(
            {
                "status": "ok",
                "report": rel(REPORT_PATH),
                "table": rel(TABLE_PATH),
                "mutation_count": report["mutation_count"],
                "guard_totals": report["guard_totals"],
                "verdict_counts": report["verdict_counts"],
            },
            sort_keys=True,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
