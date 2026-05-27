#!/usr/bin/env python3
"""Audit the P066-W01 report against the finite CRT composition lemma."""

from __future__ import annotations

import argparse
import hashlib
import json
import math
from itertools import product
from pathlib import Path
from typing import Iterable


WORKSTREAM = Path(__file__).resolve().parent
PROBLEM_DIR = WORKSTREAM.parents[1]
REPO_ROOT = PROBLEM_DIR.parent
W01_DIR = PROBLEM_DIR / "workstreams" / "P066-W01-multi-modulus-residue-source-composition-gate"
W01_REPORT = W01_DIR / "multi_modulus_source_composition_report.json"
W01_SCRIPT = W01_DIR / "multi_modulus_source_composition_gate.py"
W01_RESULT = W01_DIR / "RESULT.md"
OUTPUT_PATH = WORKSTREAM / "w01_finite_crt_source_composition_verification.json"
MANIFEST_PATH = PROBLEM_DIR / "artifacts" / "manifest.json"

WORK_ORDER_ID = "P066-W02-finite-crt-source-composition-proof-note"
HIGH_SHRINKAGE_RATIO = 0.25

REQUIRED_ROW_FIELDS = (
    "N",
    "baseline_label",
    "component_moduli",
    "component_rows",
    "configuration",
    "crt_composed_count",
    "family",
    "high_shrinkage",
    "mismatch_count",
    "p",
    "product_modulus",
    "product_only_direct_count",
    "q",
    "sample_id",
    "singleton",
    "source_assignment",
    "source_filtered_direct_count",
    "source_label",
    "source_labels",
    "true_pair",
    "true_pair_inclusion",
    "verification",
)

ALLOWED_SOURCE_TYPES = {"product_only", "sum_mod_m", "gap_mod_m", "p_mod_m"}
EXPLICIT_SOURCE_TYPES = {"sum_mod_m", "gap_mod_m", "p_mod_m"}
FAMILY_BUCKETS = ("product_only", "one_source", "two_source", "three_source")


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def rel(path: Path) -> str:
    return str(path.resolve().relative_to(REPO_ROOT.resolve()))


def units(m: int) -> list[int]:
    return [x for x in range(m) if math.gcd(x, m) == 1]


def phi(m: int) -> int:
    return len(units(m))


def pairwise_coprime(values: Iterable[int]) -> bool:
    values = list(values)
    return all(math.gcd(a, b) == 1 for i, a in enumerate(values) for b in values[i + 1 :])


def source_value(source_type: str, p: int, q: int, m: int) -> int | None:
    if source_type == "product_only":
        return None
    if source_type == "sum_mod_m":
        return (p + q) % m
    if source_type == "gap_mod_m":
        return (q - p) % m
    if source_type == "p_mod_m":
        return p % m
    raise ValueError(f"unknown source_type {source_type!r}")


def source_predicate(source_type: str, target: int | None, m: int, u: int, v: int) -> bool:
    if source_type == "product_only":
        return True
    if source_type == "sum_mod_m":
        return (u + v) % m == target
    if source_type == "gap_mod_m":
        return (v - u) % m == target
    if source_type == "p_mod_m":
        return u % m == target
    raise ValueError(f"unknown source_type {source_type!r}")


def enumerate_unit_pairs(m: int, n: int) -> set[tuple[int, int]]:
    return {
        (u, v)
        for u in units(m)
        for v in units(m)
        if (u * v - n) % m == 0
    }


def crt_pair(a1: int, m1: int, a2: int, m2: int) -> tuple[int, int]:
    inv = pow(m1, -1, m2)
    t = ((a2 - a1) * inv) % m2
    modulus = m1 * m2
    return (a1 + m1 * t) % modulus, modulus


def crt(residues: Iterable[tuple[int, int]]) -> int:
    residues = list(residues)
    x, modulus = residues[0]
    for a, m in residues[1:]:
        x, modulus = crt_pair(x, modulus, a, m)
    return x


def composed_pairs(component_candidates: list[set[tuple[int, int]]], moduli: list[int]) -> set[tuple[int, int]]:
    out: set[tuple[int, int]] = set()
    for combo in product(*[sorted(candidates) for candidates in component_candidates]):
        u = crt([(pair[0], m) for pair, m in zip(combo, moduli)])
        v = crt([(pair[1], m) for pair, m in zip(combo, moduli)])
        out.add((u, v))
    return out


