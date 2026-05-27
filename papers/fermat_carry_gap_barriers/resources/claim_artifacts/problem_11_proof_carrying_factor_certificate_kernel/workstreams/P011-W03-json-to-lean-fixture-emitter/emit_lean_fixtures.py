#!/usr/bin/env python3
"""Emit P011 W02 JSON fixture cases as Lean examples for the W01 kernel."""

from __future__ import annotations

import argparse
import importlib.util
import json
import re
import sys
from pathlib import Path


FORMAT = "p011-factor-certificate-v1"
SUPPORTED_VARIANTS = {
    "square_congruence_gcd_minus",
    "square_congruence_gcd_plus",
    "direct_product",
}


class EmitError(Exception):
    pass


def repository_paths() -> tuple[Path, Path]:
    script = Path(__file__).resolve()
    problem_dir = script.parents[2]
    validator = problem_dir / "workstreams" / "P011-W02-certificate-format-spec" / "validate_certificates.py"
    kernel = problem_dir / "workstreams" / "P011-W01-factor-certificate-kernel" / "factor_certificate_kernel.lean"
    return validator, kernel


def load_validator(path: Path):
    spec = importlib.util.spec_from_file_location("p011_w02_validator", path)
    if spec is None or spec.loader is None:
        raise EmitError(f"could not load validator module from {path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def load_cases(path: Path, validator) -> list[tuple[str, dict]]:
    with path.open("r", encoding="utf-8") as handle:
        document = json.load(handle)

    cases: list[tuple[str, dict]] = []
    for name, expected, _expected_error_contains, cert in validator.iter_cases(document, str(path)):
        if expected != "accept":
            raise EmitError(f"{path.name}:{name}: expected value {expected!r} is not emit-ready")
        variant = cert.get("variant") if isinstance(cert, dict) else None
        if variant not in SUPPORTED_VARIANTS:
            raise EmitError(f"{path.name}:{name}: unsupported variant {variant!r}")
        if cert.get("format") != FORMAT:
            raise EmitError(f"{path.name}:{name}: unsupported format {cert.get('format')!r}")
        try:
            validator.validate_certificate(cert)
        except validator.ValidationError as exc:
            raise EmitError(f"{path.name}:{name}: validator rejected certificate: {exc}") from exc
        cases.append((str(name), cert))

    if not cases:
        raise EmitError(f"{path.name}: no accepted cases to emit")
    return cases


def lean_name(raw: str, index: int) -> str:
    cleaned = re.sub(r"[^A-Za-z0-9_]", "_", raw)
    cleaned = re.sub(r"_+", "_", cleaned).strip("_")
    if not cleaned or cleaned[0].isdigit():
        cleaned = f"case_{index}_{cleaned}"
    return cleaned


def emit_square(name: str, cert: dict) -> list[str]:
    n = cert["N"]
    x = cert["x"]
    y = cert["y"]
    d = cert["d"]
    variant = cert["variant"]
    if variant == "square_congruence_gcd_minus":
        theorem = "squareCongruenceGcdMinusFactor"
    elif variant == "square_congruence_gcd_plus":
        theorem = "squareCongruenceGcdPlusFactor"
    else:
        raise EmitError(f"{name}: not a square-congruence variant")
    return [
        f"-- Fixture {name}: {variant}",
        f"example : NontrivialFactor {n} {d} := by",
        "  simpa using",
        f"    ({theorem} (N := {n}) (x := {x}) (y := {y})",
        "      (by rfl) (by decide) (by decide))",
        "",
    ]


def emit_direct(name: str, cert: dict) -> list[str]:
    n = cert["N"]
    d = cert["d"]
    e = cert["e"]
    return [
        f"-- Fixture {name}: direct_product",
        f"example : NontrivialFactor {n} {d} := by",
        f"  exact directProductFactor (N := {n}) (d := {d}) (e := {e})",
        "    (by decide) (by decide) (by decide)",
        "",
    ]


def emit_lean(cases: list[tuple[str, dict]], source: Path, kernel: Path) -> str:
    kernel_text = kernel.read_text(encoding="utf-8").rstrip()
    lines = [
        "/-!",
        "Generated P011-W03 Lean fixture file.",
        "",
        f"Source fixture set: {source.as_posix()}",
        f"Prepended kernel: {kernel.as_posix()}",
        "The Python emitter and JSON validator are precheck tools only; the",
        "examples below are checked by Lean against the W01 theorem boundary.",
        "-/",
        "",
        kernel_text,
        "",
        "/- Generated examples from accepted W02 fixture cases. -/",
        "",
    ]
    for index, (raw_name, cert) in enumerate(cases):
        name = lean_name(raw_name, index)
        variant = cert["variant"]
        if variant in {"square_congruence_gcd_minus", "square_congruence_gcd_plus"}:
            lines.extend(emit_square(name, cert))
        elif variant == "direct_product":
            lines.extend(emit_direct(name, cert))
        else:
            raise EmitError(f"{raw_name}: unsupported variant {variant!r}")
    return "\n".join(lines).rstrip() + "\n"


def main(argv: list[str] | None = None) -> int:
    default_validator, default_kernel = repository_paths()
    parser = argparse.ArgumentParser(
        description="Emit accepted P011 W02 fixture cases as Lean examples."
    )
    parser.add_argument("--valid", required=True, help="W02 fixture-set JSON")
    parser.add_argument("--output", required=True, help="Lean file to write")
    parser.add_argument("--validator", default=str(default_validator), help="W02 validator path")
    parser.add_argument("--kernel", default=str(default_kernel), help="W01 Lean kernel path")
    args = parser.parse_args(argv)

    source = Path(args.valid)
    output = Path(args.output)
    validator_path = Path(args.validator)
    kernel_path = Path(args.kernel)

    try:
        validator = load_validator(validator_path)
        cases = load_cases(source, validator)
        lean_text = emit_lean(cases, source, kernel_path)
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(lean_text, encoding="utf-8")
    except (OSError, json.JSONDecodeError, EmitError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    print(f"emitted {len(cases)} Lean examples to {output}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
