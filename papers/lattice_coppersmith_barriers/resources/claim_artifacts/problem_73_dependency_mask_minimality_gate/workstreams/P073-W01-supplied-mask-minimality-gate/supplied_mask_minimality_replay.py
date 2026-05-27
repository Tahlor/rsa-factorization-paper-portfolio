#!/usr/bin/env python3
"""CPU-local replay for the P073 supplied dependency-mask minimality gate."""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, Iterable, List, Optional, Sequence, Tuple


WORK_ORDER_ID = "P073-W01-supplied-mask-minimality-gate"
ROOT = Path(__file__).resolve().parents[3]
PROBLEM_DIR = ROOT / "problem_73_dependency_mask_minimality_gate"
WORKSTREAM_DIR = Path(__file__).resolve().parent
REPORT_PATH = WORKSTREAM_DIR / "supplied_mask_minimality_report.json"
MANIFEST_PATH = PROBLEM_DIR / "artifacts" / "manifest.json"
P036_REPORT_PATH = (
    ROOT
    / "problem_36_relation_matrix_rank_threshold_gate"
    / "workstreams/P036-W01-relation-rank-threshold-replay/relation_rank_threshold_report.json"
)
P036_SCRIPT_PATH = (
    ROOT
    / "problem_36_relation_matrix_rank_threshold_gate"
    / "workstreams/P036-W01-relation-rank-threshold-replay/relation_rank_threshold_replay.py"
)
LEAN_PATH = WORKSTREAM_DIR / "supplied_mask_minimality.lean"
RESULT_PATH = WORKSTREAM_DIR / "RESULT.md"


@dataclass(frozen=True)
class P014Sample:
    bits: int
    sample_id: str
    n: int
    p: int
    q: int


@dataclass(frozen=True)
class Relation:
    relation_index: int
    source_index: int
    vector: int
    x_mod_n: int
    residual: int
    exponents: Tuple[int, ...]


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


def xor_vectors(relations: Sequence[Relation], indices: Sequence[int]) -> int:
    vector = 0
    for index in indices:
        vector ^= relations[index].vector
    return vector


def dependency_indices(combo: int) -> List[int]:
    indices: List[int] = []
    idx = 0
    while combo:
        if combo & 1:
            indices.append(idx)
        idx += 1
        combo >>= 1
    return indices


def find_first_prefix_dependency(vectors: Sequence[int]) -> Optional[Dict[str, object]]:
    basis: Dict[int, Tuple[int, int]] = {}
    for relation_index, vector in enumerate(vectors):
        row = vector
        combo = 1 << relation_index
        while row:
            pivot = row.bit_length() - 1
            if pivot not in basis:
                basis[pivot] = (row, combo)
                break
            basis_row, basis_combo = basis[pivot]
            row ^= basis_row
            combo ^= basis_combo
        else:
            return {
                "relation_index": relation_index,
                "relation_indices": dependency_indices(combo),
            }
    return None


def proper_nonempty_submasks(indices: Sequence[int]) -> Iterable[List[int]]:
    size = len(indices)
    for bits in range(1, (1 << size) - 1):
        yield [indices[i] for i in range(size) if bits & (1 << i)]


def supplied_mask_gate(relations: Sequence[Relation], indices: Sequence[int]) -> Dict[str, object]:
    parity_xor = xor_vectors(relations, indices)
    valid = bool(indices) and parity_xor == 0
    max_index = max(indices) if indices else -1
    prefix = find_first_prefix_dependency([relation.vector for relation in relations[:max_index]])
    submask_witness = None
    for submask in proper_nonempty_submasks(indices):
        if xor_vectors(relations, submask) == 0:
            submask_witness = submask
            break
    minimal = valid and prefix is None and submask_witness is None
    return {
        "predicate": "valid nonempty supplied mask with xor zero; prefix-minimal iff no earlier proper prefix has any zero-parity dependency and no proper nonempty submask of the supplied mask has xor zero",
        "valid": valid,
        "parity_xor": parity_xor,
        "no_earlier_prefix_dependency": prefix is None,
        "earlier_prefix_dependency_witness": prefix,
        "no_proper_nonempty_submask_dependency": submask_witness is None,
        "proper_submask_dependency_witness": submask_witness,
        "minimal": minimal,
    }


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


