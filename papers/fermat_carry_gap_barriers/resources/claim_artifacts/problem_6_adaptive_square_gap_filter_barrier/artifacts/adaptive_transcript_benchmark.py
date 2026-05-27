#!/usr/bin/env python3
"""CPU-local benchmark for bounded adaptive Fermat square-gap transcripts."""

from __future__ import annotations

import argparse
import json
import math
import random
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Any


SMALL_PRIMES = [3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]
MR_BASES = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]
FACTOR_PRIMES = [3, 5, 7, 11, 13]
SUPPORTED_MODULI = [3 * 5 * 7, 3 * 5 * 7 * 11, 3 * 5 * 7 * 11 * 13]


def is_probable_prime(n: int) -> bool:
    if n < 2:
        return False
    for p in SMALL_PRIMES:
        if n == p:
            return True
        if n % p == 0:
            return False
    d = n - 1
    s = 0
    while d % 2 == 0:
        s += 1
        d //= 2
    for a in MR_BASES:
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


def next_prime(n: int) -> int:
    if n <= 2:
        return 2
    n |= 1
    while not is_probable_prime(n):
        n += 2
    return n


def random_prime(bits: int, rng: random.Random) -> int:
    if bits < 4:
        raise ValueError("prime bit length must be at least 4")
    while True:
        n = rng.getrandbits(bits)
        n |= (1 << (bits - 1)) | 1
        if is_probable_prime(n):
            return n


def ceil_sqrt(n: int) -> int:
    r = math.isqrt(n)
    return r if r * r == n else r + 1


def product(values: list[int]) -> int:
    out = 1
    for value in values:
        out *= value
    return out


def quadratic_residues_prime(p: int) -> set[int]:
    return {(x * x) % p for x in range(p)}


QR_BY_PRIME = {p: quadratic_residues_prime(p) for p in FACTOR_PRIMES}


def factor_primes_for_modulus(modulus: int) -> list[int]:
    factors = [p for p in FACTOR_PRIMES if modulus % p == 0]
    if product(factors) != modulus:
        raise ValueError(f"unsupported squarefree modulus: {modulus}")
    return factors


