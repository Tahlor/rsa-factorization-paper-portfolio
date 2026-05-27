#!/usr/bin/env python3
"""Deterministic benchmark for symmetric RSA leakage truncations.

The harness is intentionally small and exact: it generates balanced
RSA-style semiprimes, truncates exact symmetric leaks, and measures direct
enumeration of exact leak candidates via discriminant checks.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import random
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Tuple


WORKSTREAM_ID = "P010-W01-symmetric-leakage-threshold-catalogue"
SEED = 20260521181313
BIT_SIZES = [32, 48, 64, 80, 96]
KNOWN_FRACTIONS = [0.0, 0.25, 0.5, 0.75, 1.0]
LEAK_TYPES = ["sum", "phi", "absdiff"]
TRUNCATION_SIDES = ["high", "low"]
DEFAULT_CAP = 1 << 16


@dataclass(frozen=True)
class Sample:
    bit_size: int
    sample_id: str
    p: int
    q: int

    @property
    def N(self) -> int:
        return self.p * self.q

    @property
    def s(self) -> int:
        return self.p + self.q

    @property
    def phi(self) -> int:
        return self.N - self.s + 1

    @property
    def absdiff(self) -> int:
        return abs(self.p - self.q)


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

    # Deterministic for n < 2^64, covering the 48-bit primes used here.
    for a in [2, 3, 5, 7, 11, 13, 17]:
        if a >= n:
            continue
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = (x * x) % n
            if x == n - 1:
                break
        else:
            return False
    return True


def random_prime(rng: random.Random, bits: int) -> int:
    lower = 1 << (bits - 1)
    upper = 1 << bits
    while True:
        n = rng.randrange(lower, upper) | 1
        if is_probable_prime(n):
            return n


def generate_samples(samples_per_bits: int, bit_sizes: Iterable[int]) -> List[Sample]:
    rng = random.Random(SEED)
    samples: List[Sample] = []
    for bit_size in bit_sizes:
        prime_bits = bit_size // 2
        seen: set[int] = set()
        idx = 0
        attempts = 0
        while idx < samples_per_bits:
            attempts += 1
            if attempts > 100000:
                raise RuntimeError(f"could not generate enough {bit_size}-bit samples")
            p = random_prime(rng, prime_bits)
            q = random_prime(rng, prime_bits)
            if p == q:
                continue
            N = p * q
            if N.bit_length() != bit_size or N in seen:
                continue
            seen.add(N)
            pp, qq = sorted((p, q))
            samples.append(Sample(bit_size, f"{bit_size}-{idx}", pp, qq))
            idx += 1
    return samples


def is_square(n: int) -> Tuple[bool, int]:
    if n < 0:
        return False, 0
    r = math.isqrt(n)
    return r * r == n, r


def factor_from_leak(N: int, leak_type: str, candidate: int) -> Optional[Tuple[int, int]]:
    if leak_type == "sum":
        s = candidate
        ok, root = is_square(s * s - 4 * N)
    elif leak_type == "phi":
        s = N - candidate + 1
        ok, root = is_square(s * s - 4 * N)
    elif leak_type == "absdiff":
        ok, s = is_square(candidate * candidate + 4 * N)
        if not ok:
            return None
        ok, root = is_square(s * s - 4 * N)
    else:
        raise ValueError(f"unknown leak type {leak_type}")

    if not ok:
        return None
    if (s - root) % 2 or (s + root) % 2:
        return None
    p = (s - root) // 2
    q = (s + root) // 2
    if p > 1 and p * q == N:
        return tuple(sorted((p, q)))
    return None


def exact_leak(sample: Sample, leak_type: str) -> int:
    if leak_type == "sum":
        return sample.s
    if leak_type == "phi":
        return sample.phi
    if leak_type == "absdiff":
        return sample.absdiff
    raise ValueError(f"unknown leak type {leak_type}")


def known_bits_grid(total_bits: int) -> List[int]:
    return sorted({int(round(total_bits * frac)) for frac in KNOWN_FRACTIONS})


def truncation_descriptor(leak: int, total_bits: int, side: str, known_bits: int) -> Dict[str, Any]:
    if known_bits == 0:
        return {
            "known_value": 0,
            "missing_bits": total_bits,
            "modulus": 1,
            "residue": 0,
            "lower": 0,
            "candidate_space_size": 1 << total_bits,
        }

    missing_bits = total_bits - known_bits
    if side == "high":
        prefix = leak >> missing_bits
        lower = prefix << missing_bits
        return {
            "known_value": prefix,
            "missing_bits": missing_bits,
            "modulus": None,
            "residue": None,
            "lower": lower,
            "candidate_space_size": 1 << missing_bits,
        }

    if side == "low":
        modulus = 1 << known_bits
        residue = leak % modulus
        max_value_exclusive = 1 << total_bits
        if residue >= max_value_exclusive:
            candidate_space = 0
        else:
            candidate_space = ((max_value_exclusive - 1 - residue) // modulus) + 1
        return {
            "known_value": residue,
            "missing_bits": missing_bits,
            "modulus": modulus,
            "residue": residue,
            "lower": None,
            "candidate_space_size": candidate_space,
        }

    raise ValueError(f"unknown truncation side {side}")


def candidate_iter(desc: Dict[str, Any], side: str) -> Iterable[int]:
    count = desc["candidate_space_size"]
    if side == "high":
        start = desc["lower"]
        for i in range(count):
            yield start + i
    else:
        residue = desc["residue"]
        modulus = desc["modulus"]
        for i in range(count):
            yield residue + i * modulus


def enumerate_recovery(
    sample: Sample,
    leak_type: str,
    side: str,
    desc: Dict[str, Any],
    cap: int,
) -> Dict[str, Any]:
    start = time.perf_counter()
    expected = (sample.p, sample.q)
    candidate_space = desc["candidate_space_size"]
    tested = 0
    recovered = False
    recovered_candidate: Optional[int] = None
    exhausted = candidate_space <= cap
    test_limit = candidate_space if exhausted else cap

    for candidate in candidate_iter(desc, side):
        if tested >= test_limit:
            break
        tested += 1
        factors = factor_from_leak(sample.N, leak_type, candidate)
        if factors == expected:
            recovered = True
            recovered_candidate = candidate
            break

    elapsed = time.perf_counter() - start
    if recovered:
        status = "recovered"
    elif exhausted:
        status = "exhausted_not_recovered"
    else:
        status = "capped_not_recovered"

    return {
        "candidate_space_size": candidate_space,
        "candidate_space_capped_lower_bound": None if exhausted else cap + 1,
        "enumeration_cap": cap,
        "candidates_tested": tested,
        "runtime_seconds": elapsed,
        "exhaustive": exhausted,
        "recovered": recovered,
        "recovered_candidate": recovered_candidate,
        "recovery_status": status,
    }


def direct_exact_baseline(sample: Sample, leak_type: str) -> Dict[str, Any]:
    leak = exact_leak(sample, leak_type)
    start = time.perf_counter()
    factors = factor_from_leak(sample.N, leak_type, leak)
    elapsed = time.perf_counter() - start
    return {
        "candidate_space_size": 1,
        "candidates_tested": 1,
        "runtime_seconds": elapsed,
        "recovered": factors == (sample.p, sample.q),
    }


def coppersmith_proxy(leak_type: str, side: str, missing_bits: int, candidate_space: int) -> Dict[str, Any]:
    variable = "x_missing_low_bits" if side == "high" else "t_unknown_congruence_index"
    if leak_type == "sum":
        identity = "(known + x)^2 - 4N = y^2"
    elif leak_type == "phi":
        identity = "(N - (known + x) + 1)^2 - 4N = y^2"
    else:
        identity = "(known + x)^2 + 4N = y^2"
    return {
        "variables": [variable, "y_discriminant_root"],
        "identity": identity,
        "root_bound": candidate_space,
        "missing_bit_count": missing_bits,
        "followup_shift_synthesis_justified": False,
        "justification": (
            "Accounting only: this row exposes the same missing exact-leak "
            "search space measured by direct enumeration and no smaller "
            "verified root bound."
        ),
    }


def build_rows(samples: List[Sample], cap: int) -> Tuple[List[Dict[str, Any]], List[Dict[str, Any]]]:
    rows: List[Dict[str, Any]] = []
    for sample in samples:
        for leak_type in LEAK_TYPES:
            leak = exact_leak(sample, leak_type)
            total_bits = max(1, leak.bit_length())
            for side in TRUNCATION_SIDES:
                for known_bits in known_bits_grid(total_bits):
                    desc = truncation_descriptor(leak, total_bits, side, known_bits)
                    enum = enumerate_recovery(sample, leak_type, side, desc, cap)
                    row = {
                        "bit_size": sample.bit_size,
                        "sample_id": sample.sample_id,
                        "N": sample.N,
                        "p": sample.p,
                        "q": sample.q,
                        "leak_type": leak_type,
                        "truncation_side": side,
                        "known_bits": known_bits,
                        "total_leak_bits": total_bits,
                        "missing_bits": desc["missing_bits"],
                        "truncated_value": desc["known_value"],
                        "truncation_modulus": desc["modulus"],
                        "candidate_lower": desc["lower"],
                        "exact_leak_value": leak,
                        "exact_leak_factor_equivalent": True,
                        "direct_exact_discriminant_baseline": direct_exact_baseline(sample, leak_type),
                        "coppersmith_accounting_proxy": coppersmith_proxy(
                            leak_type, side, desc["missing_bits"], desc["candidate_space_size"]
                        ),
                        "collision_witness_status": "pending",
                        "collision_witness_ids": [],
                    }
                    row.update(enum)
                    rows.append(row)

    collision_catalogue = attach_collisions(rows)
    return rows, collision_catalogue


def attach_collisions(rows: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    groups: Dict[Tuple[Any, ...], List[Dict[str, Any]]] = {}
    for row in rows:
        key = (
            row["bit_size"],
            row["leak_type"],
            row["truncation_side"],
            row["known_bits"],
            row["total_leak_bits"],
            row["truncated_value"],
        )
        groups.setdefault(key, []).append(row)

    catalogue: List[Dict[str, Any]] = []
    for key, grouped in sorted(groups.items(), key=lambda item: repr(item[0])):
        distinct_N = {row["N"] for row in grouped}
        if len(distinct_N) < 2:
            for row in grouped:
                row["collision_witness_status"] = "none_in_generated_same_size_samples"
            continue
        witness_rows = grouped[:4]
        witness_ids = [row["sample_id"] for row in witness_rows]
        for row in grouped:
            row["collision_witness_status"] = "same_size_distinct_sample_collision"
            row["collision_witness_ids"] = [sid for sid in witness_ids if sid != row["sample_id"]]
        bit_size, leak_type, side, known_bits, total_bits, truncated_value = key
        catalogue.append(
            {
                "bit_size": bit_size,
                "leak_type": leak_type,
                "truncation_side": side,
                "known_bits": known_bits,
                "total_leak_bits": total_bits,
                "truncated_value": truncated_value,
                "scope": "distinct same-size generated samples; not fixed-N factorization ambiguity",
                "witnesses": [
                    {
                        "sample_id": row["sample_id"],
                        "N": row["N"],
                        "p": row["p"],
                        "q": row["q"],
                        "exact_leak_value": row["exact_leak_value"],
                    }
                    for row in witness_rows
                ],
            }
        )
    return catalogue


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def compact_row_summary(rows: List[Dict[str, Any]]) -> Dict[str, Any]:
    summary: Dict[str, Any] = {}
    for row in rows:
        key = f"{row['bit_size']}:{row['leak_type']}:{row['truncation_side']}"
        item = summary.setdefault(
            key,
            {
                "total_rows": 0,
                "recovered_rows": 0,
                "capped_rows": 0,
                "max_exhaustive_missing_bits_recovered": None,
            },
        )
        item["total_rows"] += 1
        if row["recovered"]:
            item["recovered_rows"] += 1
            if row["exhaustive"]:
                current = item["max_exhaustive_missing_bits_recovered"]
                if current is None or row["missing_bits"] > current:
                    item["max_exhaustive_missing_bits_recovered"] = row["missing_bits"]
        if row["recovery_status"] == "capped_not_recovered":
            item["capped_rows"] += 1
    return summary


def run_benchmark(args: argparse.Namespace) -> Dict[str, Any]:
    bit_sizes = args.bit_sizes or BIT_SIZES
    samples = generate_samples(args.samples_per_bits, bit_sizes)
    rows, collisions = build_rows(samples, args.enumeration_cap)
    sample_dicts = [
        {
            "bit_size": sample.bit_size,
            "sample_id": sample.sample_id,
            "N": sample.N,
            "p": sample.p,
            "q": sample.q,
            "p_bits": sample.p.bit_length(),
            "q_bits": sample.q.bit_length(),
            "N_bits": sample.N.bit_length(),
        }
        for sample in samples
    ]
    return {
        "workstream_id": WORKSTREAM_ID,
        "seed": SEED,
        "samples_per_bits": args.samples_per_bits,
        "bit_sizes": bit_sizes,
        "known_bit_fractions": KNOWN_FRACTIONS,
        "enumeration_cap": args.enumeration_cap,
        "semantics": {
            "fixed_N": (
                "Exact p+q, phi(N), and |p-q| are factor-equivalent for a "
                "fixed semiprime N when the exact value is tested."
            ),
            "truncated_leakage": (
                "Truncation is measured as direct search cost over exact "
                "leak candidates; collision witnesses are across distinct "
                "same-size samples only."
            ),
        },
        "samples": sample_dicts,
        "rows": rows,
        "collision_catalogue": collisions,
        "summary": compact_row_summary(rows),
        "recommendation": {
            "decision": "pivot-to-proof-skeleton",
            "reason": (
                "All Coppersmith proxies are accounting-only and no row "
                "records a verified smaller root bound than direct exact-leak "
                "enumeration. The useful next artifact is a narrow proof "
                "skeleton for exact-leak factor equivalence and truncated "
                "candidate-space semantics, or manager closure as a direct "
                "enumeration barrier."
            ),
        },
        "claim_boundary": (
            "Results are limited to generated 32-96 bit balanced semiprime "
            "samples under named symmetric leakage truncation models."
        ),
    }


def write_outputs(result: Dict[str, Any], output: Path, manifest: Path, command_line: str) -> None:
    output.parent.mkdir(parents=True, exist_ok=True)
    manifest.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    script_path = Path(__file__).resolve()
    try:
        manifest_script_path = script_path.relative_to(Path.cwd().resolve())
    except ValueError:
        manifest_script_path = script_path
    artifacts = [
        {
            "path": str(manifest_script_path),
            "sha256": sha256_file(script_path),
            "description": "Deterministic symmetric leakage threshold benchmark harness",
            "command": (
                "python3 -m py_compile "
                "problem_10_symmetric_leakage_thresholds/workstreams/"
                f"{WORKSTREAM_ID}/symmetric_leakage_threshold_catalogue.py"
            ),
            "sample_parameters": {
                "seed": result["seed"],
                "samples_per_bits_default": 3,
                "bit_sizes": result["bit_sizes"],
                "known_bit_fractions": result["known_bit_fractions"],
                "default_enumeration_cap": DEFAULT_CAP,
            },
        },
        {
            "path": str(output),
            "sha256": sha256_file(output),
            "description": "Symmetric leakage threshold benchmark JSON result",
            "command": command_line,
            "sample_parameters": {
                "seed": result["seed"],
                "samples_per_bits": result["samples_per_bits"],
                "bit_sizes": result["bit_sizes"],
                "known_bit_fractions": result["known_bit_fractions"],
                "enumeration_cap": result["enumeration_cap"],
            },
        }
    ]
    result_note = output.parent / "RESULT.md"
    if result_note.exists():
        artifacts.append(
            {
                "path": str(result_note),
                "sha256": sha256_file(result_note),
                "description": "Worker result note with commands, claim boundaries, and recommendation",
                "command": "manual workstream writeup after benchmark verification",
                "sample_parameters": {
                    "samples": len(result["samples"]),
                    "rows": len(result["rows"]),
                    "bit_sizes": result["bit_sizes"],
                    "enumeration_cap": result["enumeration_cap"],
                },
            }
        )
    existing: Dict[str, Any] = {}
    if manifest.exists():
        existing = json.loads(manifest.read_text())
    existing.update(
        {
            "problem": "problem_10",
            "workstream_id": WORKSTREAM_ID,
            "updated_by": "problem_10_worker_1",
            "artifacts": artifacts,
        }
    )
    existing.setdefault("created_at", "2026-05-21T18:11:52Z")
    manifest.write_text(json.dumps(existing, indent=2, sort_keys=True) + "\n")


def self_test() -> None:
    samples = generate_samples(1, [32])
    sample = samples[0]
    for leak_type in LEAK_TYPES:
        leak = exact_leak(sample, leak_type)
        factors = factor_from_leak(sample.N, leak_type, leak)
        assert factors == (sample.p, sample.q), (leak_type, sample, leak, factors)
        total_bits = max(1, leak.bit_length())
        for side in TRUNCATION_SIDES:
            desc = truncation_descriptor(leak, total_bits, side, total_bits)
            enum = enumerate_recovery(sample, leak_type, side, desc, cap=8)
            assert enum["recovered"], (leak_type, side, enum)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true", help="run deterministic arithmetic checks")
    parser.add_argument("--samples-per-bits", type=int, default=3)
    parser.add_argument("--bit-sizes", type=int, nargs="*", default=None)
    parser.add_argument("--enumeration-cap", type=int, default=DEFAULT_CAP)
    parser.add_argument(
        "--output",
        type=Path,
        default=Path(
            "problem_10_symmetric_leakage_thresholds/workstreams/"
            f"{WORKSTREAM_ID}/symmetric_leakage_threshold_results.json"
        ),
    )
    parser.add_argument(
        "--manifest",
        type=Path,
        default=Path("problem_10_symmetric_leakage_thresholds/artifacts/manifest.json"),
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    if args.self_test:
        self_test()
        print("self-test passed")
        return
    result = run_benchmark(args)
    command_line = (
        "python3 "
        "problem_10_symmetric_leakage_thresholds/workstreams/"
        f"{WORKSTREAM_ID}/symmetric_leakage_threshold_catalogue.py "
        f"--samples-per-bits {args.samples_per_bits} --enumeration-cap {args.enumeration_cap}"
    )
    write_outputs(result, args.output, args.manifest, command_line)
    print(f"wrote {args.output}")
    print(f"wrote {args.manifest}")


if __name__ == "__main__":
    main()
