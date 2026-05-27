#!/usr/bin/env python3
"""Independent certificate checker for P014-W02 optimized CFRAC rows."""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import random
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, Iterable, List, Optional, Sequence, Tuple


WORK_ORDER_ID = "P014-W03-cfrac-certificate-check"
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
class SquareAccumulator:
    x_mod_n: int
    denominator_mod_n: int
    signed_exponents: Tuple[int, ...]
    relation_count: int
    first_index: int
    last_index: int

    def merged(self, other: "SquareAccumulator", n: int) -> "SquareAccumulator":
        return SquareAccumulator(
            x_mod_n=(self.x_mod_n * other.x_mod_n) % n,
            denominator_mod_n=(self.denominator_mod_n * other.denominator_mod_n) % n,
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
    accumulator: SquareAccumulator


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
    accumulator: SquareAccumulator,
    basis: Dict[int, PivotRecord],
    n: int,
) -> Optional[SquareAccumulator]:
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


def dependency_recovery(
    accumulator: SquareAccumulator, n: int, factor_base: Sequence[int]
) -> Tuple[Optional[Dict[str, int]], str]:
    if any(exponent & 1 for exponent in accumulator.signed_exponents):
        return None, "odd exponent in reduced dependency"

    y = accumulator.denominator_mod_n
    for prime, exponent in zip(factor_base, accumulator.signed_exponents[1:]):
        if exponent:
            y = (y * pow(prime, exponent // 2, n)) % n

    x = accumulator.x_mod_n
    candidates = (
        ("minus", math.gcd((x - y) % n, n)),
        ("plus", math.gcd((x + y) % n, n)),
    )
    for side, factor in candidates:
        if 1 < factor < n:
            if n % factor != 0:
                return None, "nontrivial gcd does not divide N"
            return (
                {
                    "factor": factor,
                    "cofactor": n // factor,
                    "gcd_side": side,
                    "x_mod_N": x,
                    "y_mod_N": y,
                    "dependency_size": accumulator.relation_count,
                    "first_convergent_index": accumulator.first_index,
                    "last_convergent_index": accumulator.last_index,
                },
                "nontrivial",
            )
    return None, "trivial"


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


def check_row(
    recorded: Dict[str, object],
    sample: Sample,
    factor_base: Sequence[int],
) -> Tuple[Dict[str, object], List[Dict[str, object]]]:
    n = int(recorded["N"])
    cap = int(recorded["convergent_cap"])
    row_id = str(recorded["sample_id"])
    mismatches: List[Dict[str, object]] = []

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
    recoveries = 0
    failures: Dict[str, int] = {}
    recovery_samples: List[Dict[str, int]] = []
    basis: Dict[int, PivotRecord] = {}

    for k in range(cap):
        x_mod_n = (a * p_nm1 + p_nm2) % n
        den_mod_n = (a * q_nm1 + q_nm2) % n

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
                SquareAccumulator(x_mod_n, den_mod_n, vector, 1, k, k),
                basis,
                n,
            )
            if dependency is not None:
                dependencies += 1
                recovery, status = dependency_recovery(dependency, n, factor_base)
                if recovery is None:
                    if status != "trivial":
                        failures[status] = failures.get(status, 0) + 1
                else:
                    recoveries += 1
                    if len(recovery_samples) < 20:
                        recovery_samples.append(recovery)

        p_nm2, p_nm1 = p_nm1, x_mod_n
        q_nm2, q_nm1 = q_nm1, den_mod_n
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
        "dependency_verification_failures": failures,
        "gcd_verified_nontrivial_factor_recoveries": recoveries,
        "factor_recovery_sample": recovery_samples[: len(recorded.get("factor_recovery_sample", []))],
    }

    for field in (
        "relations_found",
        "dependency_count",
        "gcd_verified_nontrivial_factor_recoveries",
        "dependency_verification_failures",
    ):
        compare_field(mismatches, row_id, field, recorded.get(field), observed[field], "recorded row certificate mismatch")
    compare_field(
        mismatches,
        row_id,
        "smoothness_rate",
        float(recorded["smoothness_rate"]),
        smoothness_rate,
        "recorded row certificate mismatch",
        tolerance=1e-15,
    )
    compare_field(
        mismatches,
        row_id,
        "relations_per_100k_convergents",
        float(recorded["relations_per_100k_convergents"]),
        relation_yield,
        "recorded row certificate mismatch",
        tolerance=1e-12,
    )

    for index, recovery in enumerate(recorded.get("factor_recovery_sample", [])):
        sample_recovery = {key: int(value) if key != "gcd_side" else value for key, value in recovery.items()}
        x = int(sample_recovery["x_mod_N"])
        y = int(sample_recovery["y_mod_N"])
        side = str(sample_recovery["gcd_side"])
        factor = int(sample_recovery["factor"])
        cofactor = int(sample_recovery["cofactor"])
        gcd_value = math.gcd((x - y) % n, n) if side == "minus" else math.gcd((x + y) % n, n)
        recovery_id = f"{row_id}:factor_recovery_sample[{index}]"
        compare_field(
            mismatches,
            recovery_id,
            "square_congruence",
            pow(x, 2, n),
            pow(y, 2, n),
            "recorded factor-recovery congruence mismatch",
        )
        compare_field(
            mismatches,
            recovery_id,
            "gcd_side",
            factor,
            gcd_value,
            "recorded factor-recovery gcd mismatch",
        )
        compare_field(
            mismatches,
            recovery_id,
            "factor_times_cofactor",
            n,
            factor * cofactor,
            "recorded factor-recovery multiplication mismatch",
        )
        compare_field(
            mismatches,
            recovery_id,
            "nontrivial_factor",
            True,
            1 < factor < n and n % factor == 0,
            "recorded factor-recovery nontriviality mismatch",
        )
        if index < len(recovery_samples):
            compare_field(
                mismatches,
                recovery_id,
                "recomputed_recovery_record",
                recovery,
                recovery_samples[index],
                "recorded compact recovery sample differs from replay order",
            )

    return observed, mismatches


