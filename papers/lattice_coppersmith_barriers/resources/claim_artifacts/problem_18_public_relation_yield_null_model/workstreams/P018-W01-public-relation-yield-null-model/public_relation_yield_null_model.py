#!/usr/bin/env python3
"""Finite public-N-only relation-yield null model for RSA-style semiprimes."""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, Iterable, List, Optional, Tuple


WORKSTREAM_ID = "P018-W01-public-relation-yield-null-model"
PROBLEM_DIR = Path(__file__).resolve().parents[2]
WORKSTREAM_DIR = Path(__file__).resolve().parent
RESULT_PATH = WORKSTREAM_DIR / "public_relation_yield_null_model_results.json"
MANIFEST_PATH = PROBLEM_DIR / "artifacts" / "manifest.json"

DEFAULT_BITS = [32, 40, 48, 56]
DEFAULT_SAMPLES_PER_BITS = 2
DEFAULT_CANDIDATE_BUDGET = 20_000
DEFAULT_FACTOR_BASE_BOUND = 257
DEFAULT_SEED = 1801

P003_BASELINE_REL_PER_100K = {
    32: 9.670,
    40: 1.128,
    48: 0.174,
    56: 0.000,
}

P004_BASELINE = {
    "summary": (
        "P004-W01 did not clear the 3x P003-W02 target at 40 or 48 bits, "
        "had zero 56-bit relations, and recovered nontrivial factors only at 32 bits."
    ),
    "rel_per_100k": {
        40: 0.675,
        48: 0.169,
        56: 0.000,
    },
}


@dataclass(frozen=True)
class SemiprimeSample:
    bits: int
    sample_id: int
    n: int
    p: int
    q: int


@dataclass(frozen=True)
class SmoothRelation:
    x: int
    residual: int
    exponents: Tuple[int, ...]
    vector: int


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def stable_int(*parts: object) -> int:
    data = "|".join(str(part) for part in parts).encode("utf-8")
    return int.from_bytes(hashlib.blake2b(data, digest_size=16).digest(), "big")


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
    for a in [2, 3, 5, 7, 11, 13, 17]:
        if a >= n:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = pow(x, 2, n)
            if x == n - 1:
                break
        else:
            return False
    return True


def deterministic_prime(bits: int, seed: int, label: str) -> int:
    if bits < 4:
        raise ValueError("prime bit size must be at least 4")
    modulus = 1 << bits
    lower_mask = (1 << (bits - 1)) - 1
    start = stable_int("prime", seed, label, bits) & lower_mask
    candidate = (1 << (bits - 1)) | start | 1
    for step in range(0, 1 << min(bits - 1, 24), 2):
        n = ((candidate + step) % modulus) | (1 << (bits - 1)) | 1
        if n.bit_length() == bits and is_probable_prime(n):
            return n
    raise RuntimeError(f"failed to generate deterministic {bits}-bit prime for {label}")


def generate_semiprime_sample(bits: int, sample_id: int, seed: int) -> SemiprimeSample:
    p_bits = bits // 2
    q_bits = bits - p_bits
    for attempt in range(10_000):
        p = deterministic_prime(p_bits, seed, f"{bits}:{sample_id}:p:{attempt}")
        q = deterministic_prime(q_bits, seed, f"{bits}:{sample_id}:q:{attempt}")
        if p == q:
            continue
        n = p * q
        if n.bit_length() == bits:
            return SemiprimeSample(bits=bits, sample_id=sample_id, n=n, p=p, q=q)
    raise RuntimeError(f"failed to generate {bits}-bit balanced semiprime sample {sample_id}")


def primes_up_to(bound: int) -> List[int]:
    primes: List[int] = []
    for n in range(2, bound + 1):
        if all(n % p for p in primes if p * p <= n):
            primes.append(n)
    return primes


def ceil_sqrt(n: int) -> int:
    r = math.isqrt(n)
    return r if r * r == n else r + 1


def least_absolute_residue(value: int, modulus: int) -> int:
    r = value % modulus
    if r > modulus // 2:
        r -= modulus
    return r


def factor_over_base(abs_value: int, factor_base: List[int]) -> Optional[Tuple[int, ...]]:
    if abs_value == 0:
        return None
    remaining = abs_value
    exponents: List[int] = []
    for p in factor_base:
        count = 0
        while remaining % p == 0:
            remaining //= p
            count += 1
        exponents.append(count)
        if remaining == 1:
            break
    if remaining != 1:
        return None
    if len(exponents) < len(factor_base):
        exponents.extend([0] * (len(factor_base) - len(exponents)))
    return tuple(exponents)


def parity_vector(residual: int, exponents: Tuple[int, ...]) -> int:
    vector = 1 if residual < 0 else 0
    for idx, exponent in enumerate(exponents, start=1):
        if exponent & 1:
            vector |= 1 << idx
    return vector


