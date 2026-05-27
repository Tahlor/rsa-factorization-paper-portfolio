#!/usr/bin/env python3
"""Independent finite-gate checker for P018 W01 relation-yield artifacts."""

from __future__ import annotations

import argparse
import hashlib
import json
import math
from pathlib import Path
from typing import Any, Dict, Iterable, List, Tuple


WORK_ORDER_ID = "P018-W02-finite-gate-spec-and-verifier"
SOURCE_WORK_ORDER_ID = "P018-W01-public-relation-yield-null-model"
WORKSTREAM_DIR = Path(__file__).resolve().parent
PROBLEM_DIR = WORKSTREAM_DIR.parents[1]
REPO_ROOT = PROBLEM_DIR.parent

DEFAULT_SPEC = WORKSTREAM_DIR / "FINITE_GATE_SPEC.json"
DEFAULT_W01_JSON = (
    PROBLEM_DIR
    / "workstreams"
    / SOURCE_WORK_ORDER_ID
    / "public_relation_yield_null_model_results.json"
)
DEFAULT_MANIFEST = PROBLEM_DIR / "artifacts" / "manifest.json"


class CheckFailure(Exception):
    pass


def load_json(path: Path) -> Any:
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def require(condition: bool, message: str) -> None:
    if not condition:
        raise CheckFailure(message)


def as_int(value: Any, field: str) -> int:
    require(isinstance(value, int), f"{field} must be an integer")
    return value


def aggregate_rows(rows: Iterable[Dict[str, Any]]) -> Dict[str, Dict[str, Any]]:
    by_bits: Dict[str, Dict[str, Any]] = {}
    for row in rows:
        bits = str(as_int(row.get("bit_size"), "row.bit_size"))
        bucket = by_bits.setdefault(
            bits,
            {
                "rows": 0,
                "candidates": 0,
                "relations": 0,
                "dependencies": 0,
                "nontrivial_gcds": 0,
            },
        )
        bucket["rows"] += 1
        bucket["candidates"] += as_int(row.get("candidates_tested"), "row.candidates_tested")
        bucket["relations"] += as_int(row.get("relation_count"), "row.relation_count")
        bucket["dependencies"] += as_int(row.get("dependency_count"), "row.dependency_count")
        bucket["nontrivial_gcds"] += as_int(row.get("nontrivial_gcd_count"), "row.nontrivial_gcd_count")

    for bucket in by_bits.values():
        candidates = bucket["candidates"]
        require(candidates > 0, "aggregate candidate count must be positive")
        bucket["relation_yield_per_100k"] = round(
            100000.0 * bucket["relations"] / candidates, 6
        )
    return by_bits


def validate_parameters(result: Dict[str, Any], spec: Dict[str, Any]) -> None:
    params = result.get("parameters")
    require(isinstance(params, dict), "W01 result lacks parameters object")
    finite = spec.get("finite_parameters")
    require(isinstance(finite, dict), "spec lacks finite_parameters object")

    expected_distributions = [
        item["name"] for item in finite.get("public_candidate_distributions", [])
    ]
    require(params.get("bits") == finite.get("bits"), "bit sizes do not match spec")
    require(
        params.get("samples_per_bits") == finite.get("samples_per_bits"),
        "samples_per_bits does not match spec",
    )
    require(
        params.get("candidate_budget") == finite.get("candidate_budget"),
        "candidate_budget does not match spec",
    )
    require(
        params.get("factor_base_bound") == finite.get("factor_base_bound"),
        "factor_base_bound does not match spec",
    )
    require(params.get("seed") == finite.get("seed"), "seed does not match spec")
    require(
        params.get("distributions") == expected_distributions,
        "public distribution list does not match spec",
    )

    factor_base = params.get("factor_base")
    require(isinstance(factor_base, list) and factor_base, "missing factor_base")
    require(
        factor_base[-1] == finite.get("factor_base_bound"),
        "factor_base upper bound does not match spec",
    )