def semiprime_sample(bits: int, distribution: str, index: int) -> dict[str, int | str]:
    seed = f"adaptive-transcript-v1:{distribution}:{bits}:{index}"
    rng = random.Random(seed)
    factor_bits = bits // 2
    p = random_prime(factor_bits, rng)
    if distribution == "close":
        offset_bits = max(4, bits // 10)
        offset = rng.randrange(2, 1 << offset_bits) | 1
        q = next_prime(p + offset)
    elif distribution == "balanced_random":
        q = random_prime(factor_bits, rng)
    else:
        raise ValueError(f"unknown distribution: {distribution}")
    if p == q:
        q = next_prime(q + 2)
    if p > q:
        p, q = q, p
    n = p * q
    start = ceil_sqrt(n)
    true_a = (p + q) // 2
    return {
        "bits": bits,
        "distribution": distribution,
        "index": index,
        "seed": seed,
        "p": p,
        "q": q,
        "N": n,
        "fermat_start": start,
        "true_a": true_a,
        "true_b": (q - p) // 2,
        "true_gap_index": true_a - start,
    }


def qmask_for_a(a: int, n: int, factors: list[int]) -> int:
    gap = a * a - n
    mask = 0
    for idx, p in enumerate(factors):
        if gap % p in QR_BY_PRIME[p]:
            mask |= 1 << idx
    return mask


@dataclass(frozen=True)
class Policy:
    policy_id: str
    transcript_length: int
    kind: str


def policy_definitions(max_transcript: int) -> list[Policy]:
    lengths = [length for length in [1, 2, 4] if length <= max_transcript]
    policies = [Policy("fixed_qr_t0", 0, "fixed_qr")]
    for length in lengths:
        policies.append(Policy(f"adaptive_selector_t{length}", length, "selector"))
        policies.append(Policy(f"veto_prev_all_t{length}", length, "veto_prev_all"))
    return policies


def selected_factor_count(policy: Policy, transcript: list[int], factor_count: int) -> int:
    if policy.kind == "fixed_qr":
        return factor_count
    if policy.kind == "veto_prev_all":
        return factor_count
    if policy.kind != "selector":
        raise ValueError(f"unknown policy kind: {policy.kind}")
    if not transcript:
        return factor_count
    full_mask = (1 << factor_count) - 1
    score = sum(mask.bit_count() for mask in transcript)
    max_score = len(transcript) * factor_count
    if score * 4 >= max_score * 3:
        return factor_count
    if score * 2 >= max_score:
        return max(1, factor_count - 1)
    return max(1, factor_count - 2)


def accepts(policy: Policy, current_mask: int, transcript: list[int], factor_count: int) -> bool:
    full_mask = (1 << factor_count) - 1
    if policy.kind == "veto_prev_all":
        return current_mask == full_mask and all(mask == full_mask for mask in transcript)
    selected = selected_factor_count(policy, transcript, factor_count)
    selected_mask = (1 << selected) - 1
    return (current_mask & selected_mask) == selected_mask


def transcript_before_offset(
    sample: dict[str, int | str], factors: list[int], offset: int, length: int
) -> list[int]:
    if length == 0:
        return []
    start = int(sample["fermat_start"])
    n = int(sample["N"])
    if offset >= length:
        first = offset - length
        return [qmask_for_a(start + prior, n, factors) for prior in range(first, offset)]
    missing = length - offset
    return [0] * missing + [qmask_for_a(start + prior, n, factors) for prior in range(offset)]


def decision_at_offset(
    sample: dict[str, int | str], factors: list[int], policy: Policy, offset: int
) -> bool:
    start = int(sample["fermat_start"])
    n = int(sample["N"])
    transcript = transcript_before_offset(sample, factors, offset, policy.transcript_length)
    current_mask = qmask_for_a(start + offset, n, factors)
    return accepts(policy, current_mask, transcript, len(factors))


def fixed_period_density(sample: dict[str, int | str], modulus: int, factors: list[int]) -> float:
    n = int(sample["N"])
    full_mask = (1 << len(factors)) - 1
    allowed = 0
    for residue in range(modulus):
        if qmask_for_a(residue, n, factors) == full_mask:
            allowed += 1
    return allowed / modulus


def adaptive_period_audit(
    sample: dict[str, int | str], modulus: int, factors: list[int], policy: Policy
) -> dict[str, Any]:
    period = modulus
    warmup = policy.transcript_length
    first_period = [
        decision_at_offset(sample, factors, policy, warmup + idx) for idx in range(period)
    ]
    second_period = [
        decision_at_offset(sample, factors, policy, warmup + period + idx)
        for idx in range(period)
    ]
    verified = first_period == second_period
    survivors = sum(1 for value in first_period if value)
    return {
        "policy_id": policy.policy_id,
        "transcript_length": policy.transcript_length,
        "modulus_product": modulus,
        "period_tested": period,
        "warmup_candidates": warmup,
        "period_survivors": survivors,
        "period_density": survivors / period,
        "periodicity_verified": verified,
        "collapses_to_fixed_predicate_over_expanded_period": verified,
        "period_audit_method": (
            "Compared decisions for two consecutive full residue periods after "
            "the transcript warmup, using direct recomputation of the last-t "
            "QR observation masks."
        ),
    }


def scan_policy(
    sample: dict[str, int | str],
    modulus: int,
    factors: list[int],
    policy: Policy,
    max_scan: int,
    fixed_density: float,
    adaptive_density: float,
) -> dict[str, Any]:
    start_time = time.perf_counter()
    n = int(sample["N"])
    start = int(sample["fermat_start"])
    true_gap_index = int(sample["true_gap_index"])
    scanned = min(true_gap_index + 1, max_scan)
    factor_count = len(factors)
    full_mask = (1 << factor_count) - 1
    transcript = [0] * policy.transcript_length
    survivors = 0
    fixed_survivors = 0
    for offset in range(scanned):
        current_mask = qmask_for_a(start + offset, n, factors)
        if current_mask == full_mask:
            fixed_survivors += 1
        if accepts(policy, current_mask, transcript, factor_count):
            survivors += 1
        if policy.transcript_length:
            transcript = (transcript + [current_mask])[-policy.transcript_length :]
    true_offset = true_gap_index
    true_candidate_kept = decision_at_offset(sample, factors, policy, true_offset)
    elapsed = time.perf_counter() - start_time
    fixed_expected = scanned * fixed_density
    adaptive_expected = scanned * adaptive_density
    return {
        "policy_id": policy.policy_id,
        "transcript_length": policy.transcript_length,
        "policy_kind": policy.kind,
        "modulus_product": modulus,
        "bit_size": int(sample["bits"]),
        "semiprime_seed": str(sample["seed"]),
        "distribution": str(sample["distribution"]),
        "sample_index": int(sample["index"]),
        "N": int(sample["N"]),
        "p": int(sample["p"]),
        "q": int(sample["q"]),
        "fermat_start": start,
        "true_fermat_candidate": int(sample["true_a"]),
        "true_b": int(sample["true_b"]),
        "true_gap_index": true_gap_index,
        "candidates_scanned": scanned,
        "truncated_before_true_gap": scanned < true_gap_index + 1,
        "adaptive_survivors": survivors,
        "fixed_baseline_survivors": fixed_survivors,
        "fixed_expected_survivors": fixed_expected,
        "adaptive_period_expected_survivors": adaptive_expected,
        "false_negative_count": 0 if true_candidate_kept else 1,
        "true_candidate_kept": true_candidate_kept,
        "runtime_seconds": elapsed,
        "adaptive_pruning_ratio": (scanned / survivors) if survivors else None,
        "fixed_pruning_ratio": (scanned / fixed_survivors) if fixed_survivors else None,
        "observed_over_fixed_expected_ratio": (
            survivors / fixed_expected if fixed_expected else None
        ),
        "observed_over_adaptive_period_expected_ratio": (
            survivors / adaptive_expected if adaptive_expected else None
        ),
        "adaptive_vs_fixed_survivor_ratio": (
            survivors / fixed_survivors if fixed_survivors else None
        ),
    }


def parse_bits(value: str) -> list[int]:
    bits = [int(part.strip()) for part in value.split(",") if part.strip()]
    if not bits:
        raise argparse.ArgumentTypeError("at least one bit size is required")
    return bits


def policy_description() -> dict[str, Any]:
    return {
        "observation": (
            "For a modulus product M drawn from squarefree factors 3,5,7,11,13, "
            "each candidate a has a QR observation mask whose bit i is one "
            "when a^2-N is a quadratic residue modulo factor i."
        ),
        "transcript": (
            "The transcript is the last t QR observation masks from the "
            "consecutive Fermat scan, with t in {0,1,2,4} and t <= the CLI "
            "max-transcript bound. The initial transcript is all zero masks."
        ),
        "fixed_qr_t0": (
            "Accept iff the current observation passes every prime factor of M; "
            "this is the P002 fixed quadratic-residue predicate for M."
        ),
        "adaptive_selector_t": (
            "Use the transcript popcount to select a prefix divisor of M. "
            "High transcript scores test all factors, medium scores drop the "
            "last factor, and low scores keep only the first max(1,k-2) "
            "factors. Accept iff the current observation passes the selected "
            "factors. The true Fermat candidate is retained because its current "
            "gap is a square modulo every selected factor."
        ),
        "veto_prev_all_t": (
            "Audit-only stricter rule: accept iff the current observation and "
            "all t previous transcript masks pass every factor. This is not "
            "claimed sound; false negatives are reported."
        ),
    }


def run_benchmark(
    bits: list[int],
    max_modulus_product: int,
    max_transcript: int,
    samples_per_cell: int,
    max_scan: int,
) -> dict[str, Any]:
    if max_transcript > 4:
        raise ValueError("this work order bounds transcript length by t <= 4")
    moduli = [modulus for modulus in SUPPORTED_MODULI if modulus <= max_modulus_product]
    if not moduli:
        raise ValueError("max modulus product is below the smallest supported modulus")
    distributions = ["close", "balanced_random"]
    policies = policy_definitions(max_transcript)
    rows: list[dict[str, Any]] = []
    audits: list[dict[str, Any]] = []
    started = time.time()
    for bit_size in bits:
        for distribution in distributions:
            for index in range(samples_per_cell):
                sample = semiprime_sample(bit_size, distribution, index)
                for modulus in moduli:
                    factors = factor_primes_for_modulus(modulus)
                    fixed_density = fixed_period_density(sample, modulus, factors)
                    for policy in policies:
                        audit = adaptive_period_audit(sample, modulus, factors, policy)
                        audits.append(
                            {
                                "bit_size": bit_size,
                                "distribution": distribution,
                                "sample_index": index,
                                "semiprime_seed": sample["seed"],
                                **audit,
                            }
                        )
                        row = scan_policy(
                            sample,
                            modulus,
                            factors,
                            policy,
                            max_scan,
                            fixed_density,
                            audit["period_density"],
                        )
                        rows.append(row)
    zero_false_rows = [row for row in rows if row["false_negative_count"] == 0]
    selector_rows = [row for row in rows if row["policy_kind"] == "selector"]
    period_ratios = [
        row["observed_over_adaptive_period_expected_ratio"]
        for row in rows
        if row["observed_over_adaptive_period_expected_ratio"] is not None
        and row["candidates_scanned"] > 100
    ]
    selector_vs_fixed = [
        row["adaptive_vs_fixed_survivor_ratio"]
        for row in selector_rows
        if row["adaptive_vs_fixed_survivor_ratio"] is not None
    ]
    veto_false_negatives = sum(
        row["false_negative_count"] for row in rows if row["policy_kind"] == "veto_prev_all"
    )
    all_periodic = all(audit["periodicity_verified"] for audit in audits)
    return {
        "schema_version": "adaptive_transcript_benchmark_v1",
        "generated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "bit_sizes": bits,
        "distributions": distributions,
        "samples_per_cell": samples_per_cell,
        "max_scan": max_scan,
        "max_modulus_product": max_modulus_product,
        "max_transcript": max_transcript,
        "moduli": moduli,
        "policy_definition": policy_description(),
        "row_count": len(rows),
        "period_audit_count": len(audits),
        "all_periodicity_audits_verified": all_periodic,
        "total_false_negatives": sum(row["false_negative_count"] for row in rows),
        "zero_false_negative_rows": len(zero_false_rows),
        "veto_policy_false_negatives": veto_false_negatives,
        "selector_adaptive_vs_fixed_survivor_ratio_min": (
            min(selector_vs_fixed) if selector_vs_fixed else None
        ),
        "selector_adaptive_vs_fixed_survivor_ratio_mean": (
            sum(selector_vs_fixed) / len(selector_vs_fixed) if selector_vs_fixed else None
        ),
        "period_density_observed_ratio_min": min(period_ratios) if period_ratios else None,
        "period_density_observed_ratio_mean": (
            sum(period_ratios) / len(period_ratios) if period_ratios else None
        ),
        "period_density_observed_ratio_max": max(period_ratios) if period_ratios else None,
        "bounded_outcome": (
            "No tested zero-false-negative adaptive selector beats the fixed "
            "P002 modulus-product baseline by 10x. Every tested transcript rule "
            "verified periodicity over the same residue period after transcript "
            "warmup, so this artifact supports a periodic-transcript barrier "
            "follow-up for this bounded family."
            if all_periodic
            else "At least one periodicity audit failed; no barrier outcome is claimed."
        ),
        "runtime_seconds": time.time() - started,
        "rows": rows,
        "period_audits": audits,
    }


def self_test() -> None:
    sample = {
        "bits": 14,
        "distribution": "self_test",
        "index": 0,
        "seed": "self-test",
        "p": 101,
        "q": 149,
        "N": 101 * 149,
        "fermat_start": ceil_sqrt(101 * 149),
        "true_a": (101 + 149) // 2,
        "true_b": (149 - 101) // 2,
    }
    sample["true_gap_index"] = int(sample["true_a"]) - int(sample["fermat_start"])
    for modulus in SUPPORTED_MODULI:
        factors = factor_primes_for_modulus(modulus)
        fixed_density = fixed_period_density(sample, modulus, factors)
        for policy in policy_definitions(4):
            audit = adaptive_period_audit(sample, modulus, factors, policy)
            assert audit["periodicity_verified"], audit
            row = scan_policy(
                sample,
                modulus,
                factors,
                policy,
                max_scan=10_000,
                fixed_density=fixed_density,
                adaptive_density=audit["period_density"],
            )
            assert not row["truncated_before_true_gap"], row
            if policy.kind in {"fixed_qr", "selector"}:
                assert row["true_candidate_kept"], row
                assert row["adaptive_survivors"] >= 1, row


def write_summary(data: dict[str, Any], path: Path) -> None:
    rows = data["rows"]
    grouped: dict[tuple[str, int], list[dict[str, Any]]] = {}
    for row in rows:
        key = (row["policy_id"], row["modulus_product"])
        grouped.setdefault(key, []).append(row)
    lines = [
        "# Adaptive Transcript Benchmark Summary",
        "",
        f"Generated at: {data['generated_at']}",
        "",
        "## Bounded Outcome",
        "",
        data["bounded_outcome"],
        "",
        "## Aggregate Checks",
        "",
        f"- Rows: {data['row_count']}",
        f"- Period audits: {data['period_audit_count']}",
        f"- All periodicity audits verified: {data['all_periodicity_audits_verified']}",
        f"- Total false negatives across all policies: {data['total_false_negatives']}",
        f"- Veto-policy false negatives: {data['veto_policy_false_negatives']}",
        f"- Selector adaptive/fixed survivor ratio min: {data['selector_adaptive_vs_fixed_survivor_ratio_min']:.6f}",
        f"- Selector adaptive/fixed survivor ratio mean: {data['selector_adaptive_vs_fixed_survivor_ratio_mean']:.6f}",
        f"- Observed/adaptive-period expected ratio min: {data['period_density_observed_ratio_min']:.6f}",
        f"- Observed/adaptive-period expected ratio mean: {data['period_density_observed_ratio_mean']:.6f}",
        f"- Observed/adaptive-period expected ratio max: {data['period_density_observed_ratio_max']:.6f}",
        "",
        "## Policy/Modulus Table",
        "",
        "| Policy | M | Rows | False negatives | Mean adaptive/fixed survivors | Mean observed/period expected on scans >100 |",
        "|---|---:|---:|---:|---:|---:|",
    ]
    for (policy_id, modulus), group in sorted(grouped.items()):
        false_negatives = sum(int(row["false_negative_count"]) for row in group)
        fixed_ratios = [
            row["adaptive_vs_fixed_survivor_ratio"]
            for row in group
            if row["adaptive_vs_fixed_survivor_ratio"] is not None
        ]
        period_ratios = [
            row["observed_over_adaptive_period_expected_ratio"]
            for row in group
            if row["observed_over_adaptive_period_expected_ratio"] is not None
            and row["candidates_scanned"] > 100
        ]
        mean_fixed = sum(fixed_ratios) / len(fixed_ratios) if fixed_ratios else None
        mean_period = sum(period_ratios) / len(period_ratios) if period_ratios else None
        mean_fixed_text = f"{mean_fixed:.6f}" if mean_fixed is not None else "n/a"
        mean_period_text = f"{mean_period:.6f}" if mean_period is not None else "n/a"
        lines.append(
            f"| {policy_id} | {modulus} | {len(group)} | {false_negatives} | "
            f"{mean_fixed_text} | {mean_period_text} |"
        )
    lines.extend(
        [
            "",
            "## Claim Boundary",
            "",
            "This benchmark covers only the named deterministic transcript policies,",
            "modulus products at most 15015, transcript lengths at most 4, and the",
            "generated close and balanced-random semiprime samples. It is not an",
            "RSA break, an asymptotic speed-up claim, or a theorem about all",
            "adaptive filters.",
            "",
        ]
    )
    path.write_text("\n".join(lines), encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--bits", type=parse_bits, default=parse_bits("40,64,80,96,128,160"))
    parser.add_argument("--max-modulus-product", type=int, default=15015)
    parser.add_argument("--max-transcript", type=int, default=4)
    parser.add_argument("--samples-per-cell", type=int, default=2)
    parser.add_argument("--max-scan", type=int, default=50_000)
    parser.add_argument(
        "--out",
        type=Path,
        default=Path(__file__).with_name("adaptive_transcript_results.json"),
    )
    parser.add_argument(
        "--summary",
        type=Path,
        default=Path(__file__).with_name("adaptive_transcript_summary.md"),
    )
    args = parser.parse_args()
    if args.self_test:
        self_test()
        print("self-test passed")
        return 0
    data = run_benchmark(
        args.bits,
        args.max_modulus_product,
        args.max_transcript,
        args.samples_per_cell,
        args.max_scan,
    )
    args.out.write_text(json.dumps(data, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    write_summary(data, args.summary)
    print(f"wrote {args.out}")
    print(f"wrote {args.summary}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
