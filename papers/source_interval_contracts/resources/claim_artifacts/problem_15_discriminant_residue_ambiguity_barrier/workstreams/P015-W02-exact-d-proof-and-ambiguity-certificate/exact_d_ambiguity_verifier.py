#!/usr/bin/env python3
"""Verify P015-W01 exact-D rows and build a compact ambiguity certificate."""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import time
from pathlib import Path
from typing import Any


WORK_ORDER_ID = "P015-W02-exact-d-proof-and-ambiguity-certificate"
HERE = Path(__file__).resolve().parent
PROBLEM_DIR = HERE.parents[1]
W01_JSON = (
    PROBLEM_DIR
    / "workstreams"
    / "P015-W01-discriminant-residue-catalogue"
    / "discriminant_residue_catalogue_results.json"
)
DEFAULT_CERTIFICATE = HERE / "exact_d_ambiguity_certificate.json"
DEFAULT_MANIFEST = PROBLEM_DIR / "artifacts" / "manifest.json"
THEOREM_TARGET = HERE / "EXACT_D_THEOREM_TARGET.md"
RESULT_NOTE = HERE / "RESULT.md"

EXPECTED_SUMMARY = {
    "sample_count": 15,
    "row_count": 240,
    "bit_sizes": [32, 48, 64, 80, 96],
    "baseline_failures": 0,
    "fixed_sample_ambiguity_witnesses": 195,
    "cross_sample_collision_witnesses": 23,
}


def is_square(value: int) -> tuple[bool, int]:
    if value < 0:
        return False, 0
    root = math.isqrt(value)
    return root * root == value, root


