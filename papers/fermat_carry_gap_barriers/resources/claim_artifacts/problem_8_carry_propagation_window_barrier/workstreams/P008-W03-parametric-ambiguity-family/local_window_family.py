#!/usr/bin/env python3
"""Exact local schoolbook-window checker for the P008-W03 ambiguity family.

The artifact is intentionally local: it checks listed multiplication columns
and carry sequences only.  It does not solve a global factoring instance.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any, Dict, Iterable, List, Sequence, Tuple


WORK_ORDER_ID = "P008-W03-parametric-ambiguity-family"
RULE_NAME = "WECP-w local schoolbook window"
DEFAULT_OUTPUT = Path(__file__).with_name("family_table.json")
W02_WITNESS_TABLE = (
    Path(__file__).parents[2]
    / "workstreams"
    / "P008-W02-finite-window-ambiguity-note"
    / "witness_table.json"
)


def bits_of_value(value: int, width: int) -> List[int]:
    return [(value >> idx) & 1 for idx in range(width)]


def family_bits(width: int) -> Dict[str, List[int]]:
    """Return the compact family that extends the W02 low-column witnesses.

    Completion A is (1 + 4 + 16) * 1, truncated to the width.
    Completion B is (1 + 2 + 4) * (1 + 2), truncated to the width.
    Both products have identical lower-width bits: the low bits of 21.
    """

    if width < 2:
        raise ValueError("width must be at least 2")
    return {
        "product_bits": bits_of_value(21, width),
        "a_p_bits": [1 if idx in (0, 2, 4) else 0 for idx in range(width)],
        "a_q_bits": [1 if idx == 0 else 0 for idx in range(width)],
        "b_p_bits": [1 if idx in (0, 1, 2) else 0 for idx in range(width)],
        "b_q_bits": [1 if idx in (0, 1) else 0 for idx in range(width)],
    }


def terms_for_column(k: int) -> List[Tuple[int, int]]:
    return [(idx, k - idx) for idx in range(k + 1)]


def convolution_sum(p_bits: Sequence[int], q_bits: Sequence[int], k: int) -> int:
    return sum(p_bits[i] * q_bits[k - i] for i in range(k + 1))


def derive_carry_sequence(
    width: int, product_bits: Sequence[int], p_bits: Sequence[int], q_bits: Sequence[int]
) -> List[int]:
    carry = 0
    carries = [carry]
    for k in range(width):
        total = carry + convolution_sum(p_bits, q_bits, k)
        if total % 2 != product_bits[k]:
            raise ValueError(
                f"column {k} has total parity {total % 2}, expected {product_bits[k]}"
            )
        carry = total // 2
        carries.append(carry)
    return carries


def column_checks(
    width: int,
    product_bits: Sequence[int],
    p_bits: Sequence[int],
    q_bits: Sequence[int],
    carry_sequence: Sequence[int],
) -> List[Dict[str, int]]:
    if len(product_bits) != width:
        raise ValueError("product bit pattern length must equal width")
    if len(p_bits) != width or len(q_bits) != width:
        raise ValueError("factor-bit assignment lengths must equal width")
    if len(carry_sequence) != width + 1:
        raise ValueError("carry sequence length must equal width + 1")

    checks: List[Dict[str, int]] = []
    for k in range(width):
        conv = convolution_sum(p_bits, q_bits, k)
        total = carry_sequence[k] + conv
        expected = product_bits[k] + 2 * carry_sequence[k + 1]
        if total != expected:
            raise ValueError(
                "failed column equation at "
                f"k={k}: carry_in {carry_sequence[k]} + sum {conv} = {total}, "
                f"but N_k + 2*carry_out = {expected}"
            )
        checks.append(
            {
                "k": k,
                "carry_in": carry_sequence[k],
                "convolution_sum": conv,
                "total": total,
                "N_bit": product_bits[k],
                "carry_out": carry_sequence[k + 1],
            }
        )
    return checks


def local_bits(prefix: str, bits: Sequence[int]) -> Dict[str, int]:
    return {f"{prefix}{idx}": bit for idx, bit in enumerate(bits)}


def completion_record(
    width: int,
    product_bits: Sequence[int],
    p_bits: Sequence[int],
    q_bits: Sequence[int],
    carry_sequence: Sequence[int],
) -> Dict[str, Any]:
    checks = column_checks(width, product_bits, p_bits, q_bits, carry_sequence)
    bits = local_bits("p", p_bits)
    bits.update(local_bits("q", q_bits))
    return {
        "p_bits": list(p_bits),
        "q_bits": list(q_bits),
        "local_bits": bits,
        "carry_sequence": list(carry_sequence),
        "boundary_carries": {"left": carry_sequence[0], "right": carry_sequence[-1]},
        "column_checks": checks,
    }


def differing_factor_bits(a: Dict[str, int], b: Dict[str, int]) -> List[Dict[str, int]]:
    return [
        {"bit": key, "completion_a": a[key], "completion_b": b[key]}
        for key in sorted(a)
        if a[key] != b[key]
    ]


def product_columns(width: int, product_bits: Sequence[int]) -> List[Dict[str, Any]]:
    rows: List[Dict[str, Any]] = []
    for k in range(width):
        rows.append(
            {
                "k": k,
                "N_bit": product_bits[k],
                "terms": [f"p{i}*q{j}" for i, j in terms_for_column(k)],
            }
        )
    return rows


def verify_pair(
    width: int,
    product_bits: Sequence[int],
    a_p_bits: Sequence[int],
    a_q_bits: Sequence[int],
    a_carries: Sequence[int],
    b_p_bits: Sequence[int],
    b_q_bits: Sequence[int],
    b_carries: Sequence[int],
) -> Dict[str, Any]:
    a = completion_record(width, product_bits, a_p_bits, a_q_bits, a_carries)
    b = completion_record(width, product_bits, b_p_bits, b_q_bits, b_carries)
    diffs = differing_factor_bits(a["local_bits"], b["local_bits"])
    if not diffs:
        raise ValueError("the two completions do not differ on any local factor bit")
    return {
        "width": width,
        "window_start": 0,
        "window_end": width - 1,
        "product_bits": list(product_bits),
        "product_value_mod_2w": sum(bit << idx for idx, bit in enumerate(product_bits)),
        "product_columns": product_columns(width, product_bits),
        "compatible_completion_count_certified": 2,
        "completion_a": a,
        "completion_b": b,
        "differing_factor_bits": diffs,
    }


def family_record(width: int) -> Dict[str, Any]:
    bits = family_bits(width)
    a_carries = derive_carry_sequence(
        width, bits["product_bits"], bits["a_p_bits"], bits["a_q_bits"]
    )
    b_carries = derive_carry_sequence(
        width, bits["product_bits"], bits["b_p_bits"], bits["b_q_bits"]
    )
    record = verify_pair(
        width,
        bits["product_bits"],
        bits["a_p_bits"],
        bits["a_q_bits"],
        a_carries,
        bits["b_p_bits"],
        bits["b_q_bits"],
        b_carries,
    )
    record["family_formula"] = {
        "completion_a": "p_i=1 for i in {0,2,4} within the window; q_0=1; all other local bits 0",
        "completion_b": "p_i=1 for i in {0,1,2} within the window; q_i=1 for i in {0,1}; all other local bits 0",
        "public_product_bits": "N_k is the kth low bit of 21",
    }
    return record


def parse_widths(text: str) -> List[int]:
    widths = [int(part) for part in text.split(",") if part.strip()]
    if not widths:
        raise ValueError("at least one width is required")
    return widths


def parse_bits(text: str, expected_width: int, name: str) -> List[int]:
    parts = [part.strip() for part in text.replace(",", " ").split() if part.strip()]
    bits = [int(part) for part in parts]
    if len(bits) != expected_width:
        raise ValueError(f"{name} must contain exactly {expected_width} bits")
    if any(bit not in (0, 1) for bit in bits):
        raise ValueError(f"{name} must contain only 0 or 1")
    return bits


def parse_carries(text: str, expected_width: int, name: str) -> List[int]:
    parts = [part.strip() for part in text.replace(",", " ").split() if part.strip()]
    carries = [int(part) for part in parts]
    if len(carries) != expected_width + 1:
        raise ValueError(f"{name} must contain exactly width + 1 carries")
    if any(carry < 0 for carry in carries):
        raise ValueError(f"{name} must contain nonnegative carries")
    return carries


def load_candidate(path: Path) -> Dict[str, Any]:
    with path.open("r", encoding="utf-8") as handle:
        candidate = json.load(handle)
    width = int(candidate["width"])
    product_bits = candidate["product_bits"]
    a = candidate["completion_a"]
    b = candidate["completion_b"]
    return verify_pair(
        width,
        product_bits,
        a["p_bits"],
        a["q_bits"],
        a["carry_sequence"],
        b["p_bits"],
        b["q_bits"],
        b["carry_sequence"],
    )


def load_w02_selected_by_width() -> Dict[int, Dict[str, Any]]:
    if not W02_WITNESS_TABLE.exists():
        return {}
    with W02_WITNESS_TABLE.open("r", encoding="utf-8") as handle:
        data = json.load(handle)
    return {int(row["window_width"]): row for row in data["selected_witnesses"]}


def assert_matches_w02_prefixes() -> None:
    selected = load_w02_selected_by_width()
    for width in (2, 3, 4):
        if width not in selected:
            continue
        generated = family_record(width)
        source = selected[width]
        for side in ("completion_a", "completion_b"):
            if generated[side]["local_bits"] != source[side]["local_bits"]:
                raise AssertionError(f"width {width} {side} local bits differ from W02")
            if generated[side]["carry_sequence"] != source[side]["carry_sequence"]:
                raise AssertionError(f"width {width} {side} carries differ from W02")
        if generated["product_bits"] != [col["N_bit"] for col in source["product_columns"]]:
            raise AssertionError(f"width {width} product bits differ from W02")


def run_self_test() -> None:
    for width in range(2, 11):
        record = family_record(width)
        assert record["differing_factor_bits"], width

    bad = family_bits(5)
    bad_bits = list(bad["product_bits"])
    bad_bits[3] ^= 1
    try:
        verify_pair(
            5,
            bad_bits,
            bad["a_p_bits"],
            bad["a_q_bits"],
            [0, 0, 0, 0, 0, 0],
            bad["b_p_bits"],
            bad["b_q_bits"],
            [0, 0, 1, 1, 1, 0],
        )
    except ValueError:
        pass
    else:
        raise AssertionError("invalid product-bit pattern unexpectedly verified")

    assert_matches_w02_prefixes()


def result_document(widths: Iterable[int]) -> Dict[str, Any]:
    width_records = [family_record(width) for width in widths]
    return {
        "work_order_id": WORK_ORDER_ID,
        "rule": RULE_NAME,
        "scope": (
            "Exact local schoolbook multiplication windows only. This verifies "
            "two compatible local completions per listed width and does not "
            "claim global factor recovery, global non-uniqueness, SAT/SMT "
            "behavior, Coppersmith side information, GNFS behavior, or a "
            "practical RSA break."
        ),
        "family_summary": (
            "For every checked width w>=2, use the lower w product bits of 21. "
            "Completion A is the truncated local bit pattern p=1+4+16, q=1. "
            "Completion B is p=1+2+4, q=1+2. The products are congruent modulo "
            "2^w, so the same public columns admit both local completions."
        ),
        "widths": width_records,
    }


def write_result(widths: Iterable[int], output: Path) -> None:
    document = result_document(widths)
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("w", encoding="utf-8") as handle:
        json.dump(document, handle, indent=2, sort_keys=False)
        handle.write("\n")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true", help="run exact checker self-tests")
    parser.add_argument("--widths", help="comma-separated widths for the family table")
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT, help="JSON output path")
    parser.add_argument("--candidate-json", type=Path, help="verify a candidate JSON record")
    parser.add_argument("--width", type=int, help="manual candidate width")
    parser.add_argument("--product-bits", help="manual product bits, low bit first")
    parser.add_argument("--a-p-bits", help="manual completion A p bits, low bit first")
    parser.add_argument("--a-q-bits", help="manual completion A q bits, low bit first")
    parser.add_argument("--a-carries", help="manual completion A carry sequence")
    parser.add_argument("--b-p-bits", help="manual completion B p bits, low bit first")
    parser.add_argument("--b-q-bits", help="manual completion B q bits, low bit first")
    parser.add_argument("--b-carries", help="manual completion B carry sequence")
    args = parser.parse_args()

    if args.self_test:
        run_self_test()
        print("self-test: passed")

    if args.candidate_json:
        load_candidate(args.candidate_json)
        print(f"candidate-json: verified {args.candidate_json}")

    manual_fields = (
        args.width,
        args.product_bits,
        args.a_p_bits,
        args.a_q_bits,
        args.a_carries,
        args.b_p_bits,
        args.b_q_bits,
        args.b_carries,
    )
    if any(value is not None for value in manual_fields):
        if not all(value is not None for value in manual_fields):
            raise SystemExit("manual verification requires all manual candidate fields")
        width = args.width
        verify_pair(
            width,
            parse_bits(args.product_bits, width, "product-bits"),
            parse_bits(args.a_p_bits, width, "a-p-bits"),
            parse_bits(args.a_q_bits, width, "a-q-bits"),
            parse_carries(args.a_carries, width, "a-carries"),
            parse_bits(args.b_p_bits, width, "b-p-bits"),
            parse_bits(args.b_q_bits, width, "b-q-bits"),
            parse_carries(args.b_carries, width, "b-carries"),
        )
        print(f"manual-candidate: verified width {width}")

    if args.widths:
        widths = parse_widths(args.widths)
        write_result(widths, args.output)
        print(f"wrote {args.output}")

    if not any((args.self_test, args.candidate_json, args.widths, any(value is not None for value in manual_fields))):
        parser.print_help()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
