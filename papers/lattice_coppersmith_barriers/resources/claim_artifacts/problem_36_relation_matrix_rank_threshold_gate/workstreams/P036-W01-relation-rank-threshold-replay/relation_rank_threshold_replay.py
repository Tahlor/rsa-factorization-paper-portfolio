#!/usr/bin/env python3
"""Replay finite P014/P018 relation streams as GF(2) rank-threshold rows."""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, Iterable, List, Optional, Sequence, Tuple


WORK_ORDER_ID = "P036-W01-relation-rank-threshold-replay"
ROOT = Path(__file__).resolve().parents[3]
PROBLEM_DIR = ROOT / "problem_36_relation_matrix_rank_threshold_gate"
WORKSTREAM_DIR = Path(__file__).resolve().parent
REPORT_PATH = WORKSTREAM_DIR / "relation_rank_threshold_report.json"
MANIFEST_PATH = PROBLEM_DIR / "artifacts" / "manifest.json"

P014_W02_PATH = (
    ROOT
    / "problem_14_continued_fraction_square_relation_barrier"
    / "workstreams/P014-W02-optimized-cfrac-benchmark/optimized_cfrac_results.json"
)
P014_W04_SCRIPT = (
    ROOT
    / "problem_14_continued_fraction_square_relation_barrier"
    / "workstreams/P014-W04-cfrac-y-construction-correction/cfrac_y_correction.py"
)
P018_W01_SCRIPT = (
    ROOT
    / "problem_18_public_relation_yield_null_model"
    / "workstreams/P018-W01-public-relation-yield-null-model/public_relation_yield_null_model.py"
)
P018_W01_RESULTS = (
    ROOT
    / "problem_18_public_relation_yield_null_model"
    / "workstreams/P018-W01-public-relation-yield-null-model/public_relation_yield_null_model_results.json"
)
P018_W02_SPEC = (
    ROOT
    / "problem_18_public_relation_yield_null_model"
    / "workstreams/P018-W02-finite-gate-spec-and-verifier/FINITE_GATE_SPEC.json"
)


@dataclass(frozen=True)
class P014Sample:
    bits: int
    sample_id: str
    n: int
    p: int
    q: int


@dataclass(frozen=True)
class P014Accumulator:
    x_mod_n: int
    signed_exponents: Tuple[int, ...]
    relation_count: int
    first_source_index: int
    last_source_index: int
    relation_indices: Tuple[int, ...]

    def merged(self, other: "P014Accumulator", n: int) -> "P014Accumulator":
        return P014Accumulator(
            x_mod_n=(self.x_mod_n * other.x_mod_n) % n,
            signed_exponents=tuple(a + b for a, b in zip(self.signed_exponents, other.signed_exponents)),
            relation_count=self.relation_count + other.relation_count,
            first_source_index=min(self.first_source_index, other.first_source_index),
            last_source_index=max(self.last_source_index, other.last_source_index),
            relation_indices=tuple(sorted(self.relation_indices + other.relation_indices)),
        )


@dataclass(frozen=True)
class P018Sample:
    bits: int
    sample_id: int
    n: int
    p: int
    q: int


@dataclass(frozen=True)
class P018Relation:
    x: int
    residual: int
    exponents: Tuple[int, ...]
    vector: int
    candidate_index: int


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def is_probable_prime(n: int) -> bool:
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n == p:
            return True
        if n % p == 0:
            return False
    d = n - 1
    s = 0
    while d % 2 == 0:
        s += 1
        d //= 2
    for a in (2, 3, 5, 7, 11, 13, 17):
        if a >= n:
            continue
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = pow(x, 2, n)
            if x == n - 1:
                break
        else:
            return False
    return True


def next_prime(value: int) -> int:
    if value <= 2:
        return 2
    candidate = value | 1
    while not is_probable_prime(candidate):
        candidate += 2
    return candidate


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


