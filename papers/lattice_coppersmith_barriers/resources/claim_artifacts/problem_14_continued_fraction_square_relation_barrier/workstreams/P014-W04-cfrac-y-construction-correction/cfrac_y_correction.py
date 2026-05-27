#!/usr/bin/env python3
"""Replay W02 CFRAC rows with the corrected no-denominator y construction."""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import random
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Optional, Sequence, Tuple


WORK_ORDER_ID = "P014-W04-cfrac-y-construction-correction"
SOURCE_WORK_ORDER_ID = "P014-W02-optimized-cfrac-benchmark"
EXPECTED_SEED = 20260521
EXPECTED_BITS = [32, 40, 48, 56]
EXPECTED_SAMPLES_PER_BITS = 2
EXPECTED_FACTOR_BASE_BOUND = 97
EXPECTED_CONVERGENT_CAP = 100000
P003_REL_PER_100K = {32: 9.670, 40: 1.128, 48: 0.174, 56: 0.000}
P004_REL_PER_100K = {32: 6.922, 40: 0.675, 48: 0.169, 56: 0.000}


@dataclass(frozen=True)
class Sample:
    bits: int
    sample_id: str
    n: int
    p: int
    q: int


@dataclass(frozen=True)
class CorrectedAccumulator:
    x_mod_n: int
    signed_exponents: Tuple[int, ...]
    relation_count: int
    first_index: int
    last_index: int

    def merged(self, other: "CorrectedAccumulator", n: int) -> "CorrectedAccumulator":
        return CorrectedAccumulator(
            x_mod_n=(self.x_mod_n * other.x_mod_n) % n,
            signed_exponents=tuple(
                left + right for left, right in zip(self.signed_exponents, other.signed_exponents)
            ),
            relation_count=self.relation_count + other.relation_count,
            first_index=min(self.first_index, other.first_index),
            last_index=max(self.last_index, other.last_index),
        )