def count_congruence(lo: int, hi: int, modulus: int, residue: int) -> int:
    if modulus <= 0:
        raise ValueError(f"modulus must be positive, got {modulus}")
    if hi < lo:
        return 0
    first = lo + ((residue - lo) % modulus)
    if first > hi:
        return 0
    return ((hi - first) // modulus) + 1


def high_bit_interval(sample: dict[str, Any], known_bits: int) -> tuple[int, int, int]:
    d = int(sample["D"])
    d_bit_length = max(1, d.bit_length())
    bounds = sample["candidate_d_bounds"]
    d_low = int(bounds["low"])
    d_high = int(bounds["high"])
    if known_bits <= 0:
        return d_low, d_high, 0
    if known_bits >= d_bit_length:
        return d, d, d
    shift = d_bit_length - known_bits
    prefix = d >> shift
    lo = max(d_low, 1 << (d_bit_length - 1), prefix << shift)
    hi = min(d_high, (1 << d_bit_length) - 1, ((prefix + 1) << shift) - 1)
    return lo, hi, prefix


def approx_equal(left: float, right: float, tolerance: float = 1e-12) -> bool:
    if math.isinf(left) or math.isinf(right):
        return math.isinf(left) and math.isinf(right)
    return abs(left - right) <= tolerance * max(1.0, abs(left), abs(right))


def recover_from_exact_d(n: int, d: int) -> dict[str, Any]:
    d_is_square, g = is_square(d)
    d_plus_4n_is_square, s = is_square(d + 4 * n)
    parity_integral = (s - g) % 2 == 0 and (s + g) % 2 == 0
    if d_is_square and d_plus_4n_is_square and parity_integral:
        p = (s - g) // 2
        q = (s + g) // 2
        factors = tuple(sorted((p, q)))
        multiply_to_n = factors[0] * factors[1] == n
    else:
        factors = None
        multiply_to_n = False
    return {
        "D_is_square": d_is_square,
        "sqrt_D": g,
        "D_plus_4N_is_square": d_plus_4n_is_square,
        "sqrt_D_plus_4N": s,
        "parity_integral": parity_integral,
        "recovered_factors": factors,
        "multiply_to_N": multiply_to_n,
    }


def load_w01(path: Path) -> dict[str, Any]:
    with path.open("r", encoding="utf-8") as handle:
        data = json.load(handle)
    if not isinstance(data, dict):
        raise ValueError(f"{path} did not contain a JSON object")
    for key in ("samples", "rows", "summary", "ambiguity_catalogue"):
        if key not in data:
            raise ValueError(f"{path} missing required key {key!r}")
    return data


def row_bounds(row: dict[str, Any]) -> tuple[int, int]:
    bounds = row["candidate_d_bounds"]
    return int(bounds["low"]), int(bounds["high"])


def candidate_count_for_row(row: dict[str, Any], sample: dict[str, Any]) -> int:
    lo, hi = row_bounds(row)
    model = row["leakage_model"]
    params = row["parameters"]
    if model == "exact_discriminant_baseline":
        return 1
    if model == "residue":
        return count_congruence(lo, hi, int(params["modulus"]), int(params["residue"]))
    if model == "high_bits":
        known_bits = int(params["known_bits"])
        interval_lo, interval_hi, prefix = high_bit_interval(sample, known_bits)
        if int(params["prefix"]) != prefix:
            raise ValueError(
                f"{row['sample_id']} high_bits prefix mismatch: "
                f"recorded {params['prefix']} recomputed {prefix}"
            )
        return max(0, interval_hi - interval_lo + 1)
    if model == "low_bits":
        modulus = int(params["modulus"])
        suffix = int(params["suffix"])
        if modulus == 0:
            return 1
        return count_congruence(lo, hi, modulus, suffix)
    raise ValueError(f"unsupported leakage model {model!r}")


def candidate_satisfies_predicate(
    candidate: int, row: dict[str, Any], sample: dict[str, Any]
) -> bool:
    lo, hi = row_bounds(row)
    if not (lo <= candidate <= hi):
        return False
    params = row["parameters"]
    model = row["leakage_model"]
    if model == "residue":
        return candidate % int(params["modulus"]) == int(params["residue"])
    if model == "low_bits":
        modulus = int(params["modulus"])
        if modulus == 0:
            return candidate == int(sample["D"])
        return candidate % modulus == int(params["suffix"])
    if model == "high_bits":
        known_bits = int(params["known_bits"])
        interval_lo, interval_hi, prefix = high_bit_interval(sample, known_bits)
        if not (interval_lo <= candidate <= interval_hi):
            return False
        if known_bits <= 0:
            return True
        d_bit_length = max(1, int(sample["D"]).bit_length())
        if known_bits >= d_bit_length:
            return candidate == int(sample["D"])
        return candidate >> (d_bit_length - known_bits) == prefix
    if model == "exact_discriminant_baseline":
        return candidate == int(sample["D"])
    raise ValueError(f"unsupported leakage model {model!r}")


def collision_key(row: dict[str, Any]) -> tuple[Any, ...]:
    params = row["parameters"]
    model = row["leakage_model"]
    if model == "residue":
        return (row["bit_size"], model, params.get("modulus"), row["leak_value"])
    if model in {"high_bits", "low_bits"}:
        return (row["bit_size"], model, params.get("known_bits"), row["leak_value"])
    return (row["bit_size"], model, row["sample_id"], row["leak_value"])


def verify_declared_summary(data: dict[str, Any]) -> dict[str, Any]:
    summary = data["summary"]
    samples = data["samples"]
    rows = data["rows"]
    ambiguity = data["ambiguity_catalogue"]
    computed = {
        "sample_count": len(samples),
        "row_count": len(rows),
        "bit_sizes": sorted({int(sample["bit_size"]) for sample in samples}),
        "baseline_failures": sum(
            1
            for row in rows
            if row["leakage_model"] == "exact_discriminant_baseline"
            and row["recovered_factor_status"] != "recovered"
        ),
        "fixed_sample_ambiguity_witnesses": sum(
            1
            for row in rows
            if row["leakage_model"] != "exact_discriminant_baseline"
            and int(row["candidate_space_size"]) > 1
        ),
        "cross_sample_collision_witnesses": int(
            ambiguity["cross_sample_collision_witness_count"]
        ),
    }
    for key, expected in EXPECTED_SUMMARY.items():
        if summary.get(key) != expected:
            raise ValueError(
                f"summary[{key!r}] mismatch: expected {expected!r}, got {summary.get(key)!r}"
            )
        if computed[key] != expected:
            raise ValueError(
                f"computed {key!r} mismatch: expected {expected!r}, got {computed[key]!r}"
            )
    return computed


def verify_exact_d_baselines(
    rows: list[dict[str, Any]], samples_by_id: dict[str, dict[str, Any]]
) -> list[dict[str, Any]]:
    verified = []
    for index, row in enumerate(rows):
        if row["leakage_model"] != "exact_discriminant_baseline":
            continue
        sample = samples_by_id[str(row["sample_id"])]
        n = int(sample["N"])
        d = int(row["leak_value"])
        check = recover_from_exact_d(n, d)
        expected_factors = tuple(sorted((int(sample["p"]), int(sample["q"]))))
        flags = {
            "D_matches_sample": d == int(sample["D"]),
            "D_is_square": check["D_is_square"],
            "D_plus_4N_is_square": check["D_plus_4N_is_square"],
            "parity_integral": check["parity_integral"],
            "multiply_to_N": check["multiply_to_N"],
            "factors_match_sample_record": check["recovered_factors"] == expected_factors,
            "row_status_recovered": row["recovered_factor_status"] == "recovered",
            "row_factor_valid": bool(row["recovered_factors_valid"]),
        }
        failed = [name for name, ok in flags.items() if not ok]
        if failed:
            raise ValueError(f"exact-D baseline row {index} failed: {failed}")
        verified.append(
            {
                "source_row_index": index,
                "sample_id": row["sample_id"],
                "bit_size": row["bit_size"],
                "D": d,
                "sqrt_D": check["sqrt_D"],
                "sqrt_D_plus_4N": check["sqrt_D_plus_4N"],
                "recovered_factors": list(check["recovered_factors"]),
                "verification_flags": flags,
            }
        )
    if len(verified) != 15:
        raise ValueError(f"expected 15 exact-D baseline rows, found {len(verified)}")
    return verified


def verify_non_baseline_rows(
    rows: list[dict[str, Any]], samples_by_id: dict[str, dict[str, Any]]
) -> dict[str, Any]:
    model_counts = {"residue": 0, "high_bits": 0, "low_bits": 0}
    for index, row in enumerate(rows):
        model = row["leakage_model"]
        if model == "exact_discriminant_baseline":
            continue
        sample = samples_by_id[str(row["sample_id"])]
        recomputed_count = candidate_count_for_row(row, sample)
        recorded_count = int(row["candidate_space_size"])
        if recomputed_count != recorded_count:
            raise ValueError(
                f"row {index} candidate count mismatch: "
                f"recorded {recorded_count}, recomputed {recomputed_count}"
            )
        direct_interval = int(row["direct_interval_size"])
        expected_reduction = (
            math.inf if recomputed_count == 0 else direct_interval / recomputed_count
        )
        if not approx_equal(expected_reduction, float(row["reduction_vs_direct_interval"])):
            raise ValueError(
                f"row {index} reduction mismatch: recorded "
                f"{row['reduction_vs_direct_interval']}, recomputed {expected_reduction}"
            )
        if bool(row["meets_10x_reduction_metric"]) != (expected_reduction >= 10.0):
            raise ValueError(f"row {index} 10x reduction flag mismatch")
        if model not in model_counts:
            raise ValueError(f"row {index} has unsupported model {model!r}")
        model_counts[model] += 1
    if model_counts != {"residue": 75, "high_bits": 75, "low_bits": 75}:
        raise ValueError(f"unexpected non-baseline model counts: {model_counts}")
    return {"model_counts": model_counts, "verified_non_baseline_rows": sum(model_counts.values())}


def select_fixed_sample_witnesses(
    rows: list[dict[str, Any]], samples_by_id: dict[str, dict[str, Any]]
) -> list[dict[str, Any]]:
    selected: dict[tuple[str, int], dict[str, Any]] = {}
    for index, row in enumerate(rows):
        model = row["leakage_model"]
        if model == "exact_discriminant_baseline" or int(row["candidate_space_size"]) <= 1:
            continue
        key = (model, int(row["bit_size"]))
        if key in selected:
            continue
        sample = samples_by_id[str(row["sample_id"])]
        examples = [int(value) for value in row["candidate_examples"]]
        flags = {
            "candidate_space_multiple": int(row["candidate_space_size"]) > 1,
            "candidate_examples_nonempty": len(examples) > 0,
            "all_examples_inside_bounds_and_match_leakage": all(
                candidate_satisfies_predicate(value, row, sample) for value in examples
            ),
        }
        failed = [name for name, ok in flags.items() if not ok]
        if failed:
            raise ValueError(f"fixed-sample witness row {index} failed: {failed}")
        selected[key] = {
            "source_row_index": index,
            "bit_size": int(row["bit_size"]),
            "sample_id": row["sample_id"],
            "leakage_model": model,
            "parameters": row["parameters"],
            "leak_value": row["leak_value"],
            "candidate_d_bounds": row["candidate_d_bounds"],
            "candidate_space_size": int(row["candidate_space_size"]),
            "candidate_examples": examples,
            "verification_flags": flags,
        }
    expected_keys = {
        (model, bit_size)
        for model in ("residue", "high_bits", "low_bits")
        for bit_size in EXPECTED_SUMMARY["bit_sizes"]
    }
    missing = sorted(expected_keys - set(selected))
    if missing:
        raise ValueError(f"missing fixed-sample witness groups: {missing}")
    return [selected[key] for key in sorted(selected)]


def verify_cross_sample_collisions(
    data: dict[str, Any], rows: list[dict[str, Any]]
) -> list[dict[str, Any]]:
    groups: dict[tuple[Any, ...], list[dict[str, Any]]] = {}
    for index, row in enumerate(rows):
        if row["leakage_model"] == "exact_discriminant_baseline":
            continue
        row_copy = dict(row)
        row_copy["_source_row_index"] = index
        groups.setdefault(collision_key(row), []).append(row_copy)

    examples = data["ambiguity_catalogue"]["cross_sample_collision_examples"]
    if not isinstance(examples, list):
        raise ValueError("cross_sample_collision_examples is not a list")
    verified = []
    for example_index, example in enumerate(examples):
        key = tuple(example["key"])
        group = groups.get(key, [])
        sample_ids = sorted({str(row["sample_id"]) for row in group})
        recorded_sample_ids = sorted(str(value) for value in example["sample_ids"])
        flags = {
            "group_has_at_least_two_distinct_samples": len(sample_ids) >= 2,
            "recorded_samples_match_recomputed_group": recorded_sample_ids == sample_ids,
            "same_bit_size_leakage_model_and_value": all(
                row["bit_size"] == key[0]
                and row["leakage_model"] == key[1]
                and row["leak_value"] == key[3]
                for row in group
            ),
            "row_count_matches": len(group) == int(example["row_count"]),
        }
        failed = [name for name, ok in flags.items() if not ok]
        if failed:
            raise ValueError(f"cross-sample collision example {example_index} failed: {failed}")
        verified.append(
            {
                "source_collision_example_index": example_index,
                "key": list(key),
                "sample_ids": sample_ids,
                "row_count": len(group),
                "source_row_indices": [int(row["_source_row_index"]) for row in group],
                "verification_flags": flags,
            }
        )
    return verified


def build_certificate(input_path: Path) -> dict[str, Any]:
    data = load_w01(input_path)
    samples = data["samples"]
    rows = data["rows"]
    samples_by_id = {str(sample["sample_id"]): sample for sample in samples}
    summary_verified = verify_declared_summary(data)
    exact_d_rows = verify_exact_d_baselines(rows, samples_by_id)
    row_verification = verify_non_baseline_rows(rows, samples_by_id)
    fixed_witnesses = select_fixed_sample_witnesses(rows, samples_by_id)
    cross_collisions = verify_cross_sample_collisions(data, rows)
    return {
        "metadata": {
            "work_order_id": WORK_ORDER_ID,
            "source": rel_to_workspace(input_path),
            "scope": (
                "finite CPU-local certificate for P015-W01 generated rows; exact-D "
                "recovery is for fixed N with explicit D, and ambiguity is bounded "
                "to selected W01 residue/high-bit/low-bit witnesses"
            ),
            "excluded_claims": [
                "ordinary RSA moduli leak D",
                "practical RSA break",
                "asymptotic speed-up",
                "Coppersmith applicability",
                "GNFS relevance",
                "GPU or remote-compute result",
            ],
            "selection_rule": (
                "one fixed-sample multiple-candidate witness per leakage model and "
                "bit size when available, plus all W01 recorded cross-sample "
                "collision examples"
            ),
        },
        "source_summary_verified": summary_verified,
        "exact_d_baseline_checks": exact_d_rows,
        "fixed_sample_witnesses": fixed_witnesses,
        "cross_sample_collision_examples": cross_collisions,
        "verification_summary": {
            **row_verification,
            "verified_exact_d_baseline_rows": len(exact_d_rows),
            "selected_fixed_sample_witnesses": len(fixed_witnesses),
            "verified_cross_sample_collision_examples": len(cross_collisions),
            "all_verification_flags_passed": True,
        },
    }


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def rel_to_workspace(path: Path) -> str:
    resolved = path.resolve()
    try:
        return str(resolved.relative_to(PROBLEM_DIR.parent))
    except ValueError:
        return str(path)


def update_manifest(manifest_path: Path, certificate_path: Path, input_path: Path) -> None:
    if not certificate_path.exists():
        raise FileNotFoundError(f"certificate not found: {certificate_path}")
    for required in (Path(__file__), certificate_path, THEOREM_TARGET, RESULT_NOTE):
        if not required.exists():
            raise FileNotFoundError(f"manifest input missing: {required}")
    if manifest_path.exists():
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    else:
        manifest = {"problem": "problem_15", "artifacts": []}
    rel_cert = rel_to_workspace(certificate_path)
    rel_input = rel_to_workspace(input_path)
    command = (
        "python3 problem_15_discriminant_residue_ambiguity_barrier/workstreams/"
        "P015-W02-exact-d-proof-and-ambiguity-certificate/"
        "exact_d_ambiguity_verifier.py --input "
        f"{rel_input}"
    )
    entries = [
        {
            "path": str(Path(__file__).relative_to(PROBLEM_DIR.parent)),
            "type": "verifier_script",
            "work_order_id": WORK_ORDER_ID,
            "sha256": sha256_file(Path(__file__)),
            "commands": [
                "python3 problem_15_discriminant_residue_ambiguity_barrier/workstreams/"
                "P015-W02-exact-d-proof-and-ambiguity-certificate/"
                "exact_d_ambiguity_verifier.py --self-test",
                command,
            ],
            "parameters": {
                "expected_summary": EXPECTED_SUMMARY,
                "selection_rule": "one fixed witness per leakage model and bit size, plus all recorded W01 cross-sample collision examples",
            },
        },
        {
            "path": rel_cert,
            "type": "certificate_json",
            "work_order_id": WORK_ORDER_ID,
            "sha256": sha256_file(certificate_path),
            "command": command,
            "source": rel_input,
            "parameters": {
                "fixed_witness_groups": [
                    "residue by bit size",
                    "high_bits by bit size",
                    "low_bits by bit size",
                ],
                "cross_sample_collision_examples": "all recorded in W01 ambiguity catalogue",
            },
        },
        {
            "path": str(THEOREM_TARGET.relative_to(PROBLEM_DIR.parent)),
            "type": "theorem_target_note",
            "work_order_id": WORK_ORDER_ID,
            "sha256": sha256_file(THEOREM_TARGET),
            "parameters": {
                "lean_run": False,
                "scope": "fixed-N exact-D recovery and finite P015-W01 catalogue ambiguity",
            },
        },
        {
            "path": str(RESULT_NOTE.relative_to(PROBLEM_DIR.parent)),
            "type": "result_note",
            "work_order_id": WORK_ORDER_ID,
            "sha256": sha256_file(RESULT_NOTE),
        },
    ]
    artifacts = [
        item
        for item in manifest.get("artifacts", [])
        if item.get("work_order_id") != WORK_ORDER_ID
    ]
    artifacts.extend(entries)
    manifest["artifacts"] = artifacts
    manifest["problem"] = "problem_15"
    manifest["updated_at"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    manifest_path.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def write_json(path: Path, payload: dict[str, Any]) -> None:
    path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def run_self_test() -> None:
    recovery = recover_from_exact_d(55, 36)
    assert recovery["D_is_square"]
    assert recovery["D_plus_4N_is_square"]
    assert recovery["parity_integral"]
    assert recovery["recovered_factors"] == (5, 11)
    assert count_congruence(10, 30, 7, 2) == 3
    sample = {"D": 77, "candidate_d_bounds": {"low": 0, "high": 127}}
    assert high_bit_interval(sample, 3) == (64, 79, 4)
    residue_row = {
        "leakage_model": "residue",
        "parameters": {"modulus": 7, "residue": 0},
        "candidate_d_bounds": {"low": 0, "high": 20},
    }
    assert candidate_count_for_row(residue_row, sample) == 3
    low_row = {
        "leakage_model": "low_bits",
        "parameters": {"modulus": 8, "suffix": 5},
        "candidate_d_bounds": {"low": 0, "high": 31},
    }
    assert candidate_count_for_row(low_row, sample) == 4
    high_row = {
        "leakage_model": "high_bits",
        "parameters": {"known_bits": 3, "prefix": 4},
        "candidate_d_bounds": {"low": 0, "high": 127},
    }
    assert candidate_count_for_row(high_row, sample) == 16


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=W01_JSON, help="P015-W01 result JSON")
    parser.add_argument(
        "--output",
        type=Path,
        default=DEFAULT_CERTIFICATE,
        help="certificate JSON output path",
    )
    parser.add_argument("--manifest", type=Path, default=DEFAULT_MANIFEST)
    parser.add_argument("--update-manifest", action="store_true")
    parser.add_argument("--self-test", action="store_true")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    if args.self_test:
        run_self_test()
        print("self-test passed")
        return 0
    certificate = build_certificate(args.input)
    write_json(args.output, certificate)
    if args.update_manifest:
        update_manifest(args.manifest, args.output, args.input)
    summary = certificate["verification_summary"]
    print(
        "verified {verified_exact_d_baseline_rows} exact-D baselines, "
        "{verified_non_baseline_rows} non-baseline rows, "
        "{selected_fixed_sample_witnesses} fixed witnesses, "
        "{verified_cross_sample_collision_examples} recorded collisions".format(**summary)
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
