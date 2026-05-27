#!/usr/bin/env python3
"""Exact public-N schoolbook carry-prefix branch counter.

The counter intentionally uses only N, balanced bit-length bounds, odd-factor
constraints, and top-bit constraints while traversing. Generated factors are
kept solely for sample construction and post-run singleton agreement checks.
"""

from __future__ import annotations

import argparse
import json
import random
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable


DEFAULT_BITS = (24, 32, 40, 48)
DEFAULT_SAMPLES_PER_SIZE = 2
DEFAULT_MAX_LIVE_STATES = 250_000
DEFAULT_MAX_ACCEPTED_TRANSITIONS = 5_000_000


@dataclass(frozen=True)
class Sample:
    total_bits: int
    sample_id: str
    seed: int
    p: int
    q: int

    @property
    def n(self) -> int:
        return self.p * self.q

    @property
    def factor_bits(self) -> int:
        return self.total_bits // 2


def is_prime(n: int) -> bool:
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

    # Deterministic for n < 2^64, far above the generated sample range.
    for a in (2, 3, 5, 7, 11, 13, 17):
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
    assert bits >= 3
    low_bit = 1 << (bits - 1)
    while True:
        candidate = low_bit | rng.getrandbits(bits - 1) | 1
        if is_prime(candidate):
            return candidate


def make_sample(total_bits: int, sample_index: int) -> Sample:
    if total_bits % 2:
        raise ValueError("only even total bit sizes are supported")
    factor_bits = total_bits // 2
    seed = 21_000_000 + total_bits * 100 + sample_index
    rng = random.Random(seed)
    while True:
        p = random_prime(rng, factor_bits)
        q = random_prime(rng, factor_bits)
        if p == q:
            continue
        n = p * q
        if n.bit_length() == total_bits:
            return Sample(
                total_bits=total_bits,
                sample_id=f"bits{total_bits}_sample{sample_index}",
                seed=seed,
                p=p,
                q=q,
            )


def bit(n: int, index: int) -> int:
    return (n >> index) & 1


def allowed_bit_values(index: int, width: int) -> tuple[int, ...]:
    if index == 0 or index == width - 1:
        return (1,)
    return (0, 1)


def column_product_sum(p_mask: int, q_mask: int, width: int, column: int) -> int:
    start = max(0, column - (width - 1))
    stop = min(width - 1, column)
    total = 0
    for i in range(start, stop + 1):
        total += bit(p_mask, i) * bit(q_mask, column - i)
    return total


def domains_from_states(
    states: Iterable[tuple[int, int, int]], width: int, assigned_prefix_len: int
) -> dict[str, list[list[int]]]:
    p_domains: list[set[int]] = [set() for _ in range(width)]
    q_domains: list[set[int]] = [set() for _ in range(width)]
    seen = False
    for p_mask, q_mask, _carry in states:
        seen = True
        for i in range(width):
            if i < assigned_prefix_len:
                p_domains[i].add(bit(p_mask, i))
                q_domains[i].add(bit(q_mask, i))
    if not seen:
        return {"p": [[] for _ in range(width)], "q": [[] for _ in range(width)]}
    for domains in (p_domains, q_domains):
        for i, values in enumerate(domains):
            if values:
                continue
            values.update(allowed_bit_values(i, width))
    return {
        "p": [sorted(values) for values in p_domains],
        "q": [sorted(values) for values in q_domains],
    }


def forced_stats(domains: dict[str, list[list[int]]], width: int) -> dict[str, object]:
    total_slots = 2 * width
    public_slots = {0, width - 1}
    forced_all = 0
    forced_nonpublic = 0
    nonpublic_total = 2 * (width - len(public_slots))
    forced_positions: list[str] = []
    for label in ("p", "q"):
        for index, values in enumerate(domains[label]):
            if len(values) == 1:
                forced_all += 1
                forced_positions.append(f"{label}{index}={values[0]}")
                if index not in public_slots:
                    forced_nonpublic += 1
    return {
        "forced_bit_count_all": forced_all,
        "forced_bit_fraction_all": forced_all / total_slots if total_slots else 0.0,
        "forced_bit_count_nonpublic": forced_nonpublic,
        "forced_bit_fraction_nonpublic": (
            forced_nonpublic / nonpublic_total if nonpublic_total else 0.0
        ),
        "forced_positions": forced_positions,
    }


