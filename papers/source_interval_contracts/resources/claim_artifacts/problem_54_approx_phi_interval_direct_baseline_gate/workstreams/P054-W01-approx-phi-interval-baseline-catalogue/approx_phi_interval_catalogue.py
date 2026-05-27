#!/usr/bin/env python3
"""Build the P054 approximate-phi interval/direct-baseline catalogue.

The script is intentionally self-contained and CPU-local.  It studies supplied
intervals for phi(N); it does not model any source that would leak such an
interval from a public RSA modulus.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import random
import time
from pathlib import Path
from typing import Any


PROBLEM_DIR = Path(__file__).resolve().parents[2]
REPO_DIR = PROBLEM_DIR.parent
WORKSTREAM_DIR = Path(__file__).resolve().parent
CATALOGUE_PATH = WORKSTREAM_DIR / "approx_phi_interval_catalogue.json"
MANIFEST_PATH = PROBLEM_DIR / "artifacts" / "manifest.json"
P030_FIXTURES_PATH = (
    REPO_DIR
    / "problem_30_totient_carmichael_leak_certificate_boundary"
    / "workstreams"
    / "P030-W01-phi-lambda-bridge-certificate"
    / "fixtures.json"
)
P030_RESULTS_PATH = (
    REPO_DIR
    / "problem_30_totient_carmichael_leak_certificate_boundary"
    / "workstreams"
    / "P030-W01-phi-lambda-bridge-certificate"
    / "results.json"
)
P030_SUMMARY_PATH = (
    REPO_DIR
    / "problem_30_totient_carmichael_leak_certificate_boundary"
    / "workstreams"
    / "P030-W02-paper-integration-boundary-note"
    / "fixture_table_summary.json"
)

BIT_SIZES = [32, 48, 64, 80, 96]
SAMPLES_PER_BITS = 3
SEED = 20260522
ERROR_RADII = [0, 1, 2, 4, 8, 16, 32, 64, 128]
TEN_X_THRESHOLD = 10
ENUMERATION_CAP = 2_000_000


def is_probable_prime(n: int) -> bool:
    if n < 2:
        return False
    small_primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]
    for p in small_primes:
        if n == p:
            return True
        if n % p == 0:
            return False
    d = n - 1
    s = 0
    while d % 2 == 0:
        s += 1
        d //= 2
    # These bases are deterministic for n < 2^128 in this toy range.
    for a in [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]:
        if a >= n:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = (x * x) % n
            if x == n - 1:
                break
        else:
            return False
    return True


def random_prime(rng: random.Random, bits: int) -> int:
    lo = 1 << (bits - 1)
    hi = (1 << bits) - 1
    while True:
        n = rng.randrange(lo, hi + 1) | 1
        if is_probable_prime(n):
            return n


def generated_samples() -> list[dict[str, int]]:
    rng = random.Random(SEED)
    samples: list[dict[str, int]] = []
    for bit_size in BIT_SIZES:
        prime_bits = bit_size // 2
        seen: set[int] = set()
        sample_id = 0
        min_gap = 1 << max(4, prime_bits - 4)
        while sample_id < SAMPLES_PER_BITS:
            p = random_prime(rng, prime_bits)
            q = random_prime(rng, prime_bits)
            if p == q:
                continue
            p, q = sorted((p, q))
            n = p * q
            if n in seen or n.bit_length() != bit_size:
                continue
            if q - p < min_gap:
                continue
            seen.add(n)
            phi = (p - 1) * (q - 1)
            samples.append(
                {
                    "bit_size": bit_size,
                    "sample_id": sample_id,
                    "prime_bit_length": prime_bits,
                    "N": n,
                    "p": p,
                    "q": q,
                    "phi": phi,
                    "s": p + q,
                    "D": (p - q) * (p - q),
                }
            )
            sample_id += 1
    return samples


def first_p_with_f_at_most(n: int, s_hi: int, upper: int) -> int | None:
    lo, hi = 1, upper
    answer: int | None = None
    while lo <= hi:
        mid = (lo + hi) // 2
        if mid * mid + n <= s_hi * mid:
            answer = mid
            hi = mid - 1
        else:
            lo = mid + 1
    return answer


def last_p_with_f_at_least(n: int, s_lo: int, upper: int) -> int | None:
    lo, hi = 1, upper
    answer: int | None = None
    while lo <= hi:
        mid = (lo + hi) // 2
        if mid * mid + n >= s_lo * mid:
            answer = mid
            lo = mid + 1
        else:
            hi = mid - 1
    return answer


def direct_p_interval(n: int, s_lo: int, s_hi: int) -> tuple[int | None, int | None]:
    upper = math.isqrt(n)
    lo = first_p_with_f_at_most(n, s_hi, upper)
    hi = last_p_with_f_at_least(n, s_lo, upper)
    if lo is None or hi is None or lo > hi:
        return None, None
    return lo, hi


def check_discriminant_path(n: int, s_lo: int, s_hi: int) -> dict[str, Any]:
    discriminant_candidate_count = 0
    square_parity_candidate_count = 0
    recovered: list[dict[str, int]] = []
    for s in range(s_lo, s_hi + 1):
        d = s * s - 4 * n
        if d < 0:
            continue
        discriminant_candidate_count += 1
        g = math.isqrt(d)
        if g * g != d or (s - g) % 2 or (s + g) % 2:
            continue
        square_parity_candidate_count += 1
        p = (s - g) // 2
        q = (s + g) // 2
        if p > 0 and p * q == n:
            recovered.append({"p": min(p, q), "q": max(p, q), "s": s, "D": d})
    return {
        "discriminant_candidate_count": discriminant_candidate_count,
        "square_parity_candidate_count": square_parity_candidate_count,
        "recovered_factor_candidates": recovered,
    }


def check_direct_p_path(
    n: int, phi_lo: int, phi_hi: int, s_lo: int, s_hi: int
) -> dict[str, Any]:
    p_lo, p_hi = direct_p_interval(n, s_lo, s_hi)
    if p_lo is None or p_hi is None:
        return {
            "p_interval": None,
            "candidate_space_size": 0,
            "candidates_tested": 0,
            "cap_status": "not_capped",
            "enumeration_cap": ENUMERATION_CAP,
            "runtime_seconds": 0.0,
            "recovered_factor_status": "not_recovered",
            "recovered_factor_candidates": [],
        }

    candidate_space_size = p_hi - p_lo + 1
    cap_status = (
        "not_capped" if candidate_space_size <= ENUMERATION_CAP else "capped"
    )
    candidates_tested = min(candidate_space_size, ENUMERATION_CAP)
    recovered: list[dict[str, int]] = []
    start = time.perf_counter()
    for offset in range(candidates_tested):
        p = p_lo + offset
        if n % p != 0:
            continue
        q = n // p
        phi = (p - 1) * (q - 1)
        if phi_lo <= phi <= phi_hi:
            recovered.append({"p": min(p, q), "q": max(p, q), "phi": phi})
    runtime = time.perf_counter() - start
    return {
        "p_interval": [p_lo, p_hi],
        "candidate_space_size": candidate_space_size,
        "candidates_tested": candidates_tested,
        "cap_status": cap_status,
        "enumeration_cap": ENUMERATION_CAP,
        "runtime_seconds": runtime,
        "recovered_factor_status": "recovered" if recovered else "not_recovered",
        "recovered_factor_candidates": recovered,
    }


def canonical_pairs(rows: list[dict[str, int]]) -> list[list[int]]:
    return sorted([[int(row["p"]), int(row["q"])] for row in rows])


def build_generated_row(sample: dict[str, int], radius: int) -> dict[str, Any]:
    n = sample["N"]
    phi_hat = sample["phi"]
    phi_lo = max(0, phi_hat - radius)
    phi_hi = phi_hat + radius
    s_lo = n - phi_hi + 1
    s_hi = n - phi_lo + 1
    disc = check_discriminant_path(n, s_lo, s_hi)
    direct = check_direct_p_path(n, phi_lo, phi_hi, s_lo, s_hi)
    disc_pairs = canonical_pairs(disc["recovered_factor_candidates"])
    direct_pairs = canonical_pairs(direct["recovered_factor_candidates"])
    mismatch = disc_pairs != direct_pairs or direct["cap_status"] != "not_capped"
    direct_size = direct["candidate_space_size"]
    discriminant_count = max(1, disc["discriminant_candidate_count"])
    ratio = direct_size / discriminant_count if discriminant_count else None
    clears_gate = (
        direct["cap_status"] == "not_capped"
        and direct_size >= TEN_X_THRESHOLD * discriminant_count
    )
    return {
        "row_type": "generated_approx_phi_interval",
        "family": f"bits_{sample['bit_size']}_radius_{radius}",
        "bit_size": sample["bit_size"],
        "sample_id": sample["sample_id"],
        "N": n,
        "p": sample["p"],
        "q": sample["q"],
        "phi_exact": sample["phi"],
        "phi_hat": phi_hat,
        "error_radius": radius,
        "phi_interval": [phi_lo, phi_hi],
        "s_interval": [s_lo, s_hi],
        "D_interval": [s_lo * s_lo - 4 * n, s_hi * s_hi - 4 * n],
        "D_formula": "D=s*s-4*N for integer s in the closed s_interval",
        "true_phi_contained": phi_lo <= sample["phi"] <= phi_hi,
        "true_factor_contained": direct["p_interval"] is not None
        and direct["p_interval"][0] <= sample["p"] <= direct["p_interval"][1],
        "discriminant_candidate_count": disc["discriminant_candidate_count"],
        "square_parity_candidate_count": disc["square_parity_candidate_count"],
        "discriminant_recovered_factor_candidates": disc[
            "recovered_factor_candidates"
        ],
        "direct_p_interval_baseline": direct,
        "accepted_candidate_cross_check": {
            "discriminant_pairs": disc_pairs,
            "direct_pairs": direct_pairs,
            "agree": disc_pairs == direct_pairs,
        },
        "interval_arithmetic_mismatch": mismatch,
        "ten_x_gate": {
            "metric": "direct_p_candidate_space_size >= 10 * discriminant_candidate_count",
            "threshold": TEN_X_THRESHOLD,
            "direct_to_discriminant_ratio": ratio,
            "clears": clears_gate,
        },
    }


def load_json(path: Path) -> dict[str, Any]:
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def build_exact_controls() -> list[dict[str, Any]]:
    fixtures = load_json(P030_FIXTURES_PATH)
    results = load_json(P030_RESULTS_PATH)
    result_by_id = {row["id"]: row for row in results["rows"]}
    controls: list[dict[str, Any]] = []
    for record in fixtures["records"]:
        if "phi" not in record:
            continue
        n = int(record["N"])
        phi = int(record["phi"])
        s = n - phi + 1
        disc = check_discriminant_path(n, s, s)
        direct = check_direct_p_path(n, phi, phi, s, s)
        result = result_by_id[record["id"]]
        controls.append(
            {
                "row_type": "p030_exact_supplied_phi_control",
                "control_only_not_approx_speedup_row": True,
                "source_fixture_id": record["id"],
                "source_kind": record["kind"],
                "N": n,
                "phi_supplied": phi,
                "s": s,
                "D": s * s - 4 * n,
                "p030_expected_accepted": record["expect"]["accepted"],
                "p030_actual_accepted": result["accepted"],
                "p030_reason": result["reason"],
                "discriminant_candidate_count": disc[
                    "discriminant_candidate_count"
                ],
                "square_parity_candidate_count": disc[
                    "square_parity_candidate_count"
                ],
                "direct_p_interval_baseline": direct,
                "accepted_candidate_cross_check": {
                    "discriminant_pairs": canonical_pairs(
                        disc["recovered_factor_candidates"]
                    ),
                    "direct_pairs": canonical_pairs(
                        direct["recovered_factor_candidates"]
                    ),
                    "agree": canonical_pairs(disc["recovered_factor_candidates"])
                    == canonical_pairs(direct["recovered_factor_candidates"]),
                },
            }
        )
    return controls


def build_catalogue() -> dict[str, Any]:
    samples = generated_samples()
    rows = [
        build_generated_row(sample, radius)
        for sample in samples
        for radius in ERROR_RADII
    ]
    exact_controls = build_exact_controls()
    mismatches = [
        {
            "bit_size": row["bit_size"],
            "sample_id": row["sample_id"],
            "error_radius": row["error_radius"],
            "reason": "candidate_cross_check_disagreed_or_direct_path_capped",
        }
        for row in rows
        if row["interval_arithmetic_mismatch"]
    ]
    gate_clear_rows = [
        {
            "family": row["family"],
            "bit_size": row["bit_size"],
            "sample_id": row["sample_id"],
            "error_radius": row["error_radius"],
            "direct_to_discriminant_ratio": row["ten_x_gate"][
                "direct_to_discriminant_ratio"
            ],
            "direct_p_candidate_space_size": row["direct_p_interval_baseline"][
                "candidate_space_size"
            ],
            "discriminant_candidate_count": row["discriminant_candidate_count"],
        }
        for row in rows
        if row["ten_x_gate"]["clears"]
    ]
    by_family: dict[str, dict[str, Any]] = {}
    for row in rows:
        family = row["family"]
        family_summary = by_family.setdefault(
            family,
            {
                "row_count": 0,
                "clear_row_count": 0,
                "clears_10x_gate": False,
                "max_direct_to_discriminant_ratio": None,
            },
        )
        family_summary["row_count"] += 1
        if row["ten_x_gate"]["clears"]:
            family_summary["clear_row_count"] += 1
            family_summary["clears_10x_gate"] = True
        ratio = row["ten_x_gate"]["direct_to_discriminant_ratio"]
        if (
            family_summary["max_direct_to_discriminant_ratio"] is None
            or ratio > family_summary["max_direct_to_discriminant_ratio"]
        ):
            family_summary["max_direct_to_discriminant_ratio"] = ratio
    return {
        "schema": "p054_approx_phi_interval_direct_baseline_catalogue_v1",
        "problem_id": "problem_54",
        "work_order_id": "P054-W01-approx-phi-interval-baseline-catalogue",
        "claim_boundary": (
            "Finite CPU-local rows for explicitly supplied approximate phi(N) "
            "intervals only; no ordinary RSA leakage, practical RSA break, "
            "Coppersmith/lattice, side-channel, GNFS, GPU, or remote-compute "
            "claim is made."
        ),
        "parameters": {
            "seed": SEED,
            "bit_sizes": BIT_SIZES,
            "samples_per_bits": SAMPLES_PER_BITS,
            "error_radii": ERROR_RADII,
            "ten_x_threshold": TEN_X_THRESHOLD,
            "enumeration_cap": ENUMERATION_CAP,
        },
        "source_controls": {
            "p030_fixtures_path": str(P030_FIXTURES_PATH.relative_to(REPO_DIR)),
            "p030_results_path": str(P030_RESULTS_PATH.relative_to(REPO_DIR)),
            "p030_fixture_table_summary_path": str(
                P030_SUMMARY_PATH.relative_to(REPO_DIR)
            ),
        },
        "generated_sample_count": len(samples),
        "generated_approx_phi_row_count": len(rows),
        "exact_control_row_count": len(exact_controls),
        "summary": {
            "interval_arithmetic_mismatch_count": len(mismatches),
            "ten_x_gate_clear_row_count": len(gate_clear_rows),
            "ten_x_gate_clear_families": sorted(
                {row["family"] for row in gate_clear_rows}
            ),
            "all_generated_rows_true_phi_contained": all(
                row["true_phi_contained"] for row in rows
            ),
            "all_generated_rows_true_factor_contained": all(
                row["true_factor_contained"] for row in rows
            ),
            "direct_path_capped_rows": sum(
                1
                for row in rows
                if row["direct_p_interval_baseline"]["cap_status"] != "not_capped"
            ),
        },
        "ten_x_gate_by_row_family": by_family,
        "interval_arithmetic_mismatches": mismatches,
        "generated_samples": samples,
        "rows": rows,
        "exact_controls": exact_controls,
    }


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def write_catalogue() -> dict[str, Any]:
    catalogue = build_catalogue()
    CATALOGUE_PATH.write_text(
        json.dumps(catalogue, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    return catalogue


def update_manifest(command_line: str) -> None:
    catalogue = write_catalogue()
    manifest = load_json(MANIFEST_PATH)
    artifacts = [
        entry
        for entry in manifest.get("artifacts", [])
        if entry.get("work_order_id")
        != "P054-W01-approx-phi-interval-baseline-catalogue"
    ]
    for path in [Path(__file__).resolve(), CATALOGUE_PATH, WORKSTREAM_DIR / "RESULT.md"]:
        if not path.exists():
            continue
        artifacts.append(
            {
                "work_order_id": "P054-W01-approx-phi-interval-baseline-catalogue",
                "path": str(path.relative_to(REPO_DIR)),
                "sha256": sha256_file(path),
                "command_line": command_line,
                "parameters": catalogue["parameters"],
            }
        )
    manifest["artifacts"] = artifacts
    MANIFEST_PATH.write_text(
        json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )


def self_test() -> None:
    catalogue = build_catalogue()
    assert catalogue["generated_approx_phi_row_count"] >= 120
    assert catalogue["exact_control_row_count"] >= 2
    assert catalogue["summary"]["interval_arithmetic_mismatch_count"] == 0
    assert catalogue["summary"]["direct_path_capped_rows"] == 0
    assert all(
        row["accepted_candidate_cross_check"]["agree"] for row in catalogue["rows"]
    )
    assert all(row["true_phi_contained"] for row in catalogue["rows"])
    assert all(row["true_factor_contained"] for row in catalogue["rows"])
    print(
        "self-test passed: "
        f"{catalogue['generated_approx_phi_row_count']} generated rows, "
        f"{catalogue['exact_control_row_count']} exact controls, "
        f"{catalogue['summary']['ten_x_gate_clear_row_count']} 10x rows, "
        "0 mismatches"
    )


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--update-manifest", action="store_true")
    args = parser.parse_args()
    command_line = (
        "python3 "
        "problem_54_approx_phi_interval_direct_baseline_gate/workstreams/"
        "P054-W01-approx-phi-interval-baseline-catalogue/"
        "approx_phi_interval_catalogue.py"
    )
    if args.self_test:
        self_test()
    elif args.update_manifest:
        update_manifest(command_line + " --update-manifest")
        print(f"updated {MANIFEST_PATH.relative_to(REPO_DIR)}")
    else:
        write_catalogue()
        print(f"wrote {CATALOGUE_PATH.relative_to(REPO_DIR)}")


if __name__ == "__main__":
    main()
