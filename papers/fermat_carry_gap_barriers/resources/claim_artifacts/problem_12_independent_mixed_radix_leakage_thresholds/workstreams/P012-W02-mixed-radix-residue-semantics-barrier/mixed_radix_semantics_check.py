#!/usr/bin/env python3
"""Check the residue semantics used by the P012-W01 mixed-radix catalogue."""

from __future__ import annotations

import argparse
import hashlib
import json
import math
from pathlib import Path
from typing import Dict, Iterable, List, Sequence, Tuple


WORK_ORDER_ID = "P012-W02-mixed-radix-residue-semantics-barrier"
ROOT = Path(__file__).resolve().parents[3]
W01_RESULT = (
    ROOT
    / "problem_12_independent_mixed_radix_leakage_thresholds"
    / "workstreams"
    / "P012-W01-independent-mixed-radix-threshold-catalogue"
    / "mixed_radix_threshold_results.json"
)
DEFAULT_OUTPUT = Path(__file__).with_name("mixed_radix_semantics_check.json")


def egcd(a: int, b: int) -> Tuple[int, int, int]:
    if b == 0:
        return a, 1, 0
    g, x1, y1 = egcd(b, a % b)
    return g, y1, x1 - (a // b) * y1


def inv_mod(a: int, m: int) -> int:
    g, x, _ = egcd(a % m, m)
    if g != 1:
        raise ValueError(f"{a} is not invertible modulo {m}")
    return x % m


def crt_pair(a: int, mod_a: int, b: int, mod_b: int) -> Tuple[int, int]:
    if math.gcd(mod_a, mod_b) != 1:
        raise ValueError(f"CRT moduli are not coprime: {mod_a}, {mod_b}")
    if mod_a == 1:
        return b % mod_b, mod_b
    if mod_b == 1:
        return a % mod_a, mod_a
    t = ((b - a) * inv_mod(mod_a, mod_b)) % mod_b
    modulus = mod_a * mod_b
    return (a + mod_a * t) % modulus, modulus


def count_residue_in_interval(lo: int, hi: int, residue: int, modulus: int) -> int:
    if lo > hi:
        return 0
    if modulus == 1:
        return hi - lo + 1
    first = residue
    if first < lo:
        first += ((lo - first + modulus - 1) // modulus) * modulus
    if first > hi:
        return 0
    return ((hi - first) // modulus) + 1


def allowed_unit_residues(n: int, source_type: str, m: int, leak: int) -> List[int]:
    residues: List[int] = []
    for r in range(m):
        if math.gcd(r, m) != 1:
            continue
        if source_type == "gap_mod_m":
            ok = (r * r + leak * r - n) % m == 0
        elif source_type == "sum_mod_m":
            ok = (r * r - leak * r + n) % m == 0
        elif source_type == "p_mod_m_control":
            ok = r == leak % m
        else:
            raise ValueError(source_type)
        if ok:
            residues.append(r)
    return residues


def combined_residues(low_leak: int, two_power: int, residues: Sequence[int], m: int) -> List[int]:
    return [crt_pair(low_leak % two_power, two_power, r, m)[0] for r in residues]


def candidate_space(lo: int, hi: int, residues: Iterable[int], modulus: int) -> int:
    return sum(count_residue_in_interval(lo, hi, r, modulus) for r in residues)


def source_leak(sample: Dict[str, int], source_type: str, m: int) -> int:
    if source_type == "gap_mod_m":
        return (sample["q"] - sample["p"]) % m
    if source_type == "sum_mod_m":
        return (sample["p"] + sample["q"]) % m
    if source_type == "p_mod_m_control":
        return sample["p"] % m
    raise ValueError(source_type)


def sha256_path(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def check_rows(w01: Dict[str, object]) -> Dict[str, object]:
    samples = {
        (sample["bit_size"], sample["sample_id"], sample["N"]): sample
        for sample in w01["samples"]
    }
    mismatches: List[Dict[str, object]] = []
    source_coverage: Dict[str, int] = {}
    source_allowed_residue_totals: Dict[str, int] = {}
    source_candidate_space_totals: Dict[str, int] = {}
    odd_moduli = set()
    bit_sizes = set()

    for index, row in enumerate(w01["rows"]):
        source_type = row["source_type"]
        source_coverage[source_type] = source_coverage.get(source_type, 0) + 1
        odd_moduli.add(row["odd_modulus_m"])
        bit_sizes.add(row["bit_size"])
        sample_key = (row["bit_size"], row["sample_id"], row["N"])
        sample = samples.get(sample_key)
        row_mismatches: List[str] = []
        if sample is None:
            row_mismatches.append("sample_not_found")
            sample = {"p": 0, "q": 0, "N": row["N"]}
        elif sample["p"] * sample["q"] != row["N"]:
            row_mismatches.append("sample_product_mismatch")

        m = row["odd_modulus_m"]
        k = row["k"]
        two_power = 1 << k
        lo = row["balanced_interval"]["lo"]
        hi = row["balanced_interval"]["hi"]
        leak = source_leak(sample, source_type, m)
        if leak != row["odd_residue_leak"]:
            row_mismatches.append("odd_residue_leak_mismatch")
        if sample["p"] % two_power != row["low_bit_leak"]:
            row_mismatches.append("low_bit_leak_mismatch")
        if math.gcd(two_power, m) != 1:
            row_mismatches.append("crt_moduli_not_coprime")

        m_residues = allowed_unit_residues(row["N"], source_type, m, row["odd_residue_leak"])
        crt_residues = combined_residues(row["low_bit_leak"], two_power, m_residues, m)
        modulus = two_power * m
        exact_count = candidate_space(lo, hi, crt_residues, modulus)

        source_allowed_residue_totals[source_type] = (
            source_allowed_residue_totals.get(source_type, 0) + len(m_residues)
        )
        source_candidate_space_totals[source_type] = (
            source_candidate_space_totals.get(source_type, 0) + exact_count
        )
        if len(m_residues) != row["candidate_residue_count_mod_m"]:
            row_mismatches.append("candidate_residue_count_mod_m_mismatch")
        if len(crt_residues) != row["candidate_residue_count_mod_lcm"]:
            row_mismatches.append("candidate_residue_count_mod_lcm_mismatch")
        if modulus != row["candidate_residue_modulus"]:
            row_mismatches.append("candidate_residue_modulus_mismatch")
        if exact_count != row["candidate_space_exact_count"]:
            row_mismatches.append("candidate_space_exact_count_mismatch")
        if row["enumeration_exhaustive"]:
            if row["candidate_space_size"] != exact_count:
                row_mismatches.append("candidate_space_size_mismatch")
            if row["candidate_space_cap_lower_bound"] is not None:
                row_mismatches.append("unexpected_cap_lower_bound")
        else:
            if row["candidate_space_size"] is not None:
                row_mismatches.append("unexpected_capped_candidate_space_size")
            expected_lower_bound = f">={row['enumeration_cap'] + 1}"
            if row["candidate_space_cap_lower_bound"] != expected_lower_bound:
                row_mismatches.append("cap_lower_bound_mismatch")

        if row_mismatches:
            mismatches.append(
                {
                    "row_index": index,
                    "bit_size": row["bit_size"],
                    "sample_id": row["sample_id"],
                    "source_type": source_type,
                    "k": k,
                    "odd_modulus_m": m,
                    "mismatches": row_mismatches,
                }
            )

    return {
        "work_order_id": WORK_ORDER_ID,
        "input": str(W01_RESULT),
        "input_sha256": sha256_path(W01_RESULT),
        "row_count": len(w01["rows"]),
        "mismatch_count": len(mismatches),
        "mismatches": mismatches[:20],
        "source_type_coverage": dict(sorted(source_coverage.items())),
        "odd_moduli_coverage": sorted(odd_moduli),
        "bit_size_coverage": sorted(bit_sizes),
        "source_allowed_residue_totals": dict(sorted(source_allowed_residue_totals.items())),
        "source_candidate_space_totals": dict(sorted(source_candidate_space_totals.items())),
        "semantics": {
            "gap_mod_m": "unit r modulo m satisfies r^2 + leak*r - N = 0 mod m",
            "sum_mod_m": "unit r modulo m satisfies r^2 - leak*r + N = 0 mod m",
            "p_mod_m_control": "r equals the supplied p mod m residue; this is direct precision in p",
            "crt": "each allowed odd residue combines with p mod 2^k into a class modulo 2^k*m",
        },
        "command_line": (
            "python3 problem_12_independent_mixed_radix_leakage_thresholds/workstreams/"
            "P012-W02-mixed-radix-residue-semantics-barrier/"
            "mixed_radix_semantics_check.py"
        ),
    }


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", type=Path, default=W01_RESULT)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    with args.input.open("r", encoding="utf-8") as f:
        w01 = json.load(f)
    global W01_RESULT
    W01_RESULT = args.input
    result = check_rows(w01)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", encoding="utf-8") as f:
        json.dump(result, f, indent=2, sort_keys=True)
        f.write("\n")
    print(
        json.dumps(
            {
                "output": str(args.output),
                "sha256": sha256_path(args.output),
                "row_count": result["row_count"],
                "mismatch_count": result["mismatch_count"],
                "source_type_coverage": result["source_type_coverage"],
                "command_line": result["command_line"],
            },
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