def singleton_agreement(
    domains: dict[str, list[list[int]]], true_p: int, true_q: int, width: int
) -> dict[str, object]:
    checked = 0
    mismatches: list[str] = []
    for label, true_value in (("p", true_p), ("q", true_q)):
        for index, values in enumerate(domains[label]):
            if len(values) == 1:
                checked += 1
                if values[0] != bit(true_value, index):
                    mismatches.append(f"{label}{index}: inferred {values[0]} true {bit(true_value, index)}")
    return {
        "checked_singletons": checked,
        "singleton_mismatches": mismatches,
        "all_inferred_singletons_agree_with_true_factor": not mismatches,
    }


def width1_baseline(width: int, n: int) -> dict[str, int]:
    # Column 1 is the only nontrivial single-column constraint that depends
    # only on public N plus the known odd low bits and carry from column 0.
    column1_options = 0
    for p1 in allowed_bit_values(1, width):
        for q1 in allowed_bit_values(1, width):
            total = p1 + q1
            if total % 2 == bit(n, 1):
                column1_options += 1
    bound_only = 1 << (2 * max(width - 2, 0))
    return {
        "width1_column1_options": column1_options,
        "width1_bound_only_labeled_assignments": bound_only,
    }


def naive_balanced_split_count(width: int) -> int:
    return 1 << (2 * max(width - 2, 0))


def count_branches(
    sample: Sample,
    max_live_states: int,
    max_accepted_transitions: int,
) -> dict[str, object]:
    width = sample.factor_bits
    n = sample.n
    states: list[tuple[int, int, int]] = [(0, 0, 0)]
    live_states_by_column: list[dict[str, int]] = []
    contradiction_count = 0
    candidate_transitions = 0
    accepted_transitions = 0
    cutoff_reason: str | None = None
    columns_processed = 0
    started = time.perf_counter()

    for column in range(2 * width):
        next_states: list[tuple[int, int, int]] = []
        if column < width:
            p_options = allowed_bit_values(column, width)
            q_options = allowed_bit_values(column, width)
        else:
            p_options = (None,)
            q_options = (None,)

        for p_mask, q_mask, carry in states:
            for p_value in p_options:
                for q_value in q_options:
                    candidate_transitions += 1
                    candidate_p = p_mask
                    candidate_q = q_mask
                    if p_value is not None:
                        candidate_p |= p_value << column
                    if q_value is not None:
                        candidate_q |= q_value << column

                    column_total = column_product_sum(candidate_p, candidate_q, width, column) + carry
                    if column_total & 1 != bit(n, column):
                        contradiction_count += 1
                        continue
                    next_carry = column_total >> 1
                    if column == 2 * width - 1 and next_carry != 0:
                        contradiction_count += 1
                        continue
                    accepted_transitions += 1
                    next_states.append((candidate_p, candidate_q, next_carry))

        columns_processed = column + 1
        live_states_by_column.append(
            {
                "column": column,
                "live_states_after_column": len(next_states),
                "accepted_transitions_cumulative": accepted_transitions,
                "contradictions_cumulative": contradiction_count,
            }
        )
        states = next_states
        if not states:
            cutoff_reason = "contradiction_exhausted"
            break
        if len(states) > max_live_states:
            cutoff_reason = f"live_state_cutoff>{max_live_states}"
            break
        if accepted_transitions > max_accepted_transitions:
            cutoff_reason = f"accepted_transition_cutoff>{max_accepted_transitions}"
            break

    elapsed = time.perf_counter() - started
    complete = cutoff_reason is None and columns_processed == 2 * width
    assigned_prefix_len = min(columns_processed, width)
    domains = domains_from_states(states, width, assigned_prefix_len)
    forced = forced_stats(domains, width)
    agreement = singleton_agreement(domains, sample.p, sample.q, width)
    leaf_assignments = len(states)
    if complete:
        exact_factor_pairs = sorted((p_mask, q_mask) for p_mask, q_mask, _carry in states)
        expected_pairs = sorted(((sample.p, sample.q), (sample.q, sample.p)))
        exact_solution_check = exact_factor_pairs == expected_pairs
        branch_count_kind = "exact_accepted_transition_count"
    else:
        exact_solution_check = None
        branch_count_kind = "accepted_transition_lower_bound_at_cutoff"

    return {
        "total_bits": sample.total_bits,
        "sample_id": sample.sample_id,
        "seed": sample.seed,
        "N": n,
        "factor_bit_length_bounds": {"p_bits": width, "q_bits": width},
        "public_constraints": {
            "odd_factors": True,
            "top_bits_set": True,
            "balanced_equal_bit_lengths": True,
        },
        "branch_count": accepted_transitions,
        "branch_count_kind": branch_count_kind,
        "candidate_transition_count": candidate_transitions,
        "contradiction_count": contradiction_count,
        "runtime_seconds": elapsed,
        "completed_all_columns": complete,
        "columns_processed": columns_processed,
        "cutoff_reason": cutoff_reason,
        "leaf_or_live_state_count": leaf_assignments,
        "live_states_by_column": live_states_by_column,
        "forced_bit_domains": domains,
        **forced,
        **agreement,
        "exact_solution_pairs_match_generated_factors_when_complete": exact_solution_check,
        "width1_baseline": width1_baseline(width, n),
        "naive_balanced_split_labeled_assignments": naive_balanced_split_count(width),
    }


