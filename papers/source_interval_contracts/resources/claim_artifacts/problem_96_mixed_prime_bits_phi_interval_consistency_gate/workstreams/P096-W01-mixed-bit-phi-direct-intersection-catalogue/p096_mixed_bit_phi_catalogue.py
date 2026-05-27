#!/usr/bin/env python3
"""Deterministic P096 mixed supplied-bit / supplied-phi catalogue."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
from collections import Counter
from pathlib import Path
from typing import Any


WORKSTREAM_DIR = Path(__file__).resolve().parent
PROBLEM_DIR = WORKSTREAM_DIR.parents[1]
MANIFEST_PATH = PROBLEM_DIR / "artifacts" / "manifest.json"
REPORT_PATH = WORKSTREAM_DIR / "mixed_bit_phi_catalogue_report.json"
SUMMARY_CSV_PATH = WORKSTREAM_DIR / "mixed_bit_phi_summary.csv"
RESULT_PATH = WORKSTREAM_DIR / "RESULT.md"

WORK_ORDER_ID = "P096-W01-mixed-bit-phi-direct-intersection-catalogue"
PROBLEM_ID = "problem_96"
ROW_COUNT_TARGET = 90
PHI_RADII = (0, 1, 4)
P_BIT_SPECS = (
    (8, 0),
    (8, 30),
    (9, 0),
    (9, 80),
    (10, 0),
    (10, 140),
    (11, 0),
    (11, 300),
    (12, 0),
    (12, 700),
)
INPUT_CONTEXT_PATHS = [
    "problem_54_approx_phi_interval_direct_baseline_gate/workstreams/"
    "P054-W01-approx-phi-interval-baseline-catalogue/approx_phi_interval_catalogue.json",
    "problem_68_approx_phi_interval_lean_boundary/workstreams/"
    "P068-W01-approx-phi-interval-lean-boundary/ApproxPhiIntervalBoundary.lean",
    "problem_68_approx_phi_interval_lean_boundary/workstreams/"
    "P068-W01-approx-phi-interval-lean-boundary/selected_p054_row_replay.json",
    "problem_71_supplied_prime_bits_interval_formal_gate/workstreams/"
    "P071-W01-supplied-bit-interval-formal-gate/supplied_bit_replay_report.json",
]


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    if n in (2, 3):
        return True
    if n % 2 == 0:
        return False
    limit = math.isqrt(n)
    for d in range(3, limit + 1, 2):
        if n % d == 0:
            return False
    return True


def next_prime(n: int) -> int:
    candidate = max(2, n)
    if candidate == 2:
        return candidate
    if candidate % 2 == 0:
        candidate += 1
    while not is_prime(candidate):
        candidate += 2
    return candidate


def deterministic_prime_pairs() -> list[dict[str, int]]:
    pairs: list[dict[str, int]] = []
    for index, (p_bits, offset) in enumerate(P_BIT_SPECS):
        p = next_prime((1 << (p_bits - 1)) + 3 + offset)
        q = next_prime((1 << p_bits) + 101 + 2 * offset)
        if p == q:
            q = next_prime(q + 2)
        if p > q:
            p, q = q, p
        pairs.append(
            {
                "pair_index": index,
                "p": p,
                "q": q,
                "p_bits": p.bit_length(),
                "q_bits": q.bit_length(),
                "N": p * q,
                "phi": (p - 1) * (q - 1),
            }
        )
    return pairs


def odd_b_bit_candidates(bits: int) -> range:
    start = 1 << (bits - 1)
    stop = 1 << bits
    if start % 2 == 0:
        start += 1
    return range(start, stop, 2)


def bit_candidates(p: int, bits: int, family: str) -> tuple[list[int], dict[str, Any], str]:
    candidates: list[int] = []
    if family == "high_p":
        supplied_high_bits = 4
        shift = bits - supplied_high_bits
        high_value = p >> shift
        for candidate in odd_b_bit_candidates(bits):
            if candidate >> shift == high_value:
                candidates.append(candidate)
        params = {
            "supplied_high_bits": supplied_high_bits,
            "high_value": high_value,
            "unknown_low_bits": shift,
            "candidate_domain": "odd b-bit integers satisfying supplied high p bits",
        }
    elif family == "low_p":
        supplied_low_bits = 4
        mask = (1 << supplied_low_bits) - 1
        low_value = p & mask
        for candidate in odd_b_bit_candidates(bits):
            if candidate & mask == low_value:
                candidates.append(candidate)
        params = {
            "supplied_low_bits": supplied_low_bits,
            "low_value": low_value,
            "unknown_high_bits_with_b_bit_constraint": bits - supplied_low_bits,
            "candidate_domain": "odd b-bit integers satisfying supplied low p bits",
        }
    elif family == "same_prime_high_low_p":
        supplied_high_bits = 3
        supplied_low_bits = 3
        high_shift = bits - supplied_high_bits
        high_value = p >> high_shift
        low_mask = (1 << supplied_low_bits) - 1
        low_value = p & low_mask
        for candidate in odd_b_bit_candidates(bits):
            if candidate >> high_shift == high_value and candidate & low_mask == low_value:
                candidates.append(candidate)
        params = {
            "supplied_high_bits": supplied_high_bits,
            "high_value": high_value,
            "supplied_low_bits": supplied_low_bits,
            "low_value": low_value,
            "unknown_middle_bits": bits - supplied_high_bits - supplied_low_bits,
            "candidate_domain": "odd b-bit integers satisfying same-prime high and low p bits",
        }
    else:
        raise ValueError(f"unknown family: {family}")
    source_label = f"generated_p_bits:{family}:p_bits={bits}:params={stable_label_params(params)}"
    return candidates, params, source_label


def stable_label_params(params: dict[str, Any]) -> str:
    parts = []
    for key in sorted(params):
        if key == "candidate_domain":
            continue
        parts.append(f"{key}:{params[key]}")
    return ",".join(parts)


def phi_candidates(N: int, phi: int, radius: int) -> tuple[list[int], list[dict[str, int]], dict[str, Any], str]:
    interval_low = phi - radius
    interval_high = phi + radius
    accepted: list[int] = []
    scan_records: list[dict[str, int]] = []
    for supplied_phi in range(interval_low, interval_high + 1):
        s = N - supplied_phi + 1
        discriminant = s * s - 4 * N
        if discriminant < 0:
            continue
        root = math.isqrt(discriminant)
        if root * root != discriminant:
            continue
        if (s - root) % 2 != 0:
            continue
        p_candidate = (s - root) // 2
        q_candidate = (s + root) // 2
        if p_candidate > 1 and p_candidate * q_candidate == N:
            accepted.append(p_candidate)
            scan_records.append(
                {
                    "supplied_phi": supplied_phi,
                    "s": s,
                    "discriminant": discriminant,
                    "sqrt_discriminant": root,
                    "p": p_candidate,
                    "q": q_candidate,
                }
            )
    accepted = sorted(set(accepted))
    params = {
        "interval_low": interval_low,
        "interval_high": interval_high,
        "radius": radius,
        "scan_width_phi_values": interval_high - interval_low + 1,
        "method": "s=N-phi+1 with square discriminant and direct p*q=N checks",
    }
    source_label = f"generated_phi_interval:center=true_phi:radius={radius}:closed=[{interval_low},{interval_high}]"
    return accepted, scan_records, params, source_label


def build_rows() -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    families = ("high_p", "low_p", "same_prime_high_low_p")
    for pair in deterministic_prime_pairs():
        for family in families:
            bit_set, bit_params, bit_source = bit_candidates(pair["p"], pair["p_bits"], family)
            for radius in PHI_RADII:
                phi_set, phi_scan_records, phi_params, phi_source = phi_candidates(pair["N"], pair["phi"], radius)
                mixed_set = sorted(set(bit_set).intersection(phi_set))
                accepted_singleton_certificate = (
                    len(mixed_set) == 1
                    and pair["N"] % mixed_set[0] == 0
                    and mixed_set[0] == pair["p"]
                )
                reason_codes = ["mixed_direct_intersection_only"]
                if accepted_singleton_certificate:
                    reason_codes.append("accepted_singleton_divisibility_certificate")
                if pair["p"] not in bit_set:
                    reason_codes.append("reject_missing_bit_source")
                if pair["p"] not in phi_set:
                    reason_codes.append("reject_missing_phi_source")
                if pair["p"] not in mixed_set:
                    reason_codes.append("reject_true_factor_not_contained")
                row = {
                    "row_id": f"p096_r{len(rows):03d}_{family}_radius{radius}",
                    "pair_index": pair["pair_index"],
                    "N": pair["N"],
                    "N_bits": pair["N"].bit_length(),
                    "p": pair["p"],
                    "q": pair["q"],
                    "p_bits": pair["p_bits"],
                    "q_bits": pair["q_bits"],
                    "phi_true": pair["phi"],
                    "predicate_family": family,
                    "p_bit_source_label": bit_source,
                    "p_bit_params": bit_params,
                    "phi_interval_source_label": phi_source,
                    "phi_interval_params": phi_params,
                    "bit_only_candidates": bit_set,
                    "bit_only_width": len(bit_set),
                    "phi_only_candidates": phi_set,
                    "phi_only_width": len(phi_set),
                    "phi_square_discriminant_hits": phi_scan_records,
                    "mixed_direct_intersection_candidates": mixed_set,
                    "mixed_direct_intersection_width": len(mixed_set),
                    "bit_only_contains_true_p": pair["p"] in bit_set,
                    "phi_only_contains_true_p": pair["p"] in phi_set,
                    "mixed_contains_true_p": pair["p"] in mixed_set,
                    "negative_control": False,
                    "claims_improvement_beyond_direct_intersection": False,
                    "accepted_singleton_divisibility_certificate": accepted_singleton_certificate,
                    "reason_codes": reason_codes,
                }
                rows.append(row)
    return rows


def aggregate(rows: list[dict[str, Any]]) -> dict[str, Any]:
    containment_failures = [
        row["row_id"]
        for row in rows
        if not row["negative_control"]
        and not (
            row["bit_only_contains_true_p"]
            and row["phi_only_contains_true_p"]
            and row["mixed_contains_true_p"]
        )
    ]
    overclaim_without_certificate = [
        row["row_id"]
        for row in rows
        if row["claims_improvement_beyond_direct_intersection"]
        and not row["accepted_singleton_divisibility_certificate"]
    ]
    return {
        "row_count": len(rows),
        "predicate_family_counts": dict(Counter(row["predicate_family"] for row in rows)),
        "phi_radius_counts": dict(Counter(str(row["phi_interval_params"]["radius"]) for row in rows)),
        "true_factor_containment_failures": len(containment_failures),
        "true_factor_containment_failure_rows": containment_failures,
        "bit_only_singleton_count": sum(row["bit_only_width"] == 1 for row in rows),
        "phi_only_singleton_count": sum(row["phi_only_width"] == 1 for row in rows),
        "mixed_singleton_count": sum(row["mixed_direct_intersection_width"] == 1 for row in rows),
        "rows_where_mixed_width_less_than_both_single_source_widths": sum(
            row["mixed_direct_intersection_width"] < row["bit_only_width"]
            and row["mixed_direct_intersection_width"] < row["phi_only_width"]
            for row in rows
        ),
        "rows_claiming_improvement_beyond_direct_intersection": sum(
            row["claims_improvement_beyond_direct_intersection"] for row in rows
        ),
        "accepted_singleton_certificate_count": sum(
            row["accepted_singleton_divisibility_certificate"] for row in rows
        ),
        "overclaim_without_singleton_certificate_count": len(overclaim_without_certificate),
        "overclaim_without_singleton_certificate_rows": overclaim_without_certificate,
        "reason_code_counts": dict(Counter(code for row in rows for code in row["reason_codes"])),
    }


def build_report() -> dict[str, Any]:
    rows = build_rows()
    return {
        "artifact": WORK_ORDER_ID,
        "problem_id": PROBLEM_ID,
        "claim_boundary": (
            "Finite generated toy RSA-style semiprime rows with explicitly supplied p-bit "
            "predicates and explicitly supplied phi(N) intervals only; no ordinary public-N "
            "leakage, side-channel acquisition, Coppersmith/lattice speed-up, GNFS relevance, "
            "large-N factoring, private-key recovery, or practical RSA-break claim is made."
        ),
        "deterministic_parameters": {
            "prime_pair_specs": [{"p_bits": bits, "offset": offset} for bits, offset in P_BIT_SPECS],
            "phi_radii": list(PHI_RADII),
            "predicate_families": ["high_p", "low_p", "same_prime_high_low_p"],
            "row_count_target": ROW_COUNT_TARGET,
            "candidate_domain": "odd p-bit integer candidates for p-bit predicates",
        },
        "input_context_paths": INPUT_CONTEXT_PATHS,
        "aggregate_counts": aggregate(rows),
        "rows": rows,
    }


def write_summary_csv(report: dict[str, Any], path: Path) -> None:
    fields = [
        "row_id",
        "predicate_family",
        "phi_radius",
        "N_bits",
        "p_bits",
        "q_bits",
        "bit_only_width",
        "phi_only_width",
        "mixed_direct_intersection_width",
        "bit_only_contains_true_p",
        "phi_only_contains_true_p",
        "mixed_contains_true_p",
        "accepted_singleton_divisibility_certificate",
        "claims_improvement_beyond_direct_intersection",
        "reason_codes",
    ]
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        for row in report["rows"]:
            writer.writerow(
                {
                    "row_id": row["row_id"],
                    "predicate_family": row["predicate_family"],
                    "phi_radius": row["phi_interval_params"]["radius"],
                    "N_bits": row["N_bits"],
                    "p_bits": row["p_bits"],
                    "q_bits": row["q_bits"],
                    "bit_only_width": row["bit_only_width"],
                    "phi_only_width": row["phi_only_width"],
                    "mixed_direct_intersection_width": row["mixed_direct_intersection_width"],
                    "bit_only_contains_true_p": row["bit_only_contains_true_p"],
                    "phi_only_contains_true_p": row["phi_only_contains_true_p"],
                    "mixed_contains_true_p": row["mixed_contains_true_p"],
                    "accepted_singleton_divisibility_certificate": row[
                        "accepted_singleton_divisibility_certificate"
                    ],
                    "claims_improvement_beyond_direct_intersection": row[
                        "claims_improvement_beyond_direct_intersection"
                    ],
                    "reason_codes": ";".join(row["reason_codes"]),
                }
            )


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def relative(path: Path) -> str:
    return str(path.resolve().relative_to(PROBLEM_DIR.parents[0].resolve()))


def update_manifest(report_path: Path, summary_path: Path) -> None:
    if MANIFEST_PATH.exists():
        manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    else:
        manifest = {"problem": PROBLEM_ID, "artifacts": []}
    command = (
        "python3 problem_96_mixed_prime_bits_phi_interval_consistency_gate/workstreams/"
        f"{WORK_ORDER_ID}/p096_mixed_bit_phi_catalogue.py --write-json --update-manifest"
    )
    output_paths = [
        WORKSTREAM_DIR / "p096_mixed_bit_phi_catalogue.py",
        report_path,
        summary_path,
    ]
    if RESULT_PATH.exists():
        output_paths.append(RESULT_PATH)
    new_entry = {
        "work_order_id": WORK_ORDER_ID,
        "artifact_type": "deterministic_cpu_local_catalogue_replay",
        "created_by": "problem_96_worker_1",
        "command_lines": [
            "python3 problem_96_mixed_prime_bits_phi_interval_consistency_gate/workstreams/"
            f"{WORK_ORDER_ID}/p096_mixed_bit_phi_catalogue.py --self-test",
            command,
        ],
        "parameters": {
            "prime_pair_specs": [{"p_bits": bits, "offset": offset} for bits, offset in P_BIT_SPECS],
            "phi_radii": list(PHI_RADII),
            "predicate_families": ["high_p", "low_p", "same_prime_high_low_p"],
            "row_count": ROW_COUNT_TARGET,
        },
        "input_context_paths": INPUT_CONTEXT_PATHS,
        "outputs": [
            {
                "path": relative(path),
                "sha256": sha256_file(path),
                "bytes": path.stat().st_size,
            }
            for path in output_paths
        ],
    }
    manifest["artifacts"] = [
        entry
        for entry in manifest.get("artifacts", [])
        if entry.get("work_order_id") != WORK_ORDER_ID
    ]
    manifest["artifacts"].append(new_entry)
    MANIFEST_PATH.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def validate_report(report: dict[str, Any]) -> None:
    aggregate_counts = report["aggregate_counts"]
    if aggregate_counts["row_count"] < 80:
        raise AssertionError("expected at least 80 rows")
    if aggregate_counts["row_count"] != ROW_COUNT_TARGET:
        raise AssertionError(f"expected {ROW_COUNT_TARGET} deterministic rows")
    expected_families = {"high_p", "low_p", "same_prime_high_low_p"}
    if set(aggregate_counts["predicate_family_counts"]) != expected_families:
        raise AssertionError("missing predicate family")
    if aggregate_counts["true_factor_containment_failures"] != 0:
        raise AssertionError("true factor containment failure")
    if aggregate_counts["overclaim_without_singleton_certificate_count"] != 0:
        raise AssertionError("overclaim without singleton certificate")
    if aggregate_counts["rows_claiming_improvement_beyond_direct_intersection"] != 0:
        raise AssertionError("unexpected improvement claim beyond direct intersection")
    for row in report["rows"]:
        if row["mixed_direct_intersection_candidates"] != sorted(
            set(row["bit_only_candidates"]).intersection(row["phi_only_candidates"])
        ):
            raise AssertionError(f"mixed intersection mismatch in {row['row_id']}")
        if row["p"] not in row["bit_only_candidates"]:
            raise AssertionError(f"true p missing from bit candidates in {row['row_id']}")
        if row["p"] not in row["phi_only_candidates"]:
            raise AssertionError(f"true p missing from phi candidates in {row['row_id']}")
        if row["p"] not in row["mixed_direct_intersection_candidates"]:
            raise AssertionError(f"true p missing from mixed candidates in {row['row_id']}")
        if row["accepted_singleton_divisibility_certificate"]:
            candidate = row["mixed_direct_intersection_candidates"][0]
            if row["N"] % candidate != 0 or candidate != row["p"]:
                raise AssertionError(f"bad singleton certificate in {row['row_id']}")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--write-json", action="store_true")
    parser.add_argument("--update-manifest", action="store_true")
    args = parser.parse_args()

    report = build_report()
    validate_report(report)

    if args.write_json:
        REPORT_PATH.write_text(
            json.dumps(report, sort_keys=True, separators=(",", ":")) + "\n",
            encoding="utf-8",
        )
        write_summary_csv(report, SUMMARY_CSV_PATH)
    if args.update_manifest:
        if not args.write_json:
            raise SystemExit("--update-manifest requires --write-json so output digests are current")
        update_manifest(REPORT_PATH, SUMMARY_CSV_PATH)
    if args.self_test:
        counts = report["aggregate_counts"]
        print(
            "self-test passed: "
            f"rows={counts['row_count']} containment_failures="
            f"{counts['true_factor_containment_failures']} overclaim_without_cert="
            f"{counts['overclaim_without_singleton_certificate_count']}"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
