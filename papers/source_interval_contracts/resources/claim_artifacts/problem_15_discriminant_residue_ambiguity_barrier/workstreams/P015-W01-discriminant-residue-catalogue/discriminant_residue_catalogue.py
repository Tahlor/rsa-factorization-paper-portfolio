#!/usr/bin/env python3
"""Deterministic catalogue for explicit RSA discriminant side information.

The catalogue treats residues and bit windows of D=(p-q)^2 as candidate exact-D
searches. It does not model ordinary RSA moduli without this side information.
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
from typing import Dict, Iterable, Iterator, List, Optional, Tuple


BIT_SIZES = [32, 48, 64, 80, 96]
RESIDUE_MODULI = [16, 64, 256, 105, 1155]
KNOWN_FRACTIONS = [0.0, 0.25, 0.5, 0.75, 1.0]
DEFAULT_SEED = 20260521
DEFAULT_CAP = 65536
WORKSTREAM_ID = "P015-W01-discriminant-residue-catalogue"
PROBLEM_DIR = Path("problem_15_discriminant_residue_ambiguity_barrier")
WORKSTREAM_DIR = PROBLEM_DIR / "workstreams" / WORKSTREAM_ID
DEFAULT_OUTPUT = WORKSTREAM_DIR / "discriminant_residue_catalogue_results.json"
DEFAULT_MANIFEST = PROBLEM_DIR / "artifacts" / "manifest.json"


@dataclass(frozen=True)
class Sample:
    bit_size: int
    sample_id: str
    p: int
    q: int
    n: int
    s: int
    g: int
    d: int
    factor_bits: int
    d_low: int
    d_high: int
    direct_interval_size: int


def is_probable_prime(n: int) -> bool:
    if n < 2:
        return False
    small_primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]
    for prime in small_primes:
        if n == prime:
            return True
        if n % prime == 0:
            return False
    d = n - 1
    s = 0
    while d % 2 == 0:
        s += 1
        d //= 2
    # More than enough for the <= 48-bit primes generated in this harness.
    for base in small_primes:
        if base >= n:
            continue
        x = pow(base, d, n)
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
    assert bits >= 3
    low = 1 << (bits - 1)
    high = (1 << bits) - 1
    while True:
        candidate = rng.randrange(low, high + 1)
        candidate |= 1
        candidate |= low
        if is_probable_prime(candidate):
            return candidate


def make_samples(bit_sizes: List[int], samples_per_bits: int, seed: int) -> List[Sample]:
    rng = random.Random(seed)
    samples: List[Sample] = []
    for bit_size in bit_sizes:
        factor_bits = bit_size // 2
        made = 0
        seen: set[Tuple[int, int]] = set()
        while made < samples_per_bits:
            p = random_prime(rng, factor_bits)
            q = random_prime(rng, factor_bits)
            if p == q:
                continue
            p, q = sorted((p, q))
            if (p, q) in seen:
                continue
            n = p * q
            if n.bit_length() != bit_size:
                continue
            seen.add((p, q))
            s = p + q
            g = abs(q - p)
            d = g * g
            factor_min = 1 << (factor_bits - 1)
            factor_max = (1 << factor_bits) - 1
            s_min = 2 * factor_min
            s_max = 2 * factor_max
            gap_max = factor_max - factor_min
            d_low = max(0, s_min * s_min - 4 * n)
            d_high = min(gap_max * gap_max, s_max * s_max - 4 * n)
            assert d_low <= d <= d_high
            made += 1
            samples.append(
                Sample(
                    bit_size=bit_size,
                    sample_id=f"b{bit_size}_s{made}",
                    p=p,
                    q=q,
                    n=n,
                    s=s,
                    g=g,
                    d=d,
                    factor_bits=factor_bits,
                    d_low=d_low,
                    d_high=d_high,
                    direct_interval_size=d_high - d_low + 1,
                )
            )
    return samples


def is_square(n: int) -> Tuple[bool, int]:
    if n < 0:
        return False, 0
    root = math.isqrt(n)
    return root * root == n, root


def recover_from_discriminant(n: int, d: int) -> Tuple[bool, Optional[Tuple[int, int]], int]:
    d_square, g = is_square(d)
    square_tests = 1
    if not d_square:
        return False, None, square_tests
    sum_square, s = is_square(d + 4 * n)
    square_tests += 1
    if not sum_square:
        return False, None, square_tests
    if (s - g) % 2 or (s + g) % 2:
        return False, None, square_tests
    p = (s - g) // 2
    q = (s + g) // 2
    if p <= 1 or q <= 1 or p * q != n:
        return False, None, square_tests
    return True, tuple(sorted((p, q))), square_tests


def count_congruence(lo: int, hi: int, modulus: int, residue: int) -> int:
    if hi < lo:
        return 0
    first = lo + ((residue - lo) % modulus)
    if first > hi:
        return 0
    return ((hi - first) // modulus) + 1


def iter_congruence(lo: int, hi: int, modulus: int, residue: int, cap: int) -> Iterator[int]:
    first = lo + ((residue - lo) % modulus)
    value = first
    yielded = 0
    while value <= hi and yielded < cap:
        yield value
        value += modulus
        yielded += 1


def iter_interval(lo: int, hi: int, cap: int) -> Iterator[int]:
    value = lo
    yielded = 0
    while value <= hi and yielded < cap:
        yield value
        value += 1
        yielded += 1


def known_bit_count(d_bit_length: int, fraction: float) -> int:
    if fraction <= 0:
        return 0
    if fraction >= 1:
        return d_bit_length
    return max(1, int(round(d_bit_length * fraction)))


def high_bit_interval(sample: Sample, known_bits: int) -> Tuple[int, int, int]:
    d_bit_length = max(1, sample.d.bit_length())
    if known_bits <= 0:
        return sample.d_low, sample.d_high, 0
    if known_bits >= d_bit_length:
        return sample.d, sample.d, sample.d
    shift = d_bit_length - known_bits
    prefix = sample.d >> shift
    lo = max(sample.d_low, 1 << (d_bit_length - 1), prefix << shift)
    hi = min(sample.d_high, (1 << d_bit_length) - 1, ((prefix + 1) << shift) - 1)
    return lo, hi, prefix


def low_bit_params(sample: Sample, known_bits: int) -> Tuple[int, int]:
    d_bit_length = max(1, sample.d.bit_length())
    if known_bits <= 0:
        return 1, 0
    if known_bits >= d_bit_length:
        return 0, sample.d
    modulus = 1 << known_bits
    return modulus, sample.d % modulus


def evaluate_candidates(
    sample: Sample,
    model: str,
    parameters: Dict[str, object],
    candidate_count: int,
    generator: Iterable[int],
    cap: int,
) -> Dict[str, object]:
    start = time.perf_counter()
    recovered: List[Tuple[int, int]] = []
    square_tests = 0
    tested = 0
    examples: List[int] = []
    for candidate_d in generator:
        if len(examples) < 5:
            examples.append(candidate_d)
        tested += 1
        ok, factors, tests = recover_from_discriminant(sample.n, candidate_d)
        square_tests += tests
        if ok:
            assert factors is not None
            if factors[0] * factors[1] != sample.n:
                raise AssertionError(f"invalid recovered factors for {sample.sample_id}")
            recovered.append(factors)
    runtime = time.perf_counter() - start
    reduction = (
        sample.direct_interval_size / candidate_count if candidate_count else float("inf")
    )
    if recovered:
        status = "recovered"
    elif candidate_count > tested:
        status = "not_recovered_within_cap"
    else:
        status = "not_recovered"
    return {
        "bit_size": sample.bit_size,
        "sample_id": sample.sample_id,
        "leakage_model": model,
        "parameters": parameters,
        "leak_value": parameters.get("leak_value"),
        "exact_d_bit_length": sample.d.bit_length(),
        "candidate_d_bounds": {"low": sample.d_low, "high": sample.d_high},
        "direct_interval_size": sample.direct_interval_size,
        "candidate_space_size": candidate_count,
        "candidate_space_capped_lower_bound": None,
        "candidates_tested": tested,
        "candidate_test_cap": cap,
        "square_tests": square_tests,
        "runtime_seconds": round(runtime, 6),
        "recovered_factor_status": status,
        "recovered_factors": [
            {"p": p, "q": q, "valid": p * q == sample.n} for p, q in recovered
        ],
        "recovered_factors_valid": all(p * q == sample.n for p, q in recovered),
        "reduction_vs_direct_interval": reduction,
        "meets_10x_reduction_metric": reduction >= 10.0,
        "ambiguity_witness_status": {
            "multiple_candidate_d_for_fixed_sample": candidate_count > 1,
            "cross_sample_collision": False,
        },
        "candidate_examples": examples,
    }


def rows_for_sample(sample: Sample, cap: int) -> List[Dict[str, object]]:
    rows: List[Dict[str, object]] = []

    rows.append(
        evaluate_candidates(
            sample,
            "exact_discriminant_baseline",
            {"known": "full_D", "leak_value": sample.d},
            1,
            [sample.d],
            cap,
        )
    )

    for modulus in RESIDUE_MODULI:
        residue = sample.d % modulus
        count = count_congruence(sample.d_low, sample.d_high, modulus, residue)
        rows.append(
            evaluate_candidates(
                sample,
                "residue",
                {"modulus": modulus, "residue": residue, "leak_value": residue},
                count,
                iter_congruence(sample.d_low, sample.d_high, modulus, residue, cap),
                cap,
            )
        )

    d_bit_length = max(1, sample.d.bit_length())
    for fraction in KNOWN_FRACTIONS:
        known_bits = known_bit_count(d_bit_length, fraction)
        hi_lo, hi_hi, prefix = high_bit_interval(sample, known_bits)
        count = max(0, hi_hi - hi_lo + 1)
        rows.append(
            evaluate_candidates(
                sample,
                "high_bits",
                {
                    "known_fraction": fraction,
                    "known_bits": known_bits,
                    "d_bit_length": d_bit_length,
                    "prefix": prefix,
                    "leak_value": f"{known_bits}:{prefix}",
                },
                count,
                iter_interval(hi_lo, hi_hi, cap),
                cap,
            )
        )

    for fraction in KNOWN_FRACTIONS:
        known_bits = known_bit_count(d_bit_length, fraction)
        modulus, suffix = low_bit_params(sample, known_bits)
        if modulus == 0:
            count = 1
            generator: Iterable[int] = [sample.d]
            leak_value = sample.d
        else:
            count = count_congruence(sample.d_low, sample.d_high, modulus, suffix)
            generator = iter_congruence(sample.d_low, sample.d_high, modulus, suffix, cap)
            leak_value = f"{known_bits}:{suffix}"
        rows.append(
            evaluate_candidates(
                sample,
                "low_bits",
                {
                    "known_fraction": fraction,
                    "known_bits": known_bits,
                    "d_bit_length": d_bit_length,
                    "modulus": modulus,
                    "suffix": suffix,
                    "leak_value": leak_value,
                },
                count,
                generator,
                cap,
            )
        )
    return rows


def collision_key(row: Dict[str, object]) -> Tuple[object, ...]:
    params = row["parameters"]
    assert isinstance(params, dict)
    if row["leakage_model"] == "residue":
        return (
            row["bit_size"],
            row["leakage_model"],
            params.get("modulus"),
            row["leak_value"],
        )
    if row["leakage_model"] in {"high_bits", "low_bits"}:
        return (
            row["bit_size"],
            row["leakage_model"],
            params.get("known_bits"),
            row["leak_value"],
        )
    return (
        row["bit_size"],
        row["leakage_model"],
        row["sample_id"],
        row["leak_value"],
    )


def annotate_ambiguity(rows: List[Dict[str, object]]) -> Dict[str, object]:
    groups: Dict[Tuple[object, ...], List[Dict[str, object]]] = {}
    for row in rows:
        if row["leakage_model"] == "exact_discriminant_baseline":
            continue
        groups.setdefault(collision_key(row), []).append(row)

    cross_collisions = []
    for key, group in sorted(groups.items(), key=lambda item: repr(item[0])):
        sample_ids = sorted({str(row["sample_id"]) for row in group})
        if len(sample_ids) < 2:
            continue
        for row in group:
            status = row["ambiguity_witness_status"]
            assert isinstance(status, dict)
            status["cross_sample_collision"] = True
        cross_collisions.append(
            {
                "key": list(key),
                "sample_ids": sample_ids,
                "row_count": len(group),
            }
        )

    fixed_witnesses = [
        {
            "bit_size": row["bit_size"],
            "sample_id": row["sample_id"],
            "leakage_model": row["leakage_model"],
            "parameters": row["parameters"],
            "candidate_space_size": row["candidate_space_size"],
            "candidate_examples": row["candidate_examples"],
        }
        for row in rows
        if row["leakage_model"] != "exact_discriminant_baseline"
        and int(row["candidate_space_size"]) > 1
    ]
    return {
        "fixed_sample_multiple_candidate_witness_count": len(fixed_witnesses),
        "fixed_sample_multiple_candidate_examples": fixed_witnesses[:10],
        "cross_sample_collision_witness_count": len(cross_collisions),
        "cross_sample_collision_examples": cross_collisions[:10],
    }


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def write_result_note(output: Path, result: Dict[str, object]) -> Path:
    summary = result["summary"]
    assert isinstance(summary, dict)
    recommendation = result["recommendation"]
    assert isinstance(recommendation, dict)
    note = output.parent / "RESULT.md"
    lines = [
        "# P015-W01 Result",
        "",
        "## Scope",
        "",
        "Built a deterministic CPU-local catalogue for explicit side information about "
        "`D=(p+q)^2-4N=(p-q)^2` on generated balanced semiprimes. The artifact "
        "treats residues and bit windows as candidate exact-discriminant searches; "
        "it does not claim ordinary RSA moduli leak `D` or that practical RSA is broken.",
        "",
        "## Artifacts",
        "",
        f"- `discriminant_residue_catalogue.py`: deterministic harness.",
        f"- `{output.name}`: JSON catalogue rows and ambiguity witnesses.",
        "- `RESULT.md`: this note.",
        "",
        "## Verification Commands",
        "",
        "```bash",
        "python3 problem_15_discriminant_residue_ambiguity_barrier/workstreams/"
        "P015-W01-discriminant-residue-catalogue/discriminant_residue_catalogue.py "
        "--self-test",
        "python3 problem_15_discriminant_residue_ambiguity_barrier/workstreams/"
        "P015-W01-discriminant-residue-catalogue/discriminant_residue_catalogue.py "
        "--samples-per-bits 3",
        "python3 -m json.tool problem_15_discriminant_residue_ambiguity_barrier/"
        "workstreams/P015-W01-discriminant-residue-catalogue/"
        f"{output.name} >/dev/null",
        "python3 -m json.tool problem_15_discriminant_residue_ambiguity_barrier/"
        "artifacts/manifest.json >/dev/null",
        "```",
        "",
        "## Summary",
        "",
        f"- Samples: {summary['sample_count']} across bit sizes {summary['bit_sizes']}.",
        f"- Rows: {summary['row_count']} "
        f"({summary['residue_rows']} residue, {summary['high_bit_rows']} high-bit, "
        f"{summary['low_bit_rows']} low-bit, {summary['baseline_rows']} exact-D baselines).",
        f"- Exact-D baseline failures: {summary['baseline_failures']}.",
        f"- Rows meeting 10x direct-interval reduction: {summary['rows_meeting_10x']}.",
        f"- Fixed-sample ambiguity witnesses: "
        f"{summary['fixed_sample_ambiguity_witnesses']}.",
        f"- Cross-sample collision witnesses: {summary['cross_sample_collision_witnesses']}.",
        "",
        "## Claim Boundary",
        "",
        "The checked claim is limited to these generated CPU-local samples and the "
        "explicit side-information models in the JSON rows. Residues give "
        "periodic candidate pruning and bit windows give direct candidate-space "
        "restriction; neither is reported as an ordinary-RSA attack.",
        "",
        "## Paper Effect",
        "",
        f"Recommendation: `{recommendation['kind']}`. {recommendation['reason']}",
    ]
    note.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return note


def update_manifest(
    manifest_path: Path,
    script_path: Path,
    output_path: Path,
    result_note: Path,
    command_line: str,
    result: Dict[str, object],
) -> None:
    manifest_path.parent.mkdir(parents=True, exist_ok=True)
    if manifest_path.exists():
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    else:
        manifest = {"problem": "problem_15", "artifacts": []}
    entries = [
        {
            "path": str(script_path),
            "type": "script",
            "work_order_id": WORKSTREAM_ID,
            "sha256": sha256_file(script_path),
        },
        {
            "path": str(output_path),
            "type": "json_result",
            "work_order_id": WORKSTREAM_ID,
            "sha256": sha256_file(output_path),
            "command": command_line,
            "sample_parameters": result["parameters"],
        },
        {
            "path": str(result_note),
            "type": "result_note",
            "work_order_id": WORKSTREAM_ID,
            "sha256": sha256_file(result_note),
        },
    ]
    artifacts = [
        item
        for item in manifest.get("artifacts", [])
        if item.get("work_order_id") != WORKSTREAM_ID
    ]
    artifacts.extend(entries)
    manifest["artifacts"] = artifacts
    manifest["problem"] = "problem_15"
    manifest["updated_at"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    manifest_path.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def build_catalogue(args: argparse.Namespace, command_line: str) -> Dict[str, object]:
    samples = make_samples(BIT_SIZES, args.samples_per_bits, args.seed)
    rows: List[Dict[str, object]] = []
    for sample in samples:
        ok, factors, _ = recover_from_discriminant(sample.n, sample.d)
        if not ok or factors != (sample.p, sample.q):
            raise AssertionError(f"exact-D baseline failed for {sample.sample_id}")
        rows.extend(rows_for_sample(sample, args.enumeration_cap))
    ambiguity = annotate_ambiguity(rows)
    baseline_rows = [row for row in rows if row["leakage_model"] == "exact_discriminant_baseline"]
    baseline_failures = sum(1 for row in baseline_rows if row["recovered_factor_status"] != "recovered")
    if any(not row["recovered_factors_valid"] for row in rows):
        raise AssertionError("a row reported invalid recovered factors")
    summary = {
        "sample_count": len(samples),
        "bit_sizes": BIT_SIZES,
        "row_count": len(rows),
        "baseline_rows": len(baseline_rows),
        "residue_rows": sum(1 for row in rows if row["leakage_model"] == "residue"),
        "high_bit_rows": sum(1 for row in rows if row["leakage_model"] == "high_bits"),
        "low_bit_rows": sum(1 for row in rows if row["leakage_model"] == "low_bits"),
        "baseline_failures": baseline_failures,
        "rows_meeting_10x": sum(1 for row in rows if row["meets_10x_reduction_metric"]),
        "fixed_sample_ambiguity_witnesses": ambiguity[
            "fixed_sample_multiple_candidate_witness_count"
        ],
        "cross_sample_collision_witnesses": ambiguity["cross_sample_collision_witness_count"],
    }
    recommendation = {
        "kind": "pivot_to_proof_skeleton",
        "reason": (
            "The rows supply exact-D recovery baselines plus fixed-sample and "
            "cross-sample ambiguity witnesses. They support a narrow Lean-ready "
            "ambiguity/exact-recovery note; no row records a Coppersmith-specific "
            "profile beyond direct candidate enumeration."
        ),
    }
    return {
        "work_order_id": WORKSTREAM_ID,
        "generated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "parameters": {
            "seed": args.seed,
            "samples_per_bits": args.samples_per_bits,
            "bit_sizes": BIT_SIZES,
            "residue_moduli": RESIDUE_MODULI,
            "known_fractions": KNOWN_FRACTIONS,
            "enumeration_cap": args.enumeration_cap,
            "command_line": command_line,
        },
        "samples": [
            {
                "bit_size": sample.bit_size,
                "sample_id": sample.sample_id,
                "p": sample.p,
                "q": sample.q,
                "N": sample.n,
                "s": sample.s,
                "g": sample.g,
                "D": sample.d,
                "factor_bits": sample.factor_bits,
                "candidate_d_bounds": {"low": sample.d_low, "high": sample.d_high},
                "direct_interval_size": sample.direct_interval_size,
            }
            for sample in samples
        ],
        "rows": rows,
        "ambiguity_catalogue": ambiguity,
        "summary": summary,
        "recommendation": recommendation,
        "claim_boundary": (
            "Generated CPU-local balanced semiprimes only; explicit side information "
            "about D only; no ordinary-RSA or practical-break claim."
        ),
    }


def run_self_test() -> None:
    args = argparse.Namespace(samples_per_bits=2, seed=DEFAULT_SEED, enumeration_cap=4096)
    result = build_catalogue(args, "self-test")
    summary = result["summary"]
    assert isinstance(summary, dict)
    assert summary["sample_count"] == 10
    assert summary["baseline_failures"] == 0
    assert summary["fixed_sample_ambiguity_witnesses"] > 0
    assert summary["cross_sample_collision_witnesses"] > 0
    print(
        "self-test passed: "
        f"{summary['sample_count']} samples, {summary['row_count']} rows, "
        f"{summary['baseline_failures']} baseline failures"
    )


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--samples-per-bits", type=int, default=3)
    parser.add_argument("--seed", type=int, default=DEFAULT_SEED)
    parser.add_argument("--enumeration-cap", type=int, default=DEFAULT_CAP)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--manifest", type=Path, default=DEFAULT_MANIFEST)
    parser.add_argument("--self-test", action="store_true")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    if args.self_test:
        run_self_test()
        return
    if args.samples_per_bits < 3:
        raise SystemExit("--samples-per-bits must be at least 3 for the work-order run")
    command_line = (
        "python3 problem_15_discriminant_residue_ambiguity_barrier/workstreams/"
        "P015-W01-discriminant-residue-catalogue/discriminant_residue_catalogue.py "
        f"--samples-per-bits {args.samples_per_bits} "
        f"--seed {args.seed} --enumeration-cap {args.enumeration_cap}"
    )
    result = build_catalogue(args, command_line)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    result_note = write_result_note(args.output, result)
    update_manifest(
        args.manifest,
        Path(__file__),
        args.output,
        result_note,
        command_line,
        result,
    )
    summary = result["summary"]
    assert isinstance(summary, dict)
    print(
        f"wrote {args.output} with {summary['sample_count']} samples and "
        f"{summary['row_count']} rows"
    )


if __name__ == "__main__":
    main()