def validate_rows(result: Dict[str, Any], spec: Dict[str, Any]) -> None:
    rows = result.get("rows")
    require(isinstance(rows, list), "W01 result lacks rows list")
    finite = spec["finite_parameters"]
    distributions = [item["name"] for item in finite["public_candidate_distributions"]]
    bits = finite["bits"]
    samples_per_bits = finite["samples_per_bits"]
    expected_count = len(bits) * samples_per_bits * len(distributions)
    require(len(rows) == expected_count, f"expected {expected_count} rows, got {len(rows)}")

    seen: set[Tuple[int, int, str]] = set()
    for row in rows:
        bit_size = as_int(row.get("bit_size"), "row.bit_size")
        sample_id = as_int(row.get("sample_id"), "row.sample_id")
        distribution = row.get("distribution")
        require(bit_size in bits, f"unexpected bit size {bit_size}")
        require(0 <= sample_id < samples_per_bits, f"unexpected sample_id {sample_id}")
        require(distribution in distributions, f"unexpected distribution {distribution}")
        require(
            row.get("candidate_budget") == finite["candidate_budget"],
            "row candidate_budget does not match spec",
        )
        require(
            row.get("candidates_tested") == finite["candidate_budget"],
            "row candidates_tested does not match spec",
        )
        require(
            row.get("factor_base_bound") == finite["factor_base_bound"],
            "row factor_base_bound does not match spec",
        )
        require(as_int(row.get("N"), "row.N") > 1, "row N must be greater than 1")
        require((bit_size, sample_id, distribution) not in seen, "duplicate row key")
        seen.add((bit_size, sample_id, distribution))


def validate_aggregates(result: Dict[str, Any], spec: Dict[str, Any]) -> Dict[str, Dict[str, Any]]:
    rows = result["rows"]
    recomputed = aggregate_rows(rows)
    spec_rows = spec.get("aggregate_rows", {})
    spec_yields = spec.get("aggregate_relation_yield_per_100k", {})
    result_by_bits = result.get("aggregates", {}).get("by_bit_size", {})
    require(isinstance(result_by_bits, dict), "W01 result lacks aggregates.by_bit_size")

    for bits, expected in spec_rows.items():
        require(bits in recomputed, f"missing recomputed aggregate for {bits} bits")
        require(bits in result_by_bits, f"missing W01 aggregate for {bits} bits")
        observed = recomputed[bits]
        for field in ["rows", "candidates", "relations", "dependencies", "nontrivial_gcds"]:
            require(
                observed[field] == expected[field],
                f"{bits}-bit recomputed {field}={observed[field]} != spec {expected[field]}",
            )
            require(
                observed[field] == result_by_bits[bits][field],
                f"{bits}-bit recomputed {field} does not match W01 aggregate",
            )
        expected_yield = round(float(spec_yields[bits]), 6)
        observed_yield = round(float(observed["relation_yield_per_100k"]), 6)
        result_yield = round(float(result_by_bits[bits]["relation_yield_per_100k"]), 6)
        require(
            observed_yield == expected_yield,
            f"{bits}-bit relation yield {observed_yield} != spec {expected_yield}",
        )
        require(
            observed_yield == result_yield,
            f"{bits}-bit relation yield does not match W01 aggregate",
        )
    return recomputed