def mask_from_exponents(exponents: Sequence[int]) -> int:
    mask = 0
    for index, exponent in enumerate(exponents):
        if exponent & 1:
            mask |= 1 << index
    return mask


def reduce_p014(
    mask: int,
    accumulator: P014Accumulator,
    basis: Dict[int, Tuple[int, P014Accumulator]],
    n: int,
) -> Optional[P014Accumulator]:
    row = mask
    acc = accumulator
    while row:
        pivot = row.bit_length() - 1
        if pivot not in basis:
            basis[pivot] = (row, acc)
            return None
        basis_row, basis_acc = basis[pivot]
        row ^= basis_row
        acc = acc.merged(basis_acc, n)
    return acc


def reduce_p018(mask: int, relation_index: int, basis: Dict[int, Tuple[int, int]]) -> Tuple[bool, int]:
    row = mask
    combo = 1 << relation_index
    while row:
        pivot = row.bit_length() - 1
        if pivot not in basis:
            basis[pivot] = (row, combo)
            return False, combo
        basis_row, basis_combo = basis[pivot]
        row ^= basis_row
        combo ^= basis_combo
    return True, combo


def dependency_indices(combo: int) -> List[int]:
    indices: List[int] = []
    idx = 0
    while combo:
        if combo & 1:
            indices.append(idx)
        idx += 1
        combo >>= 1
    return indices