def candidate_x(n: int, distribution: str, seed: int, index: int) -> int:
    if distribution == "uniform_residue_blake2b":
        return stable_int("uniform", seed, n, index) % n
    if distribution == "fermat_midpoint_offsets":
        offset = (index + 1) // 2
        signed = offset if index % 2 == 0 else -offset
        return (ceil_sqrt(n) + signed) % n
    if distribution == "public_lcg_residue":
        state = stable_int("lcg-state", seed, n) % n
        a = (6364136223846793005 % n) or 1
        c = (1442695040888963407 + stable_int("lcg-c", seed, n)) % n
        for _ in range(index + 1):
            state = (a * state + c) % n
        return state
    raise ValueError(f"unknown distribution {distribution}")


def iter_candidates(n: int, distribution: str, seed: int, budget: int) -> Iterable[int]:
    if distribution != "public_lcg_residue":
        for i in range(budget):
            yield candidate_x(n, distribution, seed, i)
        return

    state = stable_int("lcg-state", seed, n) % n
    a = (6364136223846793005 % n) or 1
    c = (1442695040888963407 + stable_int("lcg-c", seed, n)) % n
    for _ in range(budget):
        state = (a * state + c) % n
        yield state


class DependencyTracker:
    def __init__(self) -> None:
        self.basis: Dict[int, Tuple[int, int]] = {}
        self.relations: List[SmoothRelation] = []

    def add(self, relation: SmoothRelation) -> Optional[int]:
        idx = len(self.relations)
        self.relations.append(relation)
        vector = relation.vector
        combo = 1 << idx
        while vector:
            pivot = vector.bit_length() - 1
            if pivot in self.basis:
                basis_vector, basis_combo = self.basis[pivot]
                vector ^= basis_vector
                combo ^= basis_combo
            else:
                self.basis[pivot] = (vector, combo)
                return None
        return combo


def relation_from_candidate(
    n: int, x: int, factor_base: List[int]
) -> Optional[SmoothRelation]:
    residual = least_absolute_residue(pow(x, 2, n), n)
    if residual == 0:
        return None
    exponents = factor_over_base(abs(residual), factor_base)
    if exponents is None:
        return None
    return SmoothRelation(
        x=x,
        residual=residual,
        exponents=exponents,
        vector=parity_vector(residual, exponents),
    )


def dependency_indices(combo: int) -> Iterable[int]:
    idx = 0
    while combo:
        if combo & 1:
            yield idx
        idx += 1
        combo >>= 1