def high_shrinkage(count: int, product_only_count: int) -> bool:
    threshold = max(2, int(product_only_count * HIGH_SHRINKAGE_RATIO))
    return count < product_only_count and count <= threshold


def assignment_by_component(row: dict) -> dict[int, dict]:
    return {item["component_index"]: item for item in row["source_assignment"]}


def row_label_has_explicit_source(row: dict) -> bool:
    assignments = row.get("source_assignment", [])
    if not any(item.get("source_type") in EXPLICIT_SOURCE_TYPES for item in assignments):
        return False
    if row.get("collapse_source_label") == "none_public_product_only_no_supplied_source_collapse":
        return False
    labels = row.get("source_labels", [])
    return any(str(label).startswith("explicit_supplied_") for label in labels)


def audit_row(row: dict, row_index: int) -> tuple[list[str], dict]:
    failures: list[str] = []
    missing = [field for field in REQUIRED_ROW_FIELDS if field not in row]
    if missing:
        return [f"row {row_index} missing required fields {missing}"], {}

    moduli = row["component_moduli"]
    m_product = math.prod(moduli)
    n = row["N"]
    p = row["p"]
    q = row["q"]
    assignments = assignment_by_component(row)

    if not pairwise_coprime(moduli):
        failures.append("component moduli are not pairwise coprime")
    if row["product_modulus"] != m_product:
        failures.append("product_modulus does not equal product(component_moduli)")
    if math.gcd(n, row["product_modulus"]) != 1:
        failures.append("gcd(N, product_modulus) is not 1")
    if p * q != n:
        failures.append("row p*q does not equal N")
    if len(assignments) != len(moduli):
        failures.append("source_assignment does not cover each component exactly once")

    component_candidates: list[set[tuple[int, int]]] = []
    for idx, m in enumerate(moduli):
        item = assignments.get(idx)
        if item is None:
            failures.append(f"missing source assignment for component {idx}")
            continue
        if item.get("modulus") != m:
            failures.append(f"assignment modulus mismatch for component {idx}")
        source_type = item.get("source_type")
        if source_type not in ALLOWED_SOURCE_TYPES:
            failures.append(f"unknown source_type {source_type!r} on component {idx}")
            continue
        expected_value = source_value(source_type, p, q, m)
        if item.get("source_value") != expected_value:
            failures.append(f"source_value mismatch on component {idx}")
        product_pairs = enumerate_unit_pairs(m, n)
        filtered = {
            pair for pair in product_pairs
            if source_predicate(source_type, expected_value, m, pair[0], pair[1])
        }
        component_candidates.append(filtered)
        component_row = next(
            (candidate for candidate in row["component_rows"] if candidate.get("component_index") == idx),
            None,
        )
        if component_row is None:
            failures.append(f"missing component_rows entry for component {idx}")
        else:
            if component_row.get("product_only_component_count") != len(product_pairs):
                failures.append(f"component {idx} product-only count mismatch")
            if component_row.get("source_filtered_component_count") != len(filtered):
                failures.append(f"component {idx} source-filtered count mismatch")
            true_component_pair = [p % m, q % m]
            if component_row.get("true_component_pair") != true_component_pair:
                failures.append(f"component {idx} true pair mismatch")
            if true_component_pair not in [list(pair) for pair in filtered]:
                failures.append(f"component {idx} true pair not included")

    product_only = enumerate_unit_pairs(row["product_modulus"], n)
    direct = set()
    for u, v in product_only:
        keep = True
        for idx, m in enumerate(moduli):
            item = assignments.get(idx)
            if item is None or item.get("source_type") not in ALLOWED_SOURCE_TYPES:
                keep = False
                break
            source_type = item["source_type"]
            target = source_value(source_type, p, q, m)
            if not source_predicate(source_type, target, m, u % m, v % m):
                keep = False
                break
        if keep:
            direct.add((u, v))

    composed = composed_pairs(component_candidates, moduli) if len(component_candidates) == len(moduli) else set()
    symmetric_mismatch = len(composed - direct) + len(direct - composed)
    true_pair = (p % row["product_modulus"], q % row["product_modulus"])

    if row["product_only_direct_count"] != len(product_only):
        failures.append("product_only_direct_count mismatch")
    if row["source_filtered_direct_count"] != len(direct):
        failures.append("source_filtered_direct_count mismatch")
    if row["crt_composed_count"] != len(composed):
        failures.append("crt_composed_count mismatch")
    if row["source_filtered_direct_count"] != row["crt_composed_count"]:
        failures.append("stored direct count differs from stored CRT-composed count")
    if symmetric_mismatch != 0 or row["mismatch_count"] != 0:
        failures.append("nonzero CRT/direct symmetric mismatch")
    if row["true_pair"] != [true_pair[0], true_pair[1]]:
        failures.append("true_pair field mismatch")
    if true_pair not in direct or row["true_pair_inclusion"] is not True:
        failures.append("true pair not included")
    if row["singleton"] != (len(direct) == 1):
        failures.append("singleton flag mismatch")
    if row["high_shrinkage"] != high_shrinkage(len(direct), len(product_only)):
        failures.append("high_shrinkage flag mismatch")
    if (row["singleton"] or row["high_shrinkage"]) and not row_label_has_explicit_source(row):
        failures.append("singleton/high-shrinkage row lacks explicit supplied source label")

    verification = row["verification"]
    expected_booleans = {
        "gcd_N_product_modulus_is_one": math.gcd(n, row["product_modulus"]) == 1,
        "component_moduli_pairwise_coprime": pairwise_coprime(moduli),
        "product_only_direct_count_equals_phi_M": len(product_only) == phi(row["product_modulus"]),
        "crt_composed_count_matches_direct_count": len(composed) == len(direct),
        "zero_crt_recomposition_mismatches": symmetric_mismatch == 0,
        "true_pair_included": true_pair in direct,
    }
    for key, value in expected_booleans.items():
        if verification.get(key) != value:
            failures.append(f"verification.{key} mismatch")

    metrics = {
        "configuration": row["configuration"],
        "family": row["family"],
        "component_count": len(moduli),
        "mismatch_count": symmetric_mismatch,
        "product_only_phi_mismatch": (
            row["family"] == "product_only"
            and math.gcd(n, row["product_modulus"]) == 1
            and len(product_only) != phi(row["product_modulus"])
        ),
        "singleton_or_high_shrinkage_label_violation": (
            row["singleton"] or row["high_shrinkage"]
        ) and not row_label_has_explicit_source(row),
    }
    return failures, metrics


