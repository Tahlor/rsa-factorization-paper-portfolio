#!/usr/bin/env python3
"""CPU-local schema and arithmetic precheck for P011 factor certificates."""

import argparse
import json
import math
import sys
from pathlib import Path


FORMAT = "p011-factor-certificate-v1"
VARIANTS = {
    "square_congruence_gcd_minus",
    "square_congruence_gcd_plus",
    "direct_product",
}


class ValidationError(Exception):
    pass


def require_object(value, path):
    if not isinstance(value, dict):
        raise ValidationError(f"{path}: expected object")
    return value


def require_bool(value, path):
    if not isinstance(value, bool):
        raise ValidationError(f"{path}: expected boolean")
    return value


def require_int(value, path):
    if isinstance(value, bool) or not isinstance(value, int):
        raise ValidationError(f"{path}: expected integer")
    if value < 0:
        raise ValidationError(f"{path}: expected natural-number integer")
    return value


def require_field(obj, field, path):
    if field not in obj:
        raise ValidationError(f"{path}.{field}: missing required field")
    return obj[field]


def require_equal(actual, expected, path):
    if actual != expected:
        raise ValidationError(f"{path}: expected {expected}, got {actual}")


def validate_common(cert):
    cert = require_object(cert, "certificate")
    fmt = require_field(cert, "format", "certificate")
    if fmt != FORMAT:
        raise ValidationError(f"certificate.format: expected {FORMAT!r}, got {fmt!r}")
    variant = require_field(cert, "variant", "certificate")
    if variant not in VARIANTS:
        raise ValidationError(f"certificate.variant: unsupported variant {variant!r}")
    n = require_int(require_field(cert, "N", "certificate"), "certificate.N")
    d = require_int(require_field(cert, "d", "certificate"), "certificate.d")
    bounds = require_object(
        require_field(cert, "strict_bounds", "certificate"),
        "certificate.strict_bounds",
    )
    one_lt_d = require_bool(
        require_field(bounds, "one_lt_d", "certificate.strict_bounds"),
        "certificate.strict_bounds.one_lt_d",
    )
    d_lt_n = require_bool(
        require_field(bounds, "d_lt_N", "certificate.strict_bounds"),
        "certificate.strict_bounds.d_lt_N",
    )
    if not one_lt_d:
        raise ValidationError("certificate.strict_bounds.one_lt_d: expected true")
    if not d_lt_n:
        raise ValidationError("certificate.strict_bounds.d_lt_N: expected true")
    if not (1 < d):
        raise ValidationError(f"strict bound failed: 1 < d is false for d={d}")
    if not (d < n):
        raise ValidationError(f"strict bound failed: d < N is false for d={d}, N={n}")
    return variant, n, d


def validate_square(cert, expected_variant, expected_branch):
    variant, n, d = validate_common(cert)
    require_equal(variant, expected_variant, "certificate.variant")
    x = require_int(require_field(cert, "x", "certificate"), "certificate.x")
    y = require_int(require_field(cert, "y", "certificate"), "certificate.y")
    branch = require_field(cert, "branch", "certificate")
    require_equal(branch, expected_branch, "certificate.branch")
    if n == 0:
        raise ValidationError("certificate.N: modulo by zero is undefined")

    congruence = require_object(
        require_field(cert, "congruence_mod_N", "certificate"),
        "certificate.congruence_mod_N",
    )
    lhs = require_int(
        require_field(congruence, "x_squared_mod_N", "certificate.congruence_mod_N"),
        "certificate.congruence_mod_N.x_squared_mod_N",
    )
    rhs = require_int(
        require_field(congruence, "y_squared_mod_N", "certificate.congruence_mod_N"),
        "certificate.congruence_mod_N.y_squared_mod_N",
    )
    require_equal(lhs, (x * x) % n, "certificate.congruence_mod_N.x_squared_mod_N")
    require_equal(rhs, (y * y) % n, "certificate.congruence_mod_N.y_squared_mod_N")
    if lhs != rhs:
        raise ValidationError(
            "certificate.congruence_mod_N: x_squared_mod_N and "
            "y_squared_mod_N are not equal"
        )

    gcd_equality = require_object(
        require_field(cert, "gcd_equality", "certificate"),
        "certificate.gcd_equality",
    )
    gcd_branch = require_field(gcd_equality, "branch", "certificate.gcd_equality")
    require_equal(gcd_branch, expected_branch, "certificate.gcd_equality.branch")
    gcd_value = require_int(
        require_field(gcd_equality, "value", "certificate.gcd_equality"),
        "certificate.gcd_equality.value",
    )
    if expected_branch == "minus":
        branch_input = max(x - y, 0)
    else:
        branch_input = x + y
    computed_gcd = math.gcd(branch_input, n)
    require_equal(gcd_value, computed_gcd, "certificate.gcd_equality.value")
    require_equal(d, computed_gcd, "certificate.d")