def aggregate_rows(rows: Sequence[Dict[str, object]], bits_list: Sequence[int]) -> Dict[str, object]:
    by_bit_size: Dict[str, Dict[str, object]] = {}
    for bits in bits_list:
        bit_rows = [row for row in rows if int(row["bit_size"]) == bits]
        convergents = sum(int(row["convergents_tested"]) for row in bit_rows)
        relations = sum(int(row["relations_found"]) for row in bit_rows)
        dependencies = sum(int(row["dependency_count"]) for row in bit_rows)
        recoveries = sum(int(row["gcd_verified_nontrivial_factor_recoveries"]) for row in bit_rows)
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
            "gcd_verified_nontrivial_factor_recoveries": recoveries,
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
        "comparison_baselines": {
            "P003_W02_rel_per_100k": {str(k): v for k, v in P003_REL_PER_100K.items()},
            "P004_W01_rel_per_100k": {str(k): v for k, v in P004_REL_PER_100K.items()},
        },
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
        observed, row_mismatches = check_row(row, sample, factor_base)
        row_summaries.append(observed)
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
            "gcd_verified_nontrivial_factor_recoveries",
            "three_x_target_met",
        ):
            compare_field(mismatches, row_id, field, recorded.get(field), observed[field], "aggregate mismatch")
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
                "aggregate mismatch",
                tolerance=1e-12,
            )

    compare_field(
        mismatches,
        "aggregate:three_x_adjacent_gate",
        "passing_adjacent_pairs",
        recorded_aggregate.get("three_x_adjacent_gate", {}).get("passing_adjacent_pairs"),
        recomputed_aggregate["three_x_adjacent_gate"]["passing_adjacent_pairs"],
        "gate mismatch",
    )
    compare_field(
        mismatches,
        "aggregate:three_x_adjacent_gate",
        "met",
        recorded_aggregate.get("three_x_adjacent_gate", {}).get("met"),
        recomputed_aggregate["three_x_adjacent_gate"]["met"],
        "gate mismatch",
    )

    status = "passed" if not mismatches else "failed"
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
        },
        "status": status,
        "mismatch_count": len(mismatches),
        "mismatches": mismatches,
        "row_count": len(row_summaries),
        "row_summaries": row_summaries,
        "recomputed_aggregates": recomputed_aggregate,
        "claim_boundary": (
            "Certifies only the recorded P014-W02 deterministic 32-56 bit toy-grid rows, "
            "aggregate relation-yield gate, smooth residual counts, dependency counts, "
            "and compact gcd recovery records. It is not a practical RSA break, "
            "asymptotic improvement, GNFS result, larger sweep, or hidden-factor "
            "parameter-selection claim."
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
        p_nm2, p_nm1 = p_nm1, p_full
        q_nm2, q_nm1 = q_nm1, q_full
        m, d, a = next_m, next_d, next_a

    base = primes_to(13)
    assert divide_over_base(-84, base) == {2: 2, 3: 1, 7: 1}
    assert divide_over_base(17, base) is None
    vector = signed_exponent_vector(-84, {2: 2, 3: 1, 7: 1}, base)
    assert vector[0] == 1
    assert vector_mask(vector) & 1

    basis: Dict[int, PivotRecord] = {}
    acc1 = SquareAccumulator(2, 3, (0, 1, 0), 1, 0, 0)
    acc2 = SquareAccumulator(5, 7, (0, 1, 0), 1, 1, 1)
    assert reduce_relation(0b10, acc1, basis, 221) is None
    dependency = reduce_relation(0b10, acc2, basis, 221)
    assert dependency is not None
    assert dependency.x_mod_n == 10
    assert dependency.denominator_mod_n == 21
    assert dependency.signed_exponents == (0, 2, 0)
    assert dependency.relation_count == 2

    recovery, status = dependency_recovery(
        SquareAccumulator(38, 25, (0, 0, 0, 0, 0, 0, 0), 2, 0, 1),
        221,
        primes_to(13),
    )
    assert status == "nontrivial"
    assert recovery is not None
    assert recovery["factor"] in (13, 17)
    x, y = 38, 64
    assert pow(x, 2, 221) == pow(y, 2, 221)
    assert math.gcd((x - y) % 221, 221) == 13
    assert 17 * 13 == 221

    tiny_path = Path(__file__).with_name("_selftest_w02_tiny.json")
    tiny_data = {
        "work_order_id": SOURCE_WORK_ORDER_ID,
        "parameters": {
            "seed": EXPECTED_SEED,
            "bits": EXPECTED_BITS,
            "samples_per_bits": EXPECTED_SAMPLES_PER_BITS,
            "factor_base_bound": EXPECTED_FACTOR_BASE_BOUND,
            "factor_base": primes_to(EXPECTED_FACTOR_BASE_BOUND),
            "convergent_cap": 20,
        },
        "rows": [],
        "aggregates": {},
    }
    # Avoid writing a temporary file: exercise the row checker directly on a tiny sample.
    sample = Sample(8, "tiny", 221, 13, 17)
    row = {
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
        "dependency_verification_failures": {},
        "gcd_verified_nontrivial_factor_recoveries": 0,
        "cap_skip_reason": None,
        "factor_recovery_sample": [],
    }
    observed, _ = check_row(row, sample, primes_to(EXPECTED_FACTOR_BASE_BOUND))
    assert observed["relations_found"] > 0
    assert observed["dependency_count"] > 0
    assert observed["gcd_verified_nontrivial_factor_recoveries"] > 0
    assert tiny_path.name == "_selftest_w02_tiny.json" and tiny_data["rows"] == []


def write_json(path: Path, payload: Dict[str, object]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def parse_args(argv: Optional[Sequence[str]] = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true", help="run verifier self-test")
    parser.add_argument("--input", type=Path, help="W02 optimized_cfrac_results.json")
    parser.add_argument(
        "--output",
        type=Path,
        default=Path(__file__).with_name("cfrac_certificate_result.json"),
        help="certificate JSON output path",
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
    print(f"wrote {args.output}; status={result['status']} mismatches={result['mismatch_count']}")
    return 0 if result["status"] == "passed" else 1


if __name__ == "__main__":
    raise SystemExit(main())