def build_output(report: dict) -> dict:
    row_failures: list[dict] = []
    row_metrics: list[dict] = []
    for idx, row in enumerate(report.get("rows", [])):
        failures, metrics = audit_row(row, idx)
        if failures:
            row_failures.append(
                {
                    "row_index": idx,
                    "sample_id": row.get("sample_id"),
                    "configuration": row.get("configuration"),
                    "family": row.get("family"),
                    "failures": failures,
                }
            )
        if metrics:
            row_metrics.append(metrics)

    rows = report.get("rows", [])
    configs = {tuple(row["component_moduli"]) for row in rows if "component_moduli" in row}
    families = sorted({row["family"] for row in rows if "family" in row})
    family_coverage = {
        bucket: any(row.get("family", "").startswith(bucket) for row in rows)
        for bucket in FAMILY_BUCKETS
    }
    mismatch_count = sum(item["mismatch_count"] for item in row_metrics)
    product_only_phi_mismatches = sum(1 for item in row_metrics if item["product_only_phi_mismatch"])
    label_violations = sum(
        1 for item in row_metrics if item["singleton_or_high_shrinkage_label_violation"]
    )

    aggregate = report.get("aggregate", {})
    aggregate_mismatches = []
    expected_pairs = {
        "row_count": len(rows),
        "configuration_count": len(configs),
        "three_component_configuration_count": sum(1 for config in configs if len(config) == 3),
        "product_only_phi_mismatches": product_only_phi_mismatches,
        "crt_recomposition_mismatch_total": mismatch_count,
        "shrinkage_without_explicit_source_rows": label_violations,
    }
    for key, value in expected_pairs.items():
        if aggregate.get(key) != value:
            aggregate_mismatches.append(
                {"field": key, "reported": aggregate.get(key), "recomputed": value}
            )

    status = "passed" if not row_failures and not aggregate_mismatches else "failed"
    return {
        "work_order_id": WORK_ORDER_ID,
        "status": status,
        "w01_inputs": {
            rel(W01_REPORT): {"sha256": sha256(W01_REPORT), "bytes": W01_REPORT.stat().st_size},
            rel(W01_SCRIPT): {"sha256": sha256(W01_SCRIPT), "bytes": W01_SCRIPT.stat().st_size},
            rel(W01_RESULT): {"sha256": sha256(W01_RESULT), "bytes": W01_RESULT.stat().st_size},
        },
        "metrics": {
            "row_count": len(rows),
            "configuration_count": len(configs),
            "three_component_configuration_count": sum(1 for config in configs if len(config) == 3),
            "family_coverage": {
                "families": families,
                **family_coverage,
            },
            "mismatch_count": mismatch_count,
            "mismatch_row_count": sum(1 for item in row_metrics if item["mismatch_count"]),
            "product_only_phi_mismatch_count": product_only_phi_mismatches,
            "singleton_high_shrinkage_source_label_violations": label_violations,
            "true_pair_exclusion_rows": sum(
                1 for row in rows if row.get("true_pair_inclusion") is not True
            ),
        },
        "aggregate_mismatches": aggregate_mismatches,
        "row_failure_count": len(row_failures),
        "row_failures": row_failures[:20],
        "claim_boundary": (
            "Finite CRT/direct-enumeration audit for explicitly supplied residue "
            "predicates only; public product compatibility is only the phi(M) "
            "baseline when gcd(N, M) = 1."
        ),
    }