def validate_direct_product(cert):
    variant, n, d = validate_common(cert)
    require_equal(variant, "direct_product", "certificate.variant")
    e = require_int(require_field(cert, "e", "certificate"), "certificate.e")
    product = require_object(
        require_field(cert, "product_equality", "certificate"),
        "certificate.product_equality",
    )
    d_times_e = require_int(
        require_field(product, "d_times_e", "certificate.product_equality"),
        "certificate.product_equality.d_times_e",
    )
    product_n = require_int(
        require_field(product, "N", "certificate.product_equality"),
        "certificate.product_equality.N",
    )
    require_equal(d_times_e, d * e, "certificate.product_equality.d_times_e")
    require_equal(product_n, n, "certificate.product_equality.N")
    require_equal(d * e, n, "certificate.product_equality")


def validate_certificate(cert):
    variant = require_field(require_object(cert, "certificate"), "variant", "certificate")
    if variant == "square_congruence_gcd_minus":
        validate_square(cert, variant, "minus")
    elif variant == "square_congruence_gcd_plus":
        validate_square(cert, variant, "plus")
    elif variant == "direct_product":
        validate_direct_product(cert)
    else:
        validate_common(cert)


def iter_cases(document, source):
    if isinstance(document, dict) and "cases" in document:
        cases = document["cases"]
        if not isinstance(cases, list):
            raise ValidationError(f"{source}: cases must be a list")
        for index, case in enumerate(cases):
            case = require_object(case, f"{source}.cases[{index}]")
            name = case.get("name", f"case_{index}")
            expected = case.get("expected", "accept")
            if expected not in {"accept", "reject"}:
                raise ValidationError(
                    f"{source}.cases[{index}].expected: expected accept or reject"
                )
            if "certificate" not in case:
                raise ValidationError(f"{source}.cases[{index}].certificate: missing")
            yield name, expected, case.get("expected_error_contains"), case["certificate"]
    elif isinstance(document, list):
        for index, cert in enumerate(document):
            yield f"case_{index}", "accept", None, cert
    else:
        yield Path(source).stem, "accept", None, document


def run_case(name, expected, expected_error_contains, cert):
    try:
        validate_certificate(cert)
        accepted = True
        error = ""
    except ValidationError as exc:
        accepted = False
        error = str(exc)

    if expected == "accept" and accepted:
        return True, "ACCEPT", ""
    if expected == "reject" and not accepted:
        if expected_error_contains and expected_error_contains not in error:
            return (
                False,
                "REJECT",
                f"expected error containing {expected_error_contains!r}, got {error!r}",
            )
        return True, "REJECT", error
    if expected == "accept":
        return False, "REJECT", error
    return False, "ACCEPT", "expected rejection, but certificate was accepted"


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Validate P011 JSON certificate fixtures with CPU arithmetic."
    )
    parser.add_argument("paths", nargs="+", help="certificate or fixture JSON files")
    args = parser.parse_args(argv)

    failures = 0
    accepted = 0
    rejected = 0
    for raw_path in args.paths:
        path = Path(raw_path)
        with path.open("r", encoding="utf-8") as handle:
            document = json.load(handle)
        for name, expected, expected_error_contains, cert in iter_cases(document, raw_path):
            ok, outcome, detail = run_case(name, expected, expected_error_contains, cert)
            if outcome == "ACCEPT":
                accepted += 1
            else:
                rejected += 1
            status = "PASS" if ok else "FAIL"
            line = f"{status} {path.name}:{name}: {outcome}"
            if detail:
                line += f" ({detail})"
            print(line)
            if not ok:
                failures += 1

    print(f"summary: accepted={accepted} rejected={rejected} failures={failures}")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())