def verify_square_certificate(n: int, x: int, y: int) -> Dict[str, object]:
    x2 = pow(x, 2, n)
    y2 = pow(y, 2, n)
    minus = math.gcd((x - y) % n, n)
    plus = math.gcd((x + y) % n, n)
    for side, factor in (("minus", minus), ("plus", plus)):
        if 1 < factor < n and n % factor == 0:
            return {
                "square_congruence_valid": x2 == y2,
                "x_mod_N": x,
                "y_mod_N": y,
                "x_square_mod_N": x2,
                "y_square_mod_N": y2,
                "gcd_side": side,
                "factor": factor,
                "cofactor": n // factor,
                "factor_times_cofactor_valid": factor * (n // factor) == n,
                "minus_gcd": minus,
                "plus_gcd": plus,
            }
    return {
        "square_congruence_valid": x2 == y2,
        "x_mod_N": x,
        "y_mod_N": y,
        "x_square_mod_N": x2,
        "y_square_mod_N": y2,
        "gcd_side": None,
        "factor": None,
        "cofactor": None,
        "factor_times_cofactor_valid": False,
        "minus_gcd": minus,
        "plus_gcd": plus,
    }


def p014_samples() -> Dict[str, P014Sample]:
    import random

    rng = random.Random(20260521)
    samples: Dict[str, P014Sample] = {}
    for bits in (32, 40, 48, 56):
        half = bits // 2
        low = 1 << (half - 1)
        high = (1 << half) - 1
        seen = set()
        sample_index = 0
        while sample_index < 2:
            p = next_prime(rng.randrange(low, high) | 1)
            q = next_prime(rng.randrange(low, high) | 1)
            if p > high or q > high or p == q:
                continue
            n = p * q
            if n.bit_length() != bits or n in seen:
                continue
            seen.add(n)
            sample_id = f"{bits}-{sample_index}"
            samples[sample_id] = P014Sample(bits, sample_id, n, p, q)
            sample_index += 1
    return samples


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


def p014_y(acc: P014Accumulator, n: int, factor_base: Sequence[int]) -> int:
    if any(exponent & 1 for exponent in acc.signed_exponents):
        raise ValueError("P014 dependency still has odd exponents")
    y = 1
    for prime, exponent in zip(factor_base, acc.signed_exponents[1:]):
        if exponent:
            y = (y * pow(prime, exponent // 2, n)) % n
    return y


def replay_p014_32_0() -> Dict[str, object]:
    source = json.loads(P014_W02_PATH.read_text())
    recorded = next(row for row in source["rows"] if row["sample_id"] == "32-0")
    sample = p014_samples()["32-0"]
    factor_base = primes_to(97)
    n = sample.n
    cap = 100000
    assert n == int(recorded["N"])

    a0 = math.isqrt(n)
    m, d, a = 0, 1, a0
    p_nm2, p_nm1 = 0, 1
    q_nm2, q_nm1 = 1, 0
    relations = 0
    dependency_count = 0
    basis: Dict[int, Tuple[int, P014Accumulator]] = {}
    first_dependency: Optional[P014Accumulator] = None
    first_dependency_relation_index: Optional[int] = None
    first_dependency_source_index: Optional[int] = None

    for k in range(cap):
        p_mod_n = (a * p_nm1 + p_nm2) % n
        q_mod_n = (a * q_nm1 + q_nm2) % n
        next_m = d * a - m
        numerator = n - next_m * next_m
        if numerator % d != 0:
            raise RuntimeError(f"P014 continued-fraction divisibility failed at {k}")
        next_d = numerator // d
        next_a = (a0 + next_m) // next_d
        residual = -next_d if k % 2 == 0 else next_d
        factors = divide_over_base(residual, factor_base)
        if factors is not None:
            relation_index = relations
            relations += 1
            vector = tuple([1 if residual < 0 else 0] + [factors.get(prime, 0) for prime in factor_base])
            dependency = reduce_p014(
                mask_from_exponents(vector),
                P014Accumulator(p_mod_n, vector, 1, k, k, (relation_index,)),
                basis,
                n,
            )
            if dependency is not None:
                dependency_count += 1
                if first_dependency is None:
                    first_dependency = dependency
                    first_dependency_relation_index = relation_index
                    first_dependency_source_index = k
        p_nm2, p_nm1 = p_nm1, p_mod_n
        q_nm2, q_nm1 = q_nm1, q_mod_n
        m, d, a = next_m, next_d, next_a

    certificate = None
    if first_dependency is not None:
        y = p014_y(first_dependency, n, factor_base)
        certificate = verify_square_certificate(n, first_dependency.x_mod_n, y)

    return compact_row(
        source_id="P014-W02/W04-CFRAC",
        sample_or_row_id="32-0",
        bit_size=32,
        n=n,
        factor_base_bound=97,
        parity_dimension=len(factor_base) + 1,
        relations_scanned=relations,
        final_rank=len(basis),
        first_dependency_index=first_dependency_relation_index,
        first_dependency_source_index=first_dependency_source_index,
        dependency_size=first_dependency.relation_count if first_dependency else None,
        certificate=certificate,
        threshold_note=(
            "first dependency yielded nontrivial certificate"
            if certificate and certificate["factor"] is not None
            else "no dependency observed"
            if first_dependency is None
            else "first dependency was square-congruent but gcd-trivial"
        ),
        extra={
            "source_budget_type": "convergents",
            "source_budget": cap,
            "recorded_relations": recorded["relations_found"],
            "recorded_dependencies": recorded["dependency_count"],
            "dependency_count_replayed": dependency_count,
            "first_dependency_relation_indices": list(first_dependency.relation_indices)
            if first_dependency
            else None,
        },
    )


def stable_int(*parts: object) -> int:
    data = "|".join(str(part) for part in parts).encode("utf-8")
    return int.from_bytes(hashlib.blake2b(data, digest_size=16).digest(), "big")


def deterministic_prime(bits: int, seed: int, label: str) -> int:
    modulus = 1 << bits
    lower_mask = (1 << (bits - 1)) - 1
    start = stable_int("prime", seed, label, bits) & lower_mask
    candidate = (1 << (bits - 1)) | start | 1
    for step in range(0, 1 << min(bits - 1, 24), 2):
        n = ((candidate + step) % modulus) | (1 << (bits - 1)) | 1
        if n.bit_length() == bits and is_probable_prime(n):
            return n
    raise RuntimeError(f"failed to generate deterministic prime for {label}")


def p018_sample(bits: int, sample_id: int) -> P018Sample:
    p_bits = bits // 2
    q_bits = bits - p_bits
    for attempt in range(10000):
        p = deterministic_prime(p_bits, 1801, f"{bits}:{sample_id}:p:{attempt}")
        q = deterministic_prime(q_bits, 1801, f"{bits}:{sample_id}:q:{attempt}")
        if p == q:
            continue
        n = p * q
        if n.bit_length() == bits:
            return P018Sample(bits, sample_id, n, p, q)
    raise RuntimeError(f"failed to generate P018 sample {bits}:{sample_id}")


def ceil_sqrt(n: int) -> int:
    r = math.isqrt(n)
    return r if r * r == n else r + 1


def least_absolute_residue(value: int, modulus: int) -> int:
    r = value % modulus
    return r - modulus if r > modulus // 2 else r


def p018_candidate(n: int, distribution: str, seed: int, index: int) -> int:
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
    raise ValueError(distribution)


def p018_candidates(n: int, distribution: str, seed: int, budget: int) -> Iterable[Tuple[int, int]]:
    if distribution != "public_lcg_residue":
        for index in range(budget):
            yield index, p018_candidate(n, distribution, seed, index)
        return
    state = stable_int("lcg-state", seed, n) % n
    a = (6364136223846793005 % n) or 1
    c = (1442695040888963407 + stable_int("lcg-c", seed, n)) % n
    for index in range(budget):
        state = (a * state + c) % n
        yield index, state


def p018_exponents(abs_value: int, factor_base: Sequence[int]) -> Optional[Tuple[int, ...]]:
    if abs_value == 0:
        return None
    remaining = abs_value
    exponents: List[int] = []
    for prime in factor_base:
        count = 0
        while remaining % prime == 0:
            remaining //= prime
            count += 1
        exponents.append(count)
        if remaining == 1:
            break
    if remaining != 1:
        return None
    exponents.extend([0] * (len(factor_base) - len(exponents)))
    return tuple(exponents)


def p018_relation(n: int, x: int, factor_base: Sequence[int], candidate_index: int) -> Optional[P018Relation]:
    residual = least_absolute_residue(pow(x, 2, n), n)
    if residual == 0:
        return None
    exponents = p018_exponents(abs(residual), factor_base)
    if exponents is None:
        return None
    vector = 1 if residual < 0 else 0
    for idx, exponent in enumerate(exponents, start=1):
        if exponent & 1:
            vector |= 1 << idx
    return P018Relation(x, residual, exponents, vector, candidate_index)


def p018_certificate(n: int, factor_base: Sequence[int], relations: Sequence[P018Relation], combo: int) -> Dict[str, object]:
    x = 1
    sign = 0
    sums = [0] * len(factor_base)
    for idx in dependency_indices(combo):
        relation = relations[idx]
        x = (x * (relation.x % n)) % n
        if relation.residual < 0:
            sign ^= 1
        for j, exponent in enumerate(relation.exponents):
            sums[j] += exponent
    if sign or any(exponent & 1 for exponent in sums):
        raise RuntimeError("P018 dependency reduction produced odd exponent sum")
    y = 1
    for prime, exponent in zip(factor_base, sums):
        if exponent:
            y = (y * pow(prime, exponent // 2, n)) % n
    return verify_square_certificate(n, x, y)


def replay_p018(bits: int, sample_id: int, distribution: str) -> Dict[str, object]:
    sample = p018_sample(bits, sample_id)
    factor_base = primes_to(257)
    seed = stable_int(1801, bits, sample_id, distribution)
    budget = 20000
    relations: List[P018Relation] = []
    basis: Dict[int, Tuple[int, int]] = {}
    first_combo: Optional[int] = None
    first_dependency_relation_index: Optional[int] = None
    first_dependency_source_index: Optional[int] = None
    dependency_count = 0

    for candidate_index, x in p018_candidates(sample.n, distribution, seed, budget):
        relation = p018_relation(sample.n, x, factor_base, candidate_index)
        if relation is None:
            continue
        relation_index = len(relations)
        relations.append(relation)
        is_dependency, combo = reduce_p018(relation.vector, relation_index, basis)
        if is_dependency:
            dependency_count += 1
            if first_combo is None:
                first_combo = combo
                first_dependency_relation_index = relation_index
                first_dependency_source_index = candidate_index

    certificate = p018_certificate(sample.n, factor_base, relations, first_combo) if first_combo is not None else None
    label = f"{bits}:{sample_id}:{distribution}"
    return compact_row(
        source_id="P018-W01/W02-public-candidate",
        sample_or_row_id=label,
        bit_size=bits,
        n=sample.n,
        factor_base_bound=257,
        parity_dimension=len(factor_base) + 1,
        relations_scanned=len(relations),
        final_rank=len(basis),
        first_dependency_index=first_dependency_relation_index,
        first_dependency_source_index=first_dependency_source_index,
        dependency_size=len(dependency_indices(first_combo)) if first_combo is not None else None,
        certificate=certificate,
        threshold_note=(
            "first dependency yielded nontrivial certificate"
            if certificate and certificate["factor"] is not None
            else "relation stream did not reach a dependency threshold"
            if first_combo is None
            else "first dependency was square-congruent but gcd-trivial"
        ),
        extra={
            "source_budget_type": "public_candidates",
            "source_budget": budget,
            "distribution": distribution,
            "seed": seed,
            "dependency_count_replayed": dependency_count,
            "first_dependency_relation_indices": dependency_indices(first_combo)
            if first_combo is not None
            else None,
        },
    )


def compact_row(
    *,
    source_id: str,
    sample_or_row_id: str,
    bit_size: int,
    n: int,
    factor_base_bound: int,
    parity_dimension: int,
    relations_scanned: int,
    final_rank: int,
    first_dependency_index: Optional[int],
    first_dependency_source_index: Optional[int],
    dependency_size: Optional[int],
    certificate: Optional[Dict[str, object]],
    threshold_note: str,
    extra: Dict[str, object],
) -> Dict[str, object]:
    nontrivial = bool(certificate and certificate.get("factor") is not None)
    row = {
        "source_id": source_id,
        "sample_or_row_id": sample_or_row_id,
        "bit_size": bit_size,
        "N": n,
        "factor_base_bound": factor_base_bound,
        "parity_dimension": parity_dimension,
        "relations_scanned": relations_scanned,
        "final_rank": final_rank,
        "first_dependency_index": first_dependency_index,
        "first_dependency_source_index": first_dependency_source_index,
        "dependency_size": dependency_size,
        "square_congruence_valid": certificate.get("square_congruence_valid") if certificate else None,
        "gcd_side": certificate.get("gcd_side") if certificate else None,
        "factor": certificate.get("factor") if certificate else None,
        "cofactor": certificate.get("cofactor") if certificate else None,
        "factor_times_cofactor_valid": certificate.get("factor_times_cofactor_valid") if certificate else None,
        "threshold_crossing_without_nontrivial_certificate": first_dependency_index is not None and not nontrivial,
        "threshold_note": threshold_note,
    }
    if certificate:
        row["certificate"] = certificate
    row.update(extra)
    return row


def run_replay() -> Dict[str, object]:
    rows = [
        replay_p014_32_0(),
        replay_p018(32, 0, "uniform_residue_blake2b"),
        replay_p018(56, 0, "fermat_midpoint_offsets"),
    ]
    nontrivial = [
        row
        for row in rows
        if row["factor"] is not None
        and row["square_congruence_valid"] is True
        and row["factor_times_cofactor_valid"] is True
    ]
    return {
        "schema_version": 1,
        "work_order_id": WORK_ORDER_ID,
        "generated_at_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "source_paths": [
            P014_W02_PATH.relative_to(ROOT).as_posix(),
            P014_W04_SCRIPT.relative_to(ROOT).as_posix(),
            P018_W01_SCRIPT.relative_to(ROOT).as_posix(),
            P018_W01_RESULTS.relative_to(ROOT).as_posix(),
            P018_W02_SPEC.relative_to(ROOT).as_posix(),
        ],
        "parameters": {
            "p014": {"sample_id": "32-0", "factor_base_bound": 97, "convergent_cap": 100000},
            "p018": {
                "rows": [
                    {"bits": 32, "sample_id": 0, "distribution": "uniform_residue_blake2b"},
                    {"bits": 56, "sample_id": 0, "distribution": "fermat_midpoint_offsets"},
                ],
                "factor_base_bound": 257,
                "candidate_budget": 20000,
                "seed": 1801,
            },
        },
        "rows": rows,
        "summary": {
            "row_count": len(rows),
            "p014_row_count": sum(1 for row in rows if row["source_id"].startswith("P014")),
            "p018_row_count": sum(1 for row in rows if row["source_id"].startswith("P018")),
            "nontrivial_certificate_count": len(nontrivial),
            "limit_or_negative_row_count": sum(1 for row in rows if row["first_dependency_index"] is None),
            "claim_boundary": (
                "Finite CPU-local replay of named toy rows only; no practical RSA break, "
                "new relation generator, asymptotic speed-up, GNFS/lattice claim, or Lean finite-list generality."
            ),
        },
    }


def update_manifest(report_path: Path, command: str, report: Dict[str, object]) -> None:
    manifest = json.loads(MANIFEST_PATH.read_text()) if MANIFEST_PATH.exists() else {"problem": "problem_36", "artifacts": []}
    paths = [
        WORKSTREAM_DIR / "relation_rank_threshold_replay.py",
        report_path,
        WORKSTREAM_DIR / "RESULT.md",
    ]
    entries = {
        item.get("path"): item
        for item in manifest.get("artifacts", [])
        if isinstance(item, dict)
    }
    for path in paths:
        if not path.exists():
            continue
        rel = path.relative_to(ROOT).as_posix()
        entries[rel] = {
            "path": rel,
            "work_order_id": WORK_ORDER_ID,
            "sha256": sha256_file(path),
            "command": command if path == report_path else None,
            "parameters": report["parameters"] if path == report_path else None,
            "source_paths": report["source_paths"] if path == report_path else None,
        }
    manifest.update(
        {
            "problem": "problem_36",
            "updated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
            "artifacts": list(entries.values()),
        }
    )
    MANIFEST_PATH.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n")


def self_test() -> None:
    basis: Dict[int, Tuple[int, int]] = {}
    assert reduce_p018(0b001, 0, basis)[0] is False
    assert len(basis) == 1
    assert reduce_p018(0b010, 1, basis)[0] is False
    assert len(basis) == 2
    is_dependency, combo = reduce_p018(0b011, 2, basis)
    assert is_dependency and dependency_indices(combo) == [0, 1, 2]
    assert len(basis) == 2

    n = 77
    factor_base = primes_to(7)
    relations = [
        p018_relation(n, 13, factor_base, 0),
        p018_relation(n, 20, factor_base, 1),
    ]
    assert relations[0] is not None and relations[1] is not None
    cert = p018_certificate(n, factor_base, relations, 0b11)  # type: ignore[arg-type]
    assert cert["square_congruence_valid"] is True
    assert cert["factor"] in (7, 11)
    assert cert["factor_times_cofactor_valid"] is True


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--report", type=Path, default=REPORT_PATH)
    parser.add_argument("--update-manifest", action="store_true")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    if args.self_test:
        self_test()
        print("self-test passed")
        return
    report = run_replay()
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    print(f"wrote {args.report}")
    if args.update_manifest:
        command = f"python3 {Path(__file__).relative_to(ROOT).as_posix()} --update-manifest"
        update_manifest(args.report, command, report)
        print(f"updated {MANIFEST_PATH}")


if __name__ == "__main__":
    main()