def run_self_test() -> None:
    sample = Sample(total_bits=8, sample_id="self_test_11x13", seed=0, p=11, q=13)
    row = count_branches(sample, max_live_states=10_000, max_accepted_transitions=100_000)
    assert row["completed_all_columns"], row
    assert row["leaf_or_live_state_count"] == 2, row
    assert row["exact_solution_pairs_match_generated_factors_when_complete"] is True, row
    assert row["all_inferred_singletons_agree_with_true_factor"] is True, row
    regenerated = make_sample(24, 0)
    assert regenerated.n.bit_length() == 24
    assert regenerated.p.bit_length() == 12
    assert regenerated.q.bit_length() == 12
    print("self-test passed")


def parse_bits(value: str) -> list[int]:
    return [int(part.strip()) for part in value.split(",") if part.strip()]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true", help="run deterministic internal checks")
    parser.add_argument("--bits", default=",".join(str(v) for v in DEFAULT_BITS))
    parser.add_argument("--samples-per-size", type=int, default=DEFAULT_SAMPLES_PER_SIZE)
    parser.add_argument("--max-live-states", type=int, default=DEFAULT_MAX_LIVE_STATES)
    parser.add_argument(
        "--max-accepted-transitions",
        type=int,
        default=DEFAULT_MAX_ACCEPTED_TRANSITIONS,
    )
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    if args.self_test:
        run_self_test()
        return

    rows = []
    for total_bits in parse_bits(args.bits):
        for sample_index in range(args.samples_per_size):
            sample = make_sample(total_bits, sample_index)
            rows.append(
                count_branches(
                    sample,
                    max_live_states=args.max_live_states,
                    max_accepted_transitions=args.max_accepted_transitions,
                )
            )

    payload = {
        "schema_version": 1,
        "method": "labeled schoolbook carry-prefix branch counter using public N and balanced bit-length bounds",
        "parameters": {
            "bits": parse_bits(args.bits),
            "samples_per_size": args.samples_per_size,
            "max_live_states": args.max_live_states,
            "max_accepted_transitions": args.max_accepted_transitions,
        },
        "rows": rows,
    }
    text = json.dumps(payload, indent=2, sort_keys=True)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(text + "\n", encoding="utf-8")
    else:
        print(text)


if __name__ == "__main__":
    main()