@dataclass(frozen=True)
class PivotRecord:
    mask: int
    accumulator: CorrectedAccumulator


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def is_prime_small(n: int) -> bool:
    if n < 2:
        return False
    for prime in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n == prime:
            return True
        if n % prime == 0:
            return False

    d = n - 1
    s = 0
    while d % 2 == 0:
        s += 1
        d //= 2
    for base in (2, 3, 5, 7, 11, 13, 17):
        if base >= n:
            continue
        x = pow(base, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = (x * x) % n
            if x == n - 1:
                break
        else:
            return False
    return True


def next_prime(value: int) -> int:
    if value <= 2:
        return 2
    candidate = value | 1
    while not is_prime_small(candidate):
        candidate += 2
    return candidate


def regenerate_samples(bits_list: Sequence[int], samples_per_bits: int, seed: int) -> List[Sample]:
    rng = random.Random(seed)
    samples: List[Sample] = []
    for bits in bits_list:
        half = bits // 2
        low = 1 << (half - 1)
        high = (1 << half) - 1
        seen = set()
        sample_index = 0
        attempts = 0
        while sample_index < samples_per_bits:
            attempts += 1
            if attempts > 100000:
                raise RuntimeError(f"could not regenerate {samples_per_bits} samples for {bits} bits")
            p = next_prime(rng.randrange(low, high) | 1)
            q = next_prime(rng.randrange(low, high) | 1)
            if p > high or q > high or p == q:
                continue
            n = p * q
            if n.bit_length() != bits or n in seen:
                continue
            seen.add(n)
            samples.append(Sample(bits=bits, sample_id=f"{bits}-{sample_index}", n=n, p=p, q=q))
            sample_index += 1
    return samples


def primes_to(limit: int) -> List[int]:
    primes: List[int] = []
    for value in range(2, limit + 1):
        for prime in primes:
            if prime * prime > value:
                primes.append(value)
                break
            if value % prime == 0:
                break
        else:
            primes.append(value)
    return primes


def divide_over_base(value: int, factor_base: Sequence[int]) -> Optional[Dict[int, int]]:
    remaining = abs(value)
    if remaining == 0:
        return None
    factors: Dict[int, int] = {}
    for prime in factor_base:
        count = 0
        while remaining % prime == 0:
            remaining //= prime
            count += 1
        if count:
            factors[prime] = count
        if remaining == 1:
            return factors
    return factors if remaining == 1 else None


def signed_exponent_vector(
    residual: int, factors: Dict[int, int], factor_base: Sequence[int]
) -> Tuple[int, ...]:
    return tuple([1 if residual < 0 else 0] + [factors.get(prime, 0) for prime in factor_base])


def vector_mask(vector: Sequence[int]) -> int:
    mask = 0
    for index, exponent in enumerate(vector):
        if exponent & 1:
            mask |= 1 << index
    return mask


def reduce_relation(
    mask: int,
    accumulator: CorrectedAccumulator,
    basis: Dict[int, PivotRecord],
    n: int,
) -> Optional[CorrectedAccumulator]:
    row = mask
    acc = accumulator
    while row:
        pivot = row.bit_length() - 1
        record = basis.get(pivot)
        if record is None:
            basis[pivot] = PivotRecord(row, acc)
            return None
        row ^= record.mask
        acc = acc.merged(record.accumulator, n)
    return acc


def corrected_y_mod_n(accumulator: CorrectedAccumulator, n: int, factor_base: Sequence[int]) -> int:
    if any(exponent & 1 for exponent in accumulator.signed_exponents):
        raise ValueError("dependency has odd signed residual exponent")
    y = 1
    for prime, exponent in zip(factor_base, accumulator.signed_exponents[1:]):
        if exponent:
            y = (y * pow(prime, exponent // 2, n)) % n
    return y


def corrected_recovery(
    row_id: str,
    accumulator: CorrectedAccumulator,
    n: int,
    factor_base: Sequence[int],
) -> Tuple[Optional[Dict[str, int]], str, int]:
    y = corrected_y_mod_n(accumulator, n, factor_base)
    x = accumulator.x_mod_n
    x_square = pow(x, 2, n)
    y_square = pow(y, 2, n)
    if x_square != y_square:
        return None, "corrected square congruence failed", y

    for side, factor in (
        ("minus", math.gcd((x - y) % n, n)),
        ("plus", math.gcd((x + y) % n, n)),
    ):
        if 1 < factor < n:
            if n % factor != 0:
                return None, "nontrivial gcd does not divide N", y
            return (
                {
                    "row_id": row_id,
                    "dependency_size": accumulator.relation_count,
                    "first_convergent_index": accumulator.first_index,
                    "last_convergent_index": accumulator.last_index,
                    "x_mod_N": x,
                    "corrected_y_mod_N": y,
                    "x_square_mod_N": x_square,
                    "y_square_mod_N": y_square,
                    "gcd_side": side,
                    "factor": factor,
                    "cofactor": n // factor,
                },
                "nontrivial",
                y,
            )
    return None, "trivial", y


def compare_field(
    mismatches: List[Dict[str, object]],
    row_id: str,
    field: str,
    expected: object,
    observed: object,
    impact: str,
    tolerance: float = 0.0,
) -> None:
    if isinstance(expected, float) or isinstance(observed, float):
        if abs(float(expected) - float(observed)) <= tolerance:
            return
    elif expected == observed:
        return
    mismatches.append(
        {
            "row_id": row_id,
            "field": field,
            "expected": expected,
            "observed": observed,
            "claim_impact": impact,
        }
    )


def replay_row(
    recorded: Dict[str, object],
    sample: Sample,
    factor_base: Sequence[int],
) -> Tuple[Dict[str, object], List[Dict[str, object]], List[Dict[str, int]], Dict[Tuple[int, int, int, int], Dict[str, object]]]:
    n = int(recorded["N"])
    cap = int(recorded["convergent_cap"])
    row_id = str(recorded["sample_id"])
    mismatches: List[Dict[str, object]] = []
    certificates: List[Dict[str, int]] = []
    dependency_lookup: Dict[Tuple[int, int, int, int], Dict[str, object]] = {}

    compare_field(mismatches, row_id, "N", sample.n, n, "sample regeneration mismatch")
    compare_field(mismatches, row_id, "bit_size", sample.bits, int(recorded["bit_size"]), "row metadata mismatch")
    compare_field(
        mismatches,
        row_id,
        "public_factor_base_size",
        len(factor_base),
        int(recorded["public_factor_base_size"]),
        "factor-base declaration mismatch",
    )
    compare_field(
        mismatches,
        row_id,
        "public_factor_base_bound",
        EXPECTED_FACTOR_BASE_BOUND,
        int(recorded["public_factor_base_bound"]),
        "factor-base declaration mismatch",
    )
    compare_field(mismatches, row_id, "convergents_tested", cap, int(recorded["convergents_tested"]), "row count mismatch")
    compare_field(mismatches, row_id, "cap_skip_reason", None, recorded.get("cap_skip_reason"), "row cap semantics mismatch")

    a0 = math.isqrt(n)
    if a0 * a0 == n:
        raise ValueError(f"{row_id}: N is a square")

    m = 0
    d = 1
    a = a0
    p_nm2, p_nm1 = 0, 1
    q_nm2, q_nm1 = 1, 0
    relations = 0
    dependencies = 0
    corrected_recoveries = 0
    failures: Dict[str, int] = {}
    basis: Dict[int, PivotRecord] = {}

    for k in range(cap):
        p_mod_n = (a * p_nm1 + p_nm2) % n
        q_mod_n = (a * q_nm1 + q_nm2) % n

        next_m = d * a - m
        numerator = n - next_m * next_m
        if numerator % d != 0:
            mismatches.append(
                {
                    "row_id": row_id,
                    "field": f"continued_fraction_divisibility_at_{k}",
                    "expected": 0,
                    "observed": numerator % d,
                    "claim_impact": "continued-fraction recurrence invalid",
                }
            )
            break
        next_d = numerator // d
        next_a = (a0 + next_m) // next_d
        residual = -next_d if k % 2 == 0 else next_d

        factors = divide_over_base(residual, factor_base)
        if factors is not None:
            relations += 1
            vector = signed_exponent_vector(residual, factors, factor_base)
            dependency = reduce_relation(
                vector_mask(vector),
                CorrectedAccumulator(p_mod_n, vector, 1, k, k),
                basis,
                n,
            )
            if dependency is not None:
                dependencies += 1
                certificate, status, y_mod_n = corrected_recovery(row_id, dependency, n, factor_base)
                key = (
                    dependency.relation_count,
                    dependency.first_index,
                    dependency.last_index,
                    dependency.x_mod_n,
                )
                dependency_lookup[key] = {
                    "corrected_y_mod_N": y_mod_n,
                    "x_square_mod_N": pow(dependency.x_mod_n, 2, n),
                    "y_square_mod_N": pow(y_mod_n, 2, n),
                    "status": status,
                    "minus_gcd": math.gcd((dependency.x_mod_n - y_mod_n) % n, n),
                    "plus_gcd": math.gcd((dependency.x_mod_n + y_mod_n) % n, n),
                }
                if certificate is not None:
                    corrected_recoveries += 1
                    certificates.append(certificate)
                elif status != "trivial":
                    failures[status] = failures.get(status, 0) + 1

        p_nm2, p_nm1 = p_nm1, p_mod_n
        q_nm2, q_nm1 = q_nm1, q_mod_n
        m, d, a = next_m, next_d, next_a

    smoothness_rate = relations / cap if cap else 0.0
    relation_yield = relations * 100000.0 / cap if cap else 0.0
    observed = {
        "bit_size": sample.bits,
        "sample_id": row_id,
        "N": n,
        "convergent_cap": cap,
        "convergents_tested": cap,
        "relations_found": relations,
        "smoothness_rate": smoothness_rate,
        "relations_per_100k_convergents": relation_yield,
        "dependency_count": dependencies,
        "w02_recorded_gcd_recoveries": int(recorded["gcd_verified_nontrivial_factor_recoveries"]),
        "corrected_gcd_verified_nontrivial_factor_recoveries": corrected_recoveries,
        "corrected_dependency_verification_failures": failures,
    }

    for field in ("relations_found", "dependency_count"):
        compare_field(mismatches, row_id, field, recorded.get(field), observed[field], "recorded row drift")
    compare_field(
        mismatches,
        row_id,
        "smoothness_rate",
        float(recorded["smoothness_rate"]),
        smoothness_rate,
        "recorded row drift",
        tolerance=1e-15,
    )
    compare_field(
        mismatches,
        row_id,
        "relations_per_100k_convergents",
        float(recorded["relations_per_100k_convergents"]),
        relation_yield,
        "recorded row drift",
        tolerance=1e-12,
    )

    return observed, mismatches, certificates, dependency_lookup


def aggregate_rows(rows: Sequence[Dict[str, object]], bits_list: Sequence[int]) -> Dict[str, object]:
    by_bit_size: Dict[str, Dict[str, object]] = {}
    for bits in bits_list:
        bit_rows = [row for row in rows if int(row["bit_size"]) == bits]
        convergents = sum(int(row["convergents_tested"]) for row in bit_rows)
        relations = sum(int(row["relations_found"]) for row in bit_rows)
        dependencies = sum(int(row["dependency_count"]) for row in bit_rows)
        corrected_recoveries = sum(
            int(row["corrected_gcd_verified_nontrivial_factor_recoveries"]) for row in bit_rows
        )
        p003 = P003_REL_PER_100K[bits]
        p004 = P004_REL_PER_100K[bits]
        stricter = max(p003, p004)
        rel_per_100k = relations * 100000.0 / convergents if convergents else 0.0
        target = 3.0 * stricter
        by_bit_size[str(bits)] = {
            "bit_size": bits,
            "sample_count": len(bit_rows),
            "convergents_tested": convergents,
            "relations_found": relations,
            "smoothness_rate": relations / convergents if convergents else 0.0,
            "relations_per_100k_convergents": rel_per_100k,
            "dependency_count": dependencies,
            "corrected_gcd_verified_nontrivial_factor_recoveries": corrected_recoveries,
            "p003_rel_per_100k": p003,
            "p004_rel_per_100k": p004,
            "stricter_baseline_rel_per_100k": stricter,
            "three_x_target_rel_per_100k": target,
            "three_x_target_met": rel_per_100k >= target if target > 0 else rel_per_100k > 0,
        }
    passing_pairs = [
        [left, right]
        for left, right in ((32, 40), (40, 48), (48, 56))
        if by_bit_size[str(left)]["three_x_target_met"]
        and by_bit_size[str(right)]["three_x_target_met"]
    ]
    return {
        "by_bit_size": by_bit_size,
        "three_x_adjacent_gate": {
            "passing_adjacent_pairs": passing_pairs,
            "met": bool(passing_pairs),
        },
    }


def verify_parameters(data: Dict[str, object]) -> List[Dict[str, object]]:
    mismatches: List[Dict[str, object]] = []
    params = data.get("parameters", {})
    expected = {
        "seed": EXPECTED_SEED,
        "bits": EXPECTED_BITS,
        "samples_per_bits": EXPECTED_SAMPLES_PER_BITS,
        "factor_base_bound": EXPECTED_FACTOR_BASE_BOUND,
        "convergent_cap": EXPECTED_CONVERGENT_CAP,
        "factor_base": primes_to(EXPECTED_FACTOR_BASE_BOUND),
    }
    compare_field(mismatches, "parameters", "work_order_id", SOURCE_WORK_ORDER_ID, data.get("work_order_id"), "source artifact mismatch")
    for field, value in expected.items():
        compare_field(mismatches, "parameters", field, value, params.get(field), "declared parameter mismatch")
    return mismatches


def compare_w02_compact_records(
    source_rows: Sequence[Dict[str, object]],
    dependency_lookups: Dict[str, Dict[Tuple[int, int, int, int], Dict[str, object]]],
) -> List[Dict[str, object]]:
    comparisons: List[Dict[str, object]] = []
    for row in source_rows:
        row_id = str(row["sample_id"])
        n = int(row["N"])
        for index, recovery in enumerate(row.get("factor_recovery_sample", [])):
            original_x = int(recovery["x_mod_N"])
            original_y = int(recovery["y_mod_N"])
            key = (
                int(recovery["dependency_size"]),
                int(recovery["first_convergent_index"]),
                int(recovery["last_convergent_index"]),
                original_x,
            )
            corrected = dependency_lookups[row_id].get(key)
            entry: Dict[str, object] = {
                "record_id": f"{row_id}:factor_recovery_sample[{index}]",
                "row_id": row_id,
                "original_x_mod_N": original_x,
                "original_y_mod_N": original_y,
                "original_x_square_mod_N": pow(original_x, 2, n),
                "original_y_square_mod_N": pow(original_y, 2, n),
                "original_square_congruence_valid": pow(original_x, 2, n) == pow(original_y, 2, n),
                "dependency_match_found": corrected is not None,
            }
            if corrected is None:
                entry["decision"] = "excluded_no_matching_replayed_dependency"
            else:
                minus_gcd = int(corrected["minus_gcd"])
                plus_gcd = int(corrected["plus_gcd"])
                nontrivial = (1 < minus_gcd < n) or (1 < plus_gcd < n)
                entry.update(
                    {
                        "corrected_y_mod_N": corrected["corrected_y_mod_N"],
                        "corrected_x_square_mod_N": corrected["x_square_mod_N"],
                        "corrected_y_square_mod_N": corrected["y_square_mod_N"],
                        "corrected_square_congruence_valid": corrected["x_square_mod_N"] == corrected["y_square_mod_N"],
                        "corrected_minus_gcd": minus_gcd,
                        "corrected_plus_gcd": plus_gcd,
                        "corrected_nontrivial_gcd": nontrivial,
                        "decision": (
                            "repairable_with_corrected_y"
                            if nontrivial
                            else "excluded_trivial_under_corrected_formula"
                        ),
                    }
                )
            comparisons.append(entry)
    return comparisons


def verify_artifact(input_path: Path) -> Dict[str, object]:
    with input_path.open("r", encoding="utf-8") as handle:
        data = json.load(handle)

    mismatches = verify_parameters(data)
    factor_base = primes_to(EXPECTED_FACTOR_BASE_BOUND)
    samples = {
        sample.sample_id: sample
        for sample in regenerate_samples(EXPECTED_BITS, EXPECTED_SAMPLES_PER_BITS, EXPECTED_SEED)
    }

    row_summaries: List[Dict[str, object]] = []
    corrected_certificates: List[Dict[str, int]] = []
    dependency_lookups: Dict[str, Dict[Tuple[int, int, int, int], Dict[str, object]]] = {}
    for row in data.get("rows", []):
        row_id = str(row.get("sample_id"))
        sample = samples.get(row_id)
        if sample is None:
            mismatches.append(
                {
                    "row_id": row_id,
                    "field": "sample_id",
                    "expected": sorted(samples),
                    "observed": row_id,
                    "claim_impact": "unexpected sample row",
                }
            )
            continue
        observed, row_mismatches, certificates, dependency_lookup = replay_row(row, sample, factor_base)
        row_summaries.append(observed)
        corrected_certificates.extend(certificates)
        dependency_lookups[row_id] = dependency_lookup
        mismatches.extend(row_mismatches)

    compare_field(
        mismatches,
        "rows",
        "row_count",
        EXPECTED_SAMPLES_PER_BITS * len(EXPECTED_BITS),
        len(data.get("rows", [])),
        "sample-grid mismatch",
    )

    recomputed_aggregate = aggregate_rows(row_summaries, EXPECTED_BITS)
    recorded_aggregate = data.get("aggregates", {})
    for bits in EXPECTED_BITS:
        row_id = f"aggregate:{bits}"
        recorded = recorded_aggregate.get("by_bit_size", {}).get(str(bits), {})
        observed = recomputed_aggregate["by_bit_size"][str(bits)]
        for field in (
            "sample_count",
            "convergents_tested",
            "relations_found",
            "dependency_count",
            "three_x_target_met",
        ):
            compare_field(mismatches, row_id, field, recorded.get(field), observed[field], "aggregate drift")
        for field in (
            "smoothness_rate",
            "relations_per_100k_convergents",
            "p003_rel_per_100k",
            "p004_rel_per_100k",
            "stricter_baseline_rel_per_100k",
            "three_x_target_rel_per_100k",
        ):
            compare_field(
                mismatches,
                row_id,
                field,
                float(recorded.get(field, 0.0)),
                float(observed[field]),
                "aggregate drift",
                tolerance=1e-12,
            )

    compare_field(
        mismatches,
        "aggregate:three_x_adjacent_gate",
        "passing_adjacent_pairs",
        recorded_aggregate.get("three_x_adjacent_gate", {}).get("passing_adjacent_pairs"),
        recomputed_aggregate["three_x_adjacent_gate"]["passing_adjacent_pairs"],
        "gate drift",
    )
    compare_field(
        mismatches,
        "aggregate:three_x_adjacent_gate",
        "met",
        recorded_aggregate.get("three_x_adjacent_gate", {}).get("met"),
        recomputed_aggregate["three_x_adjacent_gate"]["met"],
        "gate drift",
    )

    compact_comparison = compare_w02_compact_records(data.get("rows", []), dependency_lookups)
    repairable = sum(1 for item in compact_comparison if item.get("decision") == "repairable_with_corrected_y")
    excluded = sum(1 for item in compact_comparison if item.get("decision") != "repairable_with_corrected_y")
    status = "passed" if not mismatches else "blocked"
    return {
        "work_order_id": WORK_ORDER_ID,
        "source_work_order_id": SOURCE_WORK_ORDER_ID,
        "source_path": str(input_path),
        "source_sha256": sha256_file(input_path),
        "verified_at_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "parameters_checked": {
            "seed": EXPECTED_SEED,
            "bits": EXPECTED_BITS,
            "samples_per_bits": EXPECTED_SAMPLES_PER_BITS,
            "factor_base_bound": EXPECTED_FACTOR_BASE_BOUND,
            "convergent_cap": EXPECTED_CONVERGENT_CAP,
            "factor_base": factor_base,
            "corrected_formula": "x = prod(p_k) mod N; y = sqrt(prod(r_k)) mod N; no prod(q_k) factor",
        },
        "status": status,
        "drift_mismatch_count": len(mismatches),
        "drift_mismatches": mismatches,
        "row_count": len(row_summaries),
        "row_summaries": row_summaries,
        "recomputed_aggregates": recomputed_aggregate,
        "corrected_certificate_count": len(corrected_certificates),
        "corrected_certificates": corrected_certificates,
        "w02_compact_record_comparison": {
            "record_count": len(compact_comparison),
            "repairable_with_corrected_y": repairable,
            "excluded_under_corrected_formula": excluded,
            "records": compact_comparison,
        },
        "claim_boundary": (
            "Corrected square-congruence certificates only for the deterministic "
            "P014-W02 32-56 bit toy grid. This does not claim practical RSA "
            "breakage, asymptotic improvement, GNFS success, larger sweeps, "
            "hidden factor-derived parameter selection, or Lean proof support."
        ),
    }


def self_test() -> None:
    n = 221
    a0 = math.isqrt(n)
    m = 0
    d = 1
    a = a0
    p_nm2, p_nm1 = 0, 1
    q_nm2, q_nm1 = 1, 0
    for k in range(20):
        p_full = a * p_nm1 + p_nm2
        q_full = a * q_nm1 + q_nm2
        next_m = d * a - m
        next_d = (n - next_m * next_m) // d
        next_a = (a0 + next_m) // next_d
        residual = -next_d if k % 2 == 0 else next_d
        assert p_full * p_full - n * q_full * q_full == residual
        assert pow(p_full, 2, n) == residual % n
        p_nm2, p_nm1 = p_nm1, p_full
        q_nm2, q_nm1 = q_nm1, q_full
        m, d, a = next_m, next_d, next_a

    factor_base = primes_to(13)
    factors = divide_over_base(-84, factor_base)
    assert factors == {2: 2, 3: 1, 7: 1}
    assert divide_over_base(17, factor_base) is None
    vector = signed_exponent_vector(-84, factors, factor_base)
    assert vector[0] == 1
    assert vector_mask(vector) & 1

    sample = Sample(8, "tiny", 221, 13, 17)
    recorded = {
        "N": 221,
        "bit_size": 8,
        "sample_id": "tiny",
        "convergent_cap": 200,
        "convergents_tested": 200,
        "public_factor_base_bound": EXPECTED_FACTOR_BASE_BOUND,
        "public_factor_base_size": len(primes_to(EXPECTED_FACTOR_BASE_BOUND)),
        "relations_found": 0,
        "smoothness_rate": 0.0,
        "relations_per_100k_convergents": 0.0,
        "dependency_count": 0,
        "gcd_verified_nontrivial_factor_recoveries": 0,
        "cap_skip_reason": None,
        "factor_recovery_sample": [],
    }
    observed, _, certificates, _ = replay_row(recorded, sample, primes_to(EXPECTED_FACTOR_BASE_BOUND))
    assert observed["relations_found"] > 0
    assert observed["dependency_count"] > 0
    assert certificates
    first = certificates[0]
    assert first["x_square_mod_N"] == first["y_square_mod_N"]
    assert first["factor"] * first["cofactor"] == n
    assert 1 < first["factor"] < n

    # Explicit artificial dependency: y = sqrt(2^12) = 64, and
    # 38^2 == 64^2 mod 221 with gcd(38 - 64, 221) = 13.
    artificial_exponents = [0] + [0] * len(factor_base)
    artificial_exponents[1] = 12
    artificial = CorrectedAccumulator(38, tuple(artificial_exponents), 2, 0, 1)
    cert, status, y_mod_n = corrected_recovery("artificial", artificial, n, factor_base)
    assert status == "nontrivial"
    assert y_mod_n == 64
    assert cert is not None
    assert math.gcd((38 - y_mod_n) % n, n) == 13


def write_json(path: Path, payload: Dict[str, object]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, sort_keys=True, separators=(",", ":")) + "\n", encoding="utf-8")


def parse_args(argv: Optional[Sequence[str]] = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true", help="run corrected-formula self-test")
    parser.add_argument("--input", type=Path, help="W02 optimized_cfrac_results.json")
    parser.add_argument(
        "--output",
        type=Path,
        default=Path(__file__).with_name("cfrac_y_correction_result.json"),
        help="W04 corrected certificate JSON output path",
    )
    return parser.parse_args(argv)


def main(argv: Optional[Sequence[str]] = None) -> int:
    args = parse_args(argv)
    if args.self_test:
        self_test()
        print("self-test passed")
        return 0
    if args.input is None:
        raise SystemExit("--input is required unless --self-test is used")
    result = verify_artifact(args.input)
    write_json(args.output, result)
    print(
        f"wrote {args.output}; status={result['status']} "
        f"drift_mismatches={result['drift_mismatch_count']} "
        f"corrected_certificates={result['corrected_certificate_count']}"
    )
    return 0 if result["status"] == "passed" else 2


if __name__ == "__main__":
    raise SystemExit(main())
