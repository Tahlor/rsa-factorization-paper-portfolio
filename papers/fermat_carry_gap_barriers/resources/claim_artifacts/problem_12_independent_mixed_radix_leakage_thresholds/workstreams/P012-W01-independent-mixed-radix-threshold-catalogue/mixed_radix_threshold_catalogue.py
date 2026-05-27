#!/usr/bin/env python3
"""Deterministic mixed-radix leakage catalogue for P012-W01.

The harness deliberately uses exact arithmetic and direct divisibility checks.
It does not run lattice reduction; Coppersmith fields are accounting metadata
only.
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
from typing import Callable, Dict, Iterable, List, Sequence, Tuple


WORKSTREAM_ID = "P012-W01-independent-mixed-radix-threshold-catalogue"
DEFAULT_SEED = 20260521184848
DEFAULT_BITS = (32, 48, 64, 80, 96)
DEFAULT_ODD_MODULI = (3, 5, 17, 257, 65537)
SOURCE_TYPES = ("gap_mod_m", "sum_mod_m", "p_mod_m_control")
DEFAULT_ENUMERATION_CAP = 200_000


@dataclass(frozen=True)
class Sample:
    bit_size: int
    sample_id: int
    p: int
    q: int
    n: int

    @property
    def p_bits(self) -> int:
        return self.p.bit_length()


def is_probable_prime(n: int) -> bool:
    if n < 2:
        return False
    small_primes = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)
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
    # Deterministic for n < 2^64, which covers 96-bit semiprimes with 48-bit p,q.
    for a in (2, 325, 9375, 28178, 450775, 9780504, 1795265022):
        a %= n
        if a == 0:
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


def random_prime(bits: int, rng: random.Random) -> int:
    assert bits >= 2
    while True:
        candidate = rng.getrandbits(bits)
        candidate |= (1 << (bits - 1)) | 1
        if is_probable_prime(candidate):
            return candidate


def generate_samples(
    bit_sizes: Sequence[int], samples_per_bits: int, seed: int
) -> List[Sample]:
    rng = random.Random(seed)
    samples: List[Sample] = []
    for bit_size in bit_sizes:
        p_bits = bit_size // 2
        sample_id = 0
        attempts = 0
        while sample_id < samples_per_bits:
            attempts += 1
            if attempts > 100_000:
                raise RuntimeError(f"could not generate {bit_size}-bit semiprime")
            p = random_prime(p_bits, rng)
            q = random_prime(p_bits, rng)
            if p == q:
                continue
            if p > q:
                p, q = q, p
            n = p * q
            if n.bit_length() != bit_size:
                continue
            samples.append(Sample(bit_size=bit_size, sample_id=sample_id, p=p, q=q, n=n))
            sample_id += 1
    return samples


def k_grid(p_bits: int) -> List[int]:
    return sorted({0, p_bits // 4, p_bits // 2, (3 * p_bits) // 4, p_bits})


def egcd(a: int, b: int) -> Tuple[int, int, int]:
    if b == 0:
        return (a, 1, 0)
    g, x1, y1 = egcd(b, a % b)
    return (g, y1, x1 - (a // b) * y1)


def inv_mod(a: int, m: int) -> int:
    g, x, _ = egcd(a % m, m)
    if g != 1:
        raise ValueError(f"{a} is not invertible modulo {m}")
    return x % m


def crt_pair(a: int, mod_a: int, b: int, mod_b: int) -> Tuple[int, int]:
    if mod_a == 1:
        return b % mod_b, mod_b
    if mod_b == 1:
        return a % mod_a, mod_a
    inv = inv_mod(mod_a, mod_b)
    t = ((b - a) * inv) % mod_b
    modulus = mod_a * mod_b
    return (a + mod_a * t) % modulus, modulus


def count_residue_in_interval(lo: int, hi: int, residue: int, modulus: int) -> int:
    if lo > hi:
        return 0
    if modulus == 1:
        return hi - lo + 1
    first = residue if residue >= lo else residue + ((lo - residue + modulus - 1) // modulus) * modulus
    if first > hi:
        return 0
    return ((hi - first) // modulus) + 1


def interval_for_sample(sample: Sample) -> Tuple[int, int]:
    lo = 1 << (sample.p_bits - 1)
    hi = min((1 << sample.p_bits) - 1, math.isqrt(sample.n))
    return lo, hi


def source_residue(sample: Sample, source_type: str, m: int) -> int:
    if source_type == "gap_mod_m":
        return (sample.q - sample.p) % m
    if source_type == "sum_mod_m":
        return (sample.p + sample.q) % m
    if source_type == "p_mod_m_control":
        return sample.p % m
    raise ValueError(source_type)


def allowed_m_residues(n: int, source_type: str, m: int, leak: int) -> List[int]:
    residues: List[int] = []
    for r in range(m):
        if math.gcd(r, m) != 1:
            continue
        inv = inv_mod(r, m)
        q_mod = (n * inv) % m
        if source_type == "gap_mod_m":
            ok = (q_mod - r) % m == leak
        elif source_type == "sum_mod_m":
            ok = (q_mod + r) % m == leak
        elif source_type == "p_mod_m_control":
            ok = r == leak
        else:
            raise ValueError(source_type)
        if ok:
            residues.append(r)
    return residues


def combined_residues(low_leak: int, two_power: int, m_residues: Sequence[int], m: int) -> List[int]:
    return [crt_pair(low_leak % two_power, two_power, r, m)[0] for r in m_residues]


def candidate_space(lo: int, hi: int, residues: Sequence[int], modulus: int) -> int:
    return sum(count_residue_in_interval(lo, hi, r, modulus) for r in residues)


def iter_candidates(lo: int, hi: int, residues: Sequence[int], modulus: int) -> Iterable[int]:
    for residue in sorted(residues):
        first = residue if residue >= lo else residue + ((lo - residue + modulus - 1) // modulus) * modulus
        x = first
        while x <= hi:
            yield x
            x += modulus


def classification(source_type: str) -> Tuple[str, str]:
    if source_type == "p_mod_m_control":
        return (
            "factor_equivalent",
            "The odd residue is p mod m, so with p mod 2^k it is direct precision in p modulo lcm(2^k,m).",
        )
    return (
        "independent_explicit_channel",
        "The residue is treated as an externally supplied q-p or p+q modulo m source, not derivable from public N plus p low bits.",
    )


def modulus_note(sample: Sample, source_type: str, m: int, lo: int, hi: int) -> str:
    if source_type == "p_mod_m_control" and m > hi:
        return "m_exceeds_p_interval_for_control_residue_reveals_p_exactly"
    if m > hi:
        return "m_exceeds_p_interval_but_residue_source_still_recorded"
    return "applicable"


def coppersmith_proxy(
    sample: Sample,
    source_type: str,
    k: int,
    m: int,
    direct_candidate_count: int,
) -> Dict[str, object]:
    missing_bits = max(sample.p_bits - k, 0)
    variables = ["x_high"]
    if source_type in ("gap_mod_m", "sum_mod_m"):
        variables.append("q_residue_mod_m")
    root_bounds = {"x_high": 1 << missing_bits}
    if source_type in ("gap_mod_m", "sum_mod_m"):
        root_bounds["q_residue_mod_m"] = m
    # This work order does not synthesize shifts or run LLL/BKZ. The proxy is
    # therefore conservatively no better than the exact direct enumeration row.
    proxy_candidate_bound = direct_candidate_count
    improvement = 1.0 if proxy_candidate_bound else None
    return {
        "variables": variables,
        "root_bounds": root_bounds,
        "missing_bit_count": missing_bits,
        "residue_modulus": (1 << k) * m,
        "proxy_candidate_bound": proxy_candidate_bound,
        "direct_to_proxy_improvement": improvement,
        "followup_shift_synthesis_justified": False,
        "followup_reason": "No at-least-10x improvement over exact direct enumeration was verified by this accounting-only proxy.",
    }


def evaluate_row(
    sample: Sample,
    source_type: str,
    k: int,
    m: int,
    cap: int,
) -> Dict[str, object]:
    lo, hi = interval_for_sample(sample)
    two_power = 1 << k
    low_leak = sample.p % two_power
    odd_leak = source_residue(sample, source_type, m)
    m_residues = allowed_m_residues(sample.n, source_type, m, odd_leak)
    modulus = two_power * m
    residues = combined_residues(low_leak, two_power, m_residues, m)
    start = time.perf_counter()
    space_size = candidate_space(lo, hi, residues, modulus)
    exhaustive = space_size <= cap
    tests_limit = space_size if exhaustive else cap
    tested = 0
    recovered = False
    recovered_factor = None
    for candidate in iter_candidates(lo, hi, residues, modulus):
        if tested >= tests_limit:
            break
        tested += 1
        if candidate > 1 and sample.n % candidate == 0:
            recovered = True
            recovered_factor = candidate
            if exhaustive:
                break
            break
    runtime = time.perf_counter() - start
    source_class, reason = classification(source_type)
    cap_lower_bound = None if exhaustive else f">={cap + 1}"
    return {
        "bit_size": sample.bit_size,
        "sample_id": sample.sample_id,
        "N": sample.n,
        "p_bit_length": sample.p_bits,
        "balanced_interval": {"lo": lo, "hi": hi},
        "source_type": source_type,
        "k": k,
        "odd_modulus_m": m,
        "low_bit_leak": low_leak,
        "odd_residue_leak": odd_leak,
        "candidate_space_size": space_size if exhaustive else None,
        "candidate_space_cap_lower_bound": cap_lower_bound,
        "candidate_space_exact_count": space_size,
        "candidate_residue_modulus": modulus,
        "candidate_residue_count_mod_m": len(m_residues),
        "candidate_residue_count_mod_lcm": len(residues),
        "candidates_tested": tested,
        "enumeration_cap": cap,
        "enumeration_exhaustive": exhaustive,
        "runtime_seconds": runtime,
        "recovered_factor_status": "recovered" if recovered else ("not_recovered_cap" if not exhaustive else "not_recovered_exhaustive"),
        "recovered_factor": recovered_factor,
        "source_classification": source_class,
        "classification_reason": reason,
        "modulus_applicability": modulus_note(sample, source_type, m, lo, hi),
        "direct_enumeration_baseline": {
            "method": "CRT candidate enumeration over balanced p interval followed by exact N % candidate divisibility checks",
            "candidate_space_size": space_size if exhaustive else None,
            "candidate_space_cap_lower_bound": cap_lower_bound,
            "candidate_space_exact_count": space_size,
            "candidates_tested": tested,
            "exhaustive": exhaustive,
        },
        "coppersmith_proxy": coppersmith_proxy(sample, source_type, k, m, space_size),
    }


def sha256_path(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def build_result(args: argparse.Namespace) -> Dict[str, object]:
    samples = generate_samples(args.bit_sizes, args.samples_per_bits, args.seed)
    rows: List[Dict[str, object]] = []
    for sample in samples:
        for k in k_grid(sample.p_bits):
            for m in args.odd_moduli:
                for source_type in SOURCE_TYPES:
                    rows.append(evaluate_row(sample, source_type, k, m, args.enumeration_cap))
    justified = [
        row
        for row in rows
        if row["coppersmith_proxy"]["followup_shift_synthesis_justified"]
    ]
    return {
        "work_order_id": WORKSTREAM_ID,
        "generated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "parameters": {
            "seed": args.seed,
            "bit_sizes": list(args.bit_sizes),
            "samples_per_bits": args.samples_per_bits,
            "odd_moduli": list(args.odd_moduli),
            "source_types": list(SOURCE_TYPES),
            "enumeration_cap": args.enumeration_cap,
            "k_policy": "sorted unique {0, floor(p_bits/4), floor(p_bits/2), floor(3*p_bits/4), p_bits}",
        },
        "samples": [
            {
                "bit_size": s.bit_size,
                "sample_id": s.sample_id,
                "N": s.n,
                "p": s.p,
                "q": s.q,
                "p_bit_length": s.p_bits,
            }
            for s in samples
        ],
        "rows": rows,
        "summary": {
            "row_count": len(rows),
            "exhaustive_rows": sum(1 for row in rows if row["enumeration_exhaustive"]),
            "capped_rows": sum(1 for row in rows if not row["enumeration_exhaustive"]),
            "recovered_rows": sum(1 for row in rows if row["recovered_factor_status"] == "recovered"),
            "source_types_present": sorted({row["source_type"] for row in rows}),
            "odd_moduli_present": sorted({row["odd_modulus_m"] for row in rows}),
            "bit_sizes_present": sorted({row["bit_size"] for row in rows}),
            "coppersmith_followup_justified_rows": len(justified),
            "recommendation": "proof_note_barrier_or_close_mixed_radix_catalogue"
            if not justified
            else "open_narrow_coppersmith_shift_synthesis_for_named_rows",
            "recommendation_reason": "No row family has an accounting proxy with a reproducible at-least-10x advantage over exact direct enumeration."
            if not justified
            else "At least one row passed the predeclared accounting threshold.",
        },
    }


def validate_result(result: Dict[str, object], expected_samples_per_bits: int) -> None:
    rows = result["rows"]
    required_sources = set(SOURCE_TYPES)
    required_moduli = set(DEFAULT_ODD_MODULI)
    required_bits = set(DEFAULT_BITS)
    if required_sources - {row["source_type"] for row in rows}:
        raise AssertionError("missing required source types")
    if required_moduli - {row["odd_modulus_m"] for row in rows}:
        raise AssertionError("missing required odd moduli")
    if required_bits - {row["bit_size"] for row in rows}:
        raise AssertionError("missing required bit sizes")
    samples_by_bits: Dict[int, int] = {}
    for sample in result["samples"]:
        samples_by_bits[sample["bit_size"]] = samples_by_bits.get(sample["bit_size"], 0) + 1
        if sample["p"] * sample["q"] != sample["N"]:
            raise AssertionError("sample product mismatch")
    for bit_size in DEFAULT_BITS:
        if samples_by_bits.get(bit_size, 0) < expected_samples_per_bits:
            raise AssertionError(f"too few samples for {bit_size}")
    required_row_keys = {
        "bit_size",
        "sample_id",
        "N",
        "source_type",
        "k",
        "odd_modulus_m",
        "low_bit_leak",
        "odd_residue_leak",
        "candidate_space_size",
        "candidate_space_cap_lower_bound",
        "candidates_tested",
        "runtime_seconds",
        "recovered_factor_status",
        "source_classification",
        "direct_enumeration_baseline",
        "coppersmith_proxy",
    }
    for row in rows:
        missing = required_row_keys - row.keys()
        if missing:
            raise AssertionError(f"row missing keys: {sorted(missing)}")
        if row["source_type"] == "p_mod_m_control" and row["source_classification"] != "factor_equivalent":
            raise AssertionError("control row misclassified")
        if row["source_type"] != "p_mod_m_control" and row["source_classification"] != "independent_explicit_channel":
            raise AssertionError("independent row misclassified")
        if row["coppersmith_proxy"]["followup_shift_synthesis_justified"]:
            improvement = row["coppersmith_proxy"].get("direct_to_proxy_improvement")
            if improvement is None or improvement < 10:
                raise AssertionError("follow-up justified without 10x proxy advantage")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true", help="run a reduced deterministic validation")
    parser.add_argument("--samples-per-bits", type=int, default=3)
    parser.add_argument("--seed", type=int, default=DEFAULT_SEED)
    parser.add_argument("--enumeration-cap", type=int, default=DEFAULT_ENUMERATION_CAP)
    parser.add_argument(
        "--output",
        type=Path,
        default=Path(__file__).with_name("mixed_radix_threshold_results.json"),
    )
    parser.add_argument("--bit-sizes", type=int, nargs="+", default=list(DEFAULT_BITS))
    parser.add_argument("--odd-moduli", type=int, nargs="+", default=list(DEFAULT_ODD_MODULI))
    args = parser.parse_args()
    if args.self_test:
        args.samples_per_bits = 1
        args.bit_sizes = list(DEFAULT_BITS)
        args.odd_moduli = list(DEFAULT_ODD_MODULI)
        args.enumeration_cap = min(args.enumeration_cap, 10_000)
        args.output = Path(__file__).with_name("mixed_radix_threshold_selftest.json")
    return args


def main() -> None:
    args = parse_args()
    result = build_result(args)
    validate_result(result, expected_samples_per_bits=args.samples_per_bits)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", encoding="utf-8") as f:
        json.dump(result, f, separators=(",", ":"), sort_keys=True)
        f.write("\n")
    print(json.dumps({
        "output": str(args.output),
        "sha256": sha256_path(args.output),
        "rows": result["summary"]["row_count"],
        "capped_rows": result["summary"]["capped_rows"],
        "coppersmith_followup_justified_rows": result["summary"]["coppersmith_followup_justified_rows"],
    }, sort_keys=True))


if __name__ == "__main__":
    main()