def write_json(path: Path, data: dict) -> None:
    path.write_text(json.dumps(data, indent=2, sort_keys=True) + "\n")


def update_manifest(command: str, output: dict) -> None:
    manifest = json.loads(MANIFEST_PATH.read_text()) if MANIFEST_PATH.exists() else {}
    manifest.setdefault("problem", "problem_66")
    manifest.setdefault("artifacts", [])
    output_paths = [
        WORKSTREAM / "PROOF_NOTE.md",
        Path(__file__).resolve(),
        OUTPUT_PATH,
        WORKSTREAM / "RESULT.md",
    ]
    entries = []
    for path in output_paths:
        if path.exists():
            entries.append(
                {
                    "path": rel(path),
                    "sha256": sha256(path),
                    "bytes": path.stat().st_size,
                }
            )
    manifest["artifacts"] = [
        item for item in manifest.get("artifacts", [])
        if item.get("work_order_id") != WORK_ORDER_ID
    ]
    manifest["artifacts"].append(
        {
            "work_order_id": WORK_ORDER_ID,
            "description": "Finite CRT source-composition proof note and W01 JSON row verifier.",
            "command": command,
            "parameters": {
                "w01_report": rel(W01_REPORT),
                "high_shrinkage_ratio": HIGH_SHRINKAGE_RATIO,
                "required_row_fields": list(REQUIRED_ROW_FIELDS),
            },
            "w01_input_digests": output["w01_inputs"],
            "outputs": entries,
        }
    )
    write_json(MANIFEST_PATH, manifest)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--report", default=str(W01_REPORT))
    parser.add_argument("--output", default=str(OUTPUT_PATH))
    parser.add_argument("--update-manifest", action="store_true")
    args = parser.parse_args()

    report_path = Path(args.report)
    output_path = Path(args.output)
    report = json.loads(report_path.read_text())
    output = build_output(report)
    write_json(output_path, output)
    if args.update_manifest:
        update_manifest(
            "python3 "
            "problem_66_multi_modulus_residue_source_composition_gate/workstreams/"
            "P066-W02-finite-crt-source-composition-proof-note/"
            "verify_w01_finite_crt_source_composition.py --update-manifest",
            output,
        )
    if output["status"] != "passed":
        print(json.dumps(output["metrics"], sort_keys=True))
        return 1
    print(json.dumps(output["metrics"], sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