def validate_manifest(manifest: Dict[str, Any], spec: Dict[str, Any]) -> int:
    artifacts = manifest.get("artifacts")
    require(isinstance(artifacts, list), "manifest lacks artifacts list")
    expected_paths = set(spec.get("w01_manifest_artifacts", []))
    w01_entries = [
        item for item in artifacts if item.get("work_order_id") == SOURCE_WORK_ORDER_ID
    ]
    found_paths = {item.get("path") for item in w01_entries}
    missing = sorted(expected_paths - found_paths)
    require(not missing, f"manifest missing W01 artifacts: {missing}")

    checked = 0
    for item in w01_entries:
        rel_path = item.get("path")
        require(isinstance(rel_path, str), "W01 manifest artifact path must be a string")
        digest = item.get("sha256")
        require(isinstance(digest, str) and len(digest) == 64, f"bad digest for {rel_path}")
        abs_path = REPO_ROOT / rel_path
        require(abs_path.exists(), f"manifest artifact does not exist: {rel_path}")
        actual = sha256_file(abs_path)
        require(actual == digest, f"sha256 mismatch for {rel_path}")
        checked += 1
    return checked


def validate_certificates(result: Dict[str, Any]) -> Tuple[int, int]:
    checked = 0
    rows_with_capped_certificates = 0
    for row in result["rows"]:
        n = as_int(row.get("N"), "row.N")
        certificates = row.get("certificates", [])
        require(isinstance(certificates, list), "row certificates must be a list")
        capped = as_int(row.get("certificate_count_capped"), "row.certificate_count_capped")
        nontrivial_count = as_int(row.get("nontrivial_gcd_count"), "row.nontrivial_gcd_count")
        require(
            nontrivial_count == len(certificates) + capped,
            "nontrivial_gcd_count must equal recorded certificates plus capped count",
        )
        if capped:
            rows_with_capped_certificates += 1
        for cert in certificates:
            x = as_int(cert.get("x_mod_n"), "certificate.x_mod_n") % n
            y = as_int(cert.get("y_mod_n"), "certificate.y_mod_n") % n
            factor = as_int(cert.get("factor"), "certificate.factor")
            cofactor = as_int(cert.get("cofactor"), "certificate.cofactor")
            require(factor * cofactor == n, "certificate factor * cofactor != N")
            require(pow(x, 2, n) == pow(y, 2, n), "certificate square congruence fails")

            gcd_minus = math.gcd(x - y, n)
            gcd_plus = math.gcd(x + y, n)
            require(
                gcd_minus == as_int(cert.get("gcd_minus"), "certificate.gcd_minus"),
                "recorded gcd_minus does not match public recomputation",
            )
            require(
                gcd_plus == as_int(cert.get("gcd_plus"), "certificate.gcd_plus"),
                "recorded gcd_plus does not match public recomputation",
            )
            nontrivial = [g for g in (gcd_minus, gcd_plus) if 1 < g < n]
            require(nontrivial, "certificate lacks nontrivial public gcd")
            require(
                factor in nontrivial or cofactor in nontrivial,
                "certificate factor/cofactor is not the public nontrivial gcd",
            )
            checked += 1
    return checked, rows_with_capped_certificates


def evaluate_future_row(row: Dict[str, Any], spec: Dict[str, Any]) -> Dict[str, Any]:
    bit_size = as_int(row.get("bit_size"), "future_row.bit_size")
    finite = spec["finite_parameters"]
    yields = spec["aggregate_relation_yield_per_100k"]
    multiplier = float(spec["promotion_rule"]["relation_yield_multiplier"])
    baseline = float(yields.get(str(bit_size), -1))
    threshold = round(multiplier * baseline, 6)

    if "relation_yield_per_100k" in row:
        relation_yield = float(row["relation_yield_per_100k"])
    else:
        relation_count = as_int(row.get("relation_count"), "future_row.relation_count")
        candidates = as_int(row.get("candidates_tested"), "future_row.candidates_tested")
        require(candidates > 0, "future row candidate count must be positive")
        relation_yield = round(100000.0 * relation_count / candidates, 6)

    reasons: List[str] = []
    if str(bit_size) not in yields:
        reasons.append("bit size is outside the finite W01 gate")
    if row.get("candidate_budget") != finite["candidate_budget"]:
        reasons.append("candidate_budget does not match W01")
    if row.get("factor_base_bound") != finite["factor_base_bound"]:
        reasons.append("factor_base_bound does not match W01")
    if not row.get("public_candidate_rule", False):
        reasons.append("candidate rule is not declared public")
    if relation_yield < threshold:
        reasons.append(f"relation yield {relation_yield:.6f} is below threshold {threshold:.6f}")
    if as_int(row.get("checked_nontrivial_gcd_certificates", 0), "future_row.checked_nontrivial_gcd_certificates") < 1:
        reasons.append("no independently checked nontrivial gcd certificate")

    return {
        "bit_size": bit_size,
        "baseline_relation_yield_per_100k": baseline,
        "required_relation_yield_per_100k": threshold,
        "observed_relation_yield_per_100k": round(relation_yield, 6),
        "passes_gate": not reasons,
        "reasons": reasons,
    }