def p014_relations_until(target_relation_index: int) -> Tuple[int, List[int], List[Relation]]:
    sample = p014_samples()["32-0"]
    factor_base = primes_to(97)
    n = sample.n
    a0 = math.isqrt(n)
    m, d, a = 0, 1, a0
    p_nm2, p_nm1 = 0, 1
    q_nm2, q_nm1 = 1, 0
    relations: List[Relation] = []
    cap = 100000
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
            vector = tuple([1 if residual < 0 else 0] + [factors.get(prime, 0) for prime in factor_base])
            relations.append(
                Relation(
                    relation_index=len(relations),
                    source_index=k,
                    vector=mask_from_exponents(vector),
                    x_mod_n=p_mod_n,
                    residual=residual,
                    exponents=vector,
                )
            )
            if len(relations) > target_relation_index:
                return n, factor_base, relations
        p_nm2, p_nm1 = p_nm1, p_mod_n
        q_nm2, q_nm1 = q_nm1, q_mod_n
        m, d, a = next_m, next_d, next_a
    raise RuntimeError("P014 target relation was not reached")


def p014_certificate(n: int, factor_base: Sequence[int], relations: Sequence[Relation], indices: Sequence[int]) -> Dict[str, object]:
    x = 1
    sums = [0] * (len(factor_base) + 1)
    for index in indices:
        relation = relations[index]
        x = (x * relation.x_mod_n) % n
        for j, exponent in enumerate(relation.exponents):
            sums[j] += exponent
    if any(exponent & 1 for exponent in sums):
        raise RuntimeError("P014 supplied mask is not a zero-parity dependency")
    y = 1
    for prime, exponent in zip(factor_base, sums[1:]):
        if exponent:
            y = (y * pow(prime, exponent // 2, n)) % n
    return verify_square_certificate(n, x, y)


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


def p018_sample(bits: int, sample_id: int) -> Tuple[int, int, int]:
    p_bits = bits // 2
    q_bits = bits - p_bits
    for attempt in range(10000):
        p = deterministic_prime(p_bits, 1801, f"{bits}:{sample_id}:p:{attempt}")
        q = deterministic_prime(q_bits, 1801, f"{bits}:{sample_id}:q:{attempt}")
        if p == q:
            continue
        n = p * q
        if n.bit_length() == bits:
            return n, p, q
    raise RuntimeError(f"failed to generate P018 sample {bits}:{sample_id}")


def least_absolute_residue(value: int, modulus: int) -> int:
    r = value % modulus
    return r - modulus if r > modulus // 2 else r


def p018_candidate(n: int, distribution: str, seed: int, index: int) -> int:
    if distribution == "uniform_residue_blake2b":
        return stable_int("uniform", seed, n, index) % n
    raise ValueError(distribution)


def p018_candidates(n: int, distribution: str, seed: int, budget: int) -> Iterable[Tuple[int, int]]:
    for index in range(budget):
        yield index, p018_candidate(n, distribution, seed, index)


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


def p018_relations_until(target_relation_index: int) -> Tuple[int, List[int], int, List[Relation]]:
    n, _p, _q = p018_sample(32, 0)
    factor_base = primes_to(257)
    distribution = "uniform_residue_blake2b"
    seed = stable_int(1801, 32, 0, distribution)
    relations: List[Relation] = []
    for candidate_index, x in p018_candidates(n, distribution, seed, 20000):
        residual = least_absolute_residue(pow(x, 2, n), n)
        if residual == 0:
            continue
        exponents = p018_exponents(abs(residual), factor_base)
        if exponents is None:
            continue
        vector = 1 if residual < 0 else 0
        for idx, exponent in enumerate(exponents, start=1):
            if exponent & 1:
                vector |= 1 << idx
        relations.append(
            Relation(
                relation_index=len(relations),
                source_index=candidate_index,
                vector=vector,
                x_mod_n=x,
                residual=residual,
                exponents=exponents,
            )
        )
        if len(relations) > target_relation_index:
            return n, factor_base, seed, relations
    raise RuntimeError("P018 target relation was not reached")


def p018_certificate(n: int, factor_base: Sequence[int], relations: Sequence[Relation], indices: Sequence[int]) -> Dict[str, object]:
    x = 1
    sign = 0
    sums = [0] * len(factor_base)
    for index in indices:
        relation = relations[index]
        x = (x * (relation.x_mod_n % n)) % n
        if relation.residual < 0:
            sign ^= 1
        for j, exponent in enumerate(relation.exponents):
            sums[j] += exponent
    if sign or any(exponent & 1 for exponent in sums):
        raise RuntimeError("P018 supplied mask is not a zero-parity dependency")
    y = 1
    for prime, exponent in zip(factor_base, sums):
        if exponent:
            y = (y * pow(prime, exponent // 2, n)) % n
    return verify_square_certificate(n, x, y)


def expected_row(report: Dict[str, object], row_id: str) -> Dict[str, object]:
    return next(row for row in report["rows"] if row["sample_or_row_id"] == row_id)


def check_row(
    *,
    source: str,
    row_id: str,
    n: int,
    factor_base_bound: int,
    seed: Optional[int],
    relations: Sequence[Relation],
    expected: Dict[str, object],
    certificate: Dict[str, object],
) -> Dict[str, object]:
    expected_indices = list(expected["first_dependency_relation_indices"])
    gate = supplied_mask_gate(relations, expected_indices)
    observed = {
        "N": n,
        "factor_base_bound": factor_base_bound,
        "first_dependency_relation_indices": expected_indices,
        "first_dependency_index": max(expected_indices),
        "first_dependency_source_index": relations[max(expected_indices)].source_index,
        "dependency_size": len(expected_indices),
        "parity_vectors": {str(index): relations[index].vector for index in expected_indices},
        "gate": gate,
        "certificate": certificate,
        "square_congruence_valid": certificate["square_congruence_valid"],
        "gcd_side": certificate["gcd_side"],
        "factor": certificate["factor"],
        "cofactor": certificate["cofactor"],
        "factor_times_cofactor_valid": certificate["factor_times_cofactor_valid"],
    }
    if seed is not None:
        observed["seed"] = seed
    comparisons = {
        "N_match": observed["N"] == expected["N"],
        "relation_indices_match": observed["first_dependency_relation_indices"]
        == expected["first_dependency_relation_indices"],
        "relation_index_match": observed["first_dependency_index"] == expected["first_dependency_index"],
        "source_index_match": observed["first_dependency_source_index"]
        == expected["first_dependency_source_index"],
        "dependency_size_match": observed["dependency_size"] == expected["dependency_size"],
        "square_congruence_match": observed["square_congruence_valid"]
        == expected["square_congruence_valid"],
        "gcd_side_match": observed["gcd_side"] == expected["gcd_side"],
        "factor_match": observed["factor"] == expected["factor"],
        "cofactor_match": observed["cofactor"] == expected["cofactor"],
        "factor_times_cofactor_match": observed["factor_times_cofactor_valid"]
        == expected["factor_times_cofactor_valid"],
        "minimality_observed": gate["minimal"],
    }
    mismatches = [name for name, passed in comparisons.items() if passed is not True and name != "minimality_observed"]
    return {
        "source": source,
        "row_id": row_id,
        "expected": {
            key: expected.get(key)
            for key in (
                "N",
                "first_dependency_relation_indices",
                "first_dependency_index",
                "first_dependency_source_index",
                "dependency_size",
                "square_congruence_valid",
                "gcd_side",
                "factor",
                "cofactor",
                "factor_times_cofactor_valid",
            )
        },
        "observed": observed,
        "comparisons": comparisons,
        "mismatches": mismatches,
    }


def toy_nonminimal_fixture() -> Dict[str, object]:
    relations = [
        Relation(0, 0, 1, 1, 1, (1,)),
        Relation(1, 1, 1, 1, 1, (1,)),
        Relation(2, 2, 2, 1, 2, (2,)),
        Relation(3, 3, 2, 1, 2, (2,)),
    ]
    indices = [0, 1, 2, 3]
    gate = supplied_mask_gate(relations, indices)
    return {
        "source": "explicit-toy-fixture",
        "row_id": "toy-valid-nonminimal",
        "parity_vectors": [relation.vector for relation in relations],
        "supplied_mask_relation_indices": indices,
        "expected": {
            "valid": True,
            "minimal": False,
            "rejection_reason": "proper nonempty submask [0, 1] is already zero-parity; the earlier prefix ending at relation 1 is also dependent",
        },
        "observed": {"gate": gate},
        "comparisons": {
            "valid_match": gate["valid"] is True,
            "minimal_match": gate["minimal"] is False,
            "submask_witness_match": gate["proper_submask_dependency_witness"] == [0, 1],
        },
        "mismatches": [
            name
            for name, passed in {
                "valid_match": gate["valid"] is True,
                "minimal_match": gate["minimal"] is False,
                "submask_witness_match": gate["proper_submask_dependency_witness"] == [0, 1],
            }.items()
            if passed is not True
        ],
    }


def run_replay() -> Dict[str, object]:
    p036 = json.loads(P036_REPORT_PATH.read_text())

    p014_expected = expected_row(p036, "32-0")
    p014_n, p014_factor_base, p014_relations = p014_relations_until(8)
    p014_cert = p014_certificate(
        p014_n,
        p014_factor_base,
        p014_relations,
        p014_expected["first_dependency_relation_indices"],
    )
    p014 = check_row(
        source="P036/P014",
        row_id="32-0",
        n=p014_n,
        factor_base_bound=97,
        seed=None,
        relations=p014_relations,
        expected=p014_expected,
        certificate=p014_cert,
    )

    p018_expected = expected_row(p036, "32:0:uniform_residue_blake2b")
    p018_n, p018_factor_base, p018_seed, p018_relations = p018_relations_until(32)
    p018_cert = p018_certificate(
        p018_n,
        p018_factor_base,
        p018_relations,
        p018_expected["first_dependency_relation_indices"],
    )
    p018 = check_row(
        source="P036/P018",
        row_id="32:0:uniform_residue_blake2b",
        n=p018_n,
        factor_base_bound=257,
        seed=p018_seed,
        relations=p018_relations,
        expected=p018_expected,
        certificate=p018_cert,
    )

    toy = toy_nonminimal_fixture()
    rows = [p014, p018, toy]
    mismatch_count = sum(len(row["mismatches"]) for row in rows)
    predicate_failures = [
        row["row_id"]
        for row in (p014, p018)
        if row["observed"]["gate"]["valid"] is not True or row["observed"]["gate"]["minimal"] is not True
    ]
    if toy["observed"]["gate"]["valid"] is not True or toy["observed"]["gate"]["minimal"] is not False:
        predicate_failures.append(toy["row_id"])

    return {
        "schema_version": 1,
        "work_order_id": WORK_ORDER_ID,
        "generated_at_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "predicate": {
            "validity": "A supplied mask is valid when it is nonempty and the xor/sum over GF(2) of selected parity vectors is zero.",
            "prefix_minimality": "A valid supplied mask is prefix-minimal when no earlier proper prefix of the supplied relation list has any zero-parity dependency and no proper nonempty submask of the supplied mask has xor zero.",
            "scope": "finite supplied relation rows and masks only; no relation generation or dependency discovery claim",
        },
        "source_paths": [
            str(P036_REPORT_PATH.relative_to(ROOT)),
            str(P036_SCRIPT_PATH.relative_to(ROOT)),
        ],
        "rows": rows,
        "summary": {
            "p036_claimed_rows": 2,
            "toy_nonminimal_rows": 1,
            "expected_vs_observed_mismatch_count": mismatch_count,
            "predicate_failure_rows": predicate_failures,
            "claim_boundary": "Named finite P036/P073 supplied-mask fixtures only.",
        },
    }


def write_report(report: Dict[str, object]) -> None:
    REPORT_PATH.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")


def update_manifest() -> None:
    manifest = json.loads(MANIFEST_PATH.read_text())
    outputs = [Path(__file__), REPORT_PATH, LEAN_PATH]
    if RESULT_PATH.exists():
        outputs.append(RESULT_PATH)
    artifacts = [
        artifact
        for artifact in manifest.get("artifacts", [])
        if artifact.get("work_order_id") != WORK_ORDER_ID
    ]
    artifacts.append(
        {
            "work_order_id": WORK_ORDER_ID,
            "description": "P073 supplied finite dependency-mask validity/minimality gate replay, Lean predicate example, and result note.",
            "commands": [
                f"python3 {Path(__file__).relative_to(ROOT)} --self-test",
                f"python3 {Path(__file__).relative_to(ROOT)} --update-manifest",
                f"lean {LEAN_PATH.relative_to(ROOT)}",
                f"rg -n \"s[o]rry|adm[i]t|ax[i]om|uns[a]fe\" {WORKSTREAM_DIR.relative_to(ROOT)}",
                f"python3 -m json.tool {REPORT_PATH.relative_to(ROOT)} >/dev/null",
                f"python3 -m json.tool {MANIFEST_PATH.relative_to(ROOT)} >/dev/null",
            ],
            "parameters": {
                "p014_row_id": "32-0",
                "p014_mask": [6, 8],
                "p018_row_id": "32:0:uniform_residue_blake2b",
                "p018_mask": [0, 14, 23, 32],
                "toy_mask": [0, 1, 2, 3],
            },
            "source_paths": [
                str(P036_REPORT_PATH.relative_to(ROOT)),
                str(P036_SCRIPT_PATH.relative_to(ROOT)),
            ],
            "outputs": [
                {
                    "path": str(path.relative_to(ROOT)),
                    "sha256": sha256_file(path),
                }
                for path in outputs
                if path.exists()
            ],
        }
    )
    manifest["artifacts"] = artifacts
    MANIFEST_PATH.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n")


def self_test(report: Dict[str, object]) -> None:
    assert report["summary"]["expected_vs_observed_mismatch_count"] == 0
    p014 = next(row for row in report["rows"] if row["row_id"] == "32-0")
    assert p014["observed"]["first_dependency_relation_indices"] == [6, 8]
    assert p014["observed"]["first_dependency_source_index"] == 31
    assert p014["observed"]["gate"]["valid"] is True
    assert p014["observed"]["gate"]["minimal"] is True
    assert p014["observed"]["certificate"]["factor"] == 47609
    assert p014["observed"]["certificate"]["cofactor"] == 50129
    p018 = next(row for row in report["rows"] if row["row_id"] == "32:0:uniform_residue_blake2b")
    assert p018["observed"]["first_dependency_relation_indices"] == [0, 14, 23, 32]
    assert p018["observed"]["first_dependency_source_index"] == 2269
    assert p018["observed"]["gate"]["valid"] is True
    assert p018["observed"]["gate"]["minimal"] is True
    assert p018["observed"]["certificate"]["factor"] is None
    toy = next(row for row in report["rows"] if row["row_id"] == "toy-valid-nonminimal")
    assert toy["observed"]["gate"]["valid"] is True
    assert toy["observed"]["gate"]["minimal"] is False
    assert toy["observed"]["gate"]["proper_submask_dependency_witness"] == [0, 1]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--update-manifest", action="store_true")
    args = parser.parse_args()

    report = run_replay()
    self_test(report)
    if not args.self_test or args.update_manifest:
        write_report(report)
    if args.update_manifest:
        update_manifest()


if __name__ == "__main__":
    main()