def check_dependency_certificate(
    n: int,
    factor_base: List[int],
    relations: List[SmoothRelation],
    combo: int,
) -> Optional[Dict[str, int]]:
    x_product = 1
    exponent_sums = [0] * len(factor_base)
    sign = 0
    relation_count = 0
    for idx in dependency_indices(combo):
        relation = relations[idx]
        relation_count += 1
        x_product = (x_product * (relation.x % n)) % n
        if relation.residual < 0:
            sign ^= 1
        for j, exponent in enumerate(relation.exponents):
            exponent_sums[j] += exponent

    if sign != 0 or any(exponent % 2 for exponent in exponent_sums):
        return None

    y_product = 1
    for p, exponent in zip(factor_base, exponent_sums):
        y_product = (y_product * pow(p, exponent // 2, n)) % n

    if (x_product * x_product - y_product * y_product) % n != 0:
        return None

    gcd_minus = math.gcd((x_product - y_product) % n, n)
    gcd_plus = math.gcd((x_product + y_product) % n, n)
    for factor in [gcd_minus, gcd_plus]:
        if 1 < factor < n and factor * (n // factor) == n:
            return {
                "factor": factor,
                "cofactor": n // factor,
                "relation_count": relation_count,
                "x_mod_n": x_product,
                "y_mod_n": y_product,
                "gcd_minus": gcd_minus,
                "gcd_plus": gcd_plus,
            }
    return None


def run_row(
    sample: SemiprimeSample,
    distribution: str,
    seed: int,
    candidate_budget: int,
    factor_base: List[int],
) -> Dict[str, object]:
    start = time.perf_counter()
    tracker = DependencyTracker()
    dependency_count = 0
    certificates: List[Dict[str, int]] = []

    for x in iter_candidates(sample.n, distribution, seed, candidate_budget):
        relation = relation_from_candidate(sample.n, x, factor_base)
        if relation is None:
            continue
        combo = tracker.add(relation)
        if combo is not None:
            dependency_count += 1
            cert = check_dependency_certificate(
                sample.n, factor_base, tracker.relations, combo
            )
            if cert is not None:
                cert["audited_divides_n"] = int(
                    cert["factor"] in (sample.p, sample.q)
                    and cert["factor"] * cert["cofactor"] == sample.n
                )
                certificates.append(cert)

    runtime = time.perf_counter() - start
    relation_count = len(tracker.relations)
    return {
        "bit_size": sample.bits,
        "sample_id": sample.sample_id,
        "N": sample.n,
        "distribution": distribution,
        "seed": seed,
        "candidate_budget": candidate_budget,
        "factor_base_bound": factor_base[-1],
        "factor_base_size": len(factor_base),
        "candidates_tested": candidate_budget,
        "relation_count": relation_count,
        "relation_yield_per_100k": round(100_000.0 * relation_count / candidate_budget, 6),
        "dependency_count": dependency_count,
        "nontrivial_gcd_count": len(certificates),
        "runtime_seconds": round(runtime, 6),
        "capped_or_skipped_reason": None,
        "certificates": certificates[:5],
        "certificate_count_capped": max(0, len(certificates) - 5),
    }


def aggregate_rows(rows: List[Dict[str, object]]) -> Dict[str, object]:
    by_bits: Dict[int, Dict[str, float]] = {}
    by_bits_distribution: Dict[str, Dict[str, float]] = {}
    for row in rows:
        bits = int(row["bit_size"])
        key = f"{bits}:{row['distribution']}"
        for bucket_key, bucket in [(bits, by_bits), (key, by_bits_distribution)]:
            if bucket_key not in bucket:
                bucket[bucket_key] = {
                    "rows": 0,
                    "candidates": 0,
                    "relations": 0,
                    "dependencies": 0,
                    "nontrivial_gcds": 0,
                    "runtime_seconds": 0.0,
                }
            target = bucket[bucket_key]
            target["rows"] += 1
            target["candidates"] += int(row["candidates_tested"])
            target["relations"] += int(row["relation_count"])
            target["dependencies"] += int(row["dependency_count"])
            target["nontrivial_gcds"] += int(row["nontrivial_gcd_count"])
            target["runtime_seconds"] += float(row["runtime_seconds"])

    def finalize(bucket: Dict[object, Dict[str, float]]) -> Dict[str, Dict[str, float]]:
        out: Dict[str, Dict[str, float]] = {}
        for key, value in bucket.items():
            value = dict(value)
            value["relation_yield_per_100k"] = round(
                100_000.0 * value["relations"] / value["candidates"], 6
                if value["candidates"]
                else 0.0
            )
            value["runtime_seconds"] = round(value["runtime_seconds"], 6)
            out[str(key)] = value
        return out

    return {
        "by_bit_size": finalize(by_bits),
        "by_bit_size_distribution": finalize(by_bits_distribution),
    }


def baseline_comparison(aggregates: Dict[str, object]) -> Dict[str, object]:
    by_bits = aggregates["by_bit_size"]
    rows: List[Dict[str, object]] = []
    for bits, p003_yield in P003_BASELINE_REL_PER_100K.items():
        observed = by_bits.get(str(bits), {})
        null_yield = float(observed.get("relation_yield_per_100k", 0.0))
        rows.append(
            {
                "bit_size": bits,
                "null_model_rel_per_100k": null_yield,
                "p003_w02_rel_per_100k": p003_yield,
                "p004_w01_rel_per_100k": P004_BASELINE["rel_per_100k"].get(bits),
                "future_generator_gate": (
                    "same bit size, same factor-base bound, same candidate budget, "
                    ">= 3x this null-model yield, and at least one independently "
                    "verified nontrivial gcd certificate before stronger promotion"
                ),
            }
        )
    return {
        "p003_source": "problem_3_prime_lattice_cvp_barriers/artifacts/prime_lattice_parameter_sweep_summary.md",
        "p004_source": "problem_4_residue_guided_multiplier_relations/STATUS.md",
        "p004_summary": P004_BASELINE["summary"],
        "rows": rows,
        "claim_boundary": (
            "This comparison is finite and parameter-bound; it is not an "
            "asymptotic smoothness theorem or a practical RSA factoring claim."
        ),
    }


def run_benchmark(args: argparse.Namespace) -> Dict[str, object]:
    factor_base = primes_up_to(args.factor_base_bound)
    distributions = [
        "uniform_residue_blake2b",
        "fermat_midpoint_offsets",
        "public_lcg_residue",
    ]
    rows: List[Dict[str, object]] = []
    samples: List[SemiprimeSample] = []
    for bits in args.bits:
        for sample_id in range(args.samples_per_bits):
            samples.append(generate_semiprime_sample(bits, sample_id, args.seed))

    for sample in samples:
        for distribution in distributions:
            row_seed = stable_int(args.seed, sample.bits, sample.sample_id, distribution)
            rows.append(
                run_row(
                    sample=sample,
                    distribution=distribution,
                    seed=row_seed,
                    candidate_budget=args.candidate_budget,
                    factor_base=factor_base,
                )
            )

    aggregates = aggregate_rows(rows)
    return {
        "workstream_id": WORKSTREAM_ID,
        "generated_at_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "parameters": {
            "bits": args.bits,
            "samples_per_bits": args.samples_per_bits,
            "candidate_budget": args.candidate_budget,
            "factor_base_bound": args.factor_base_bound,
            "factor_base": factor_base,
            "seed": args.seed,
            "distributions": distributions,
        },
        "sample_public_values": [
            {"bit_size": sample.bits, "sample_id": sample.sample_id, "N": sample.n}
            for sample in samples
        ],
        "rows": rows,
        "aggregates": aggregates,
        "baseline_comparison": baseline_comparison(aggregates),
    }


def update_manifest(result_path: Path, command_line: str, parameters: Dict[str, object]) -> None:
    MANIFEST_PATH.parent.mkdir(parents=True, exist_ok=True)
    if MANIFEST_PATH.exists():
        manifest = json.loads(MANIFEST_PATH.read_text())
    else:
        manifest = {"problem": "problem_18", "artifacts": []}
    artifacts = [
        WORKSTREAM_DIR / "public_relation_yield_null_model.py",
        result_path,
        WORKSTREAM_DIR / "NULL_MODEL_PROOF_NOTE.md",
        WORKSTREAM_DIR / "RESULT.md",
    ]
    existing = {
        item.get("path"): item
        for item in manifest.get("artifacts", [])
        if isinstance(item, dict)
    }
    for path in artifacts:
        if not path.exists():
            continue
        rel_path = path.relative_to(PROBLEM_DIR.parent).as_posix()
        existing[rel_path] = {
            "path": rel_path,
            "work_order_id": WORKSTREAM_ID,
            "sha256": sha256_file(path),
            "command": command_line if path == result_path else None,
            "parameters": parameters if path == result_path else None,
        }
    manifest["problem"] = "problem_18"
    manifest["updated_at"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    manifest["artifacts"] = list(existing.values())
    MANIFEST_PATH.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n")


def self_test() -> None:
    p = deterministic_prime(16, 99, "p")
    q = deterministic_prime(16, 99, "q")
    assert p != q and is_probable_prime(p) and is_probable_prime(q)
    sample = generate_semiprime_sample(32, 0, 99)
    assert sample.n == sample.p * sample.q and sample.n.bit_length() == 32

    n = 77
    factor_base = primes_up_to(7)
    xs = [
        candidate_x(n, "uniform_residue_blake2b", 1, 0),
        candidate_x(n, "fermat_midpoint_offsets", 1, 0),
        candidate_x(n, "public_lcg_residue", 1, 0),
    ]
    assert all(0 <= x < n for x in xs)
    assert least_absolute_residue(13 * 13, n) == 15
    assert factor_over_base(15, factor_base) == (0, 1, 1, 0)
    assert relation_from_candidate(n, 13, factor_base) is not None

    tracker = DependencyTracker()
    first = relation_from_candidate(n, 13, factor_base)
    second = relation_from_candidate(n, 20, factor_base)
    assert first is not None and second is not None
    assert tracker.add(first) is None
    combo = tracker.add(second)
    assert combo is not None
    cert = check_dependency_certificate(n, factor_base, tracker.relations, combo)
    assert cert is not None
    assert cert["factor"] in (7, 11)
    assert cert["factor"] * cert["cofactor"] == n


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--bits", nargs="+", type=int, default=DEFAULT_BITS)
    parser.add_argument("--samples-per-bits", type=int, default=DEFAULT_SAMPLES_PER_BITS)
    parser.add_argument("--candidate-budget", type=int, default=DEFAULT_CANDIDATE_BUDGET)
    parser.add_argument("--factor-base-bound", type=int, default=DEFAULT_FACTOR_BASE_BOUND)
    parser.add_argument("--seed", type=int, default=DEFAULT_SEED)
    parser.add_argument("--result", type=Path, default=RESULT_PATH)
    parser.add_argument("--update-manifest", action="store_true")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    if args.self_test:
        self_test()
        print("self-test passed")
        return

    result = run_benchmark(args)
    args.result.parent.mkdir(parents=True, exist_ok=True)
    args.result.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(f"wrote {args.result}")
    if args.update_manifest:
        command_line = "python3 " + " ".join(
            [os.path.relpath(__file__, Path.cwd())]
            + [
                "--samples-per-bits",
                str(args.samples_per_bits),
                "--candidate-budget",
                str(args.candidate_budget),
                "--factor-base-bound",
                str(args.factor_base_bound),
                "--seed",
                str(args.seed),
                "--update-manifest",
            ]
        )
        update_manifest(args.result, command_line, result["parameters"])
        print(f"updated {MANIFEST_PATH}")


if __name__ == "__main__":
    main()