def run_self_test() -> None:
    spec = {
        "finite_parameters": {
            "candidate_budget": 20000,
            "factor_base_bound": 257,
        },
        "aggregate_relation_yield_per_100k": {"40": 125.833333},
        "promotion_rule": {"relation_yield_multiplier": 3.0},
    }
    passing_row = {
        "bit_size": 40,
        "candidate_budget": 20000,
        "factor_base_bound": 257,
        "relation_yield_per_100k": 378.0,
        "public_candidate_rule": True,
        "checked_nontrivial_gcd_certificates": 1,
    }
    failing_row = dict(passing_row)
    failing_row["relation_yield_per_100k"] = 377.0
    failing_row["checked_nontrivial_gcd_certificates"] = 0
    pass_result = evaluate_future_row(passing_row, spec)
    fail_result = evaluate_future_row(failing_row, spec)
    require(pass_result["passes_gate"], "passing fixture did not pass")
    require(not fail_result["passes_gate"], "failing fixture did not fail")

    n = 77
    x = 13
    y = 20
    require(pow(x, 2, n) == pow(y, 2, n), "self-test square congruence setup failed")
    require(math.gcd(x - y, n) == 7, "self-test gcd_minus setup failed")
    require(math.gcd(x + y, n) == 11, "self-test gcd_plus setup failed")
    print("self-test passed")
    print("fixture bit_size=40 pass: passed")
    print("fixture bit_size=40 fail: failed")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--w01-json", type=Path, default=DEFAULT_W01_JSON)
    parser.add_argument("--manifest", type=Path, default=DEFAULT_MANIFEST)
    parser.add_argument("--spec", type=Path, default=DEFAULT_SPEC)
    parser.add_argument("--future-row", type=Path, help="evaluate one hypothetical future generator row JSON")
    parser.add_argument("--self-test", action="store_true")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    if args.self_test:
        run_self_test()
        return

    spec = load_json(args.spec)
    if args.future_row:
        row = load_json(args.future_row)
        print(json.dumps(evaluate_future_row(row, spec), indent=2, sort_keys=True))
        return

    result = load_json(args.w01_json)
    manifest = load_json(args.manifest)
    require(result.get("workstream_id") == SOURCE_WORK_ORDER_ID, "wrong W01 workstream_id")
    require(spec.get("source_work_order_id") == SOURCE_WORK_ORDER_ID, "wrong source work order in spec")

    validate_parameters(result, spec)
    validate_rows(result, spec)
    aggregates = validate_aggregates(result, spec)
    manifest_count = validate_manifest(manifest, spec)
    certificate_count, capped_rows = validate_certificates(result)

    print("finite gate check passed")
    print(f"manifest W01 artifacts checked: {manifest_count}")
    print(f"recorded public gcd certificates checked: {certificate_count}")
    print(f"rows with capped additional certificates: {capped_rows}")
    print("aggregate relation yields per 100k:")
    for bits in sorted(aggregates, key=int):
        print(f"  {bits}: {aggregates[bits]['relation_yield_per_100k']:.6f}")


if __name__ == "__main__":
    main()
