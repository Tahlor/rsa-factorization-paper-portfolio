#!/usr/bin/env python3
"""Replay the compact P072 denominator-free CFRAC equivalence fixture."""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import time
from collections import Counter
from dataclasses import dataclass
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[3]
PROBLEM = ROOT / "problem_72_cfrac_denominator_free_equivalence_gate"
WORKSTREAM = PROBLEM / "workstreams" / "P072-W01-denominator-free-equivalence-gate"
RESULT_PATH = WORKSTREAM / "p072_denominator_free_gate_result.json"
LEAN_PATH = WORKSTREAM / "denominator_free_aggregate.lean"
RESULT_NOTE_PATH = WORKSTREAM / "RESULT.md"
MANIFEST_PATH = PROBLEM / "artifacts" / "manifest.json"

P059_FIXTURE_PATH = (
    ROOT
    / "problem_59_cfrac_certificate_linter_formal_gate"
    / "workstreams"
    / "P059-W01-cfrac-certificate-linter-fixtures"
    / "cfrac_certificate_linter_fixtures.json"
)
P014_W02_JSON = (
    ROOT
    / "problem_14_continued_fraction_square_relation_barrier"
    / "workstreams"
    / "P014-W02-optimized-cfrac-benchmark"
    / "optimized_cfrac_results.json"
)
P014_W03_JSON = (
    ROOT
    / "problem_14_continued_fraction_square_relation_barrier"
    / "workstreams"
    / "P014-W03-cfrac-certificate-check"
    / "cfrac_certificate_result.json"
)
P014_W04_JSON = (
    ROOT
    / "problem_14_continued_fraction_square_relation_barrier"
    / "workstreams"
    / "P014-W04-cfrac-y-construction-correction"
    / "cfrac_y_correction_result.json"
)

WORK_ORDER_ID = "P072-W01-denominator-free-equivalence-gate"
ACCEPTED_FIXTURE_ID = "w04_compact_repair_32-0_factor_recovery_sample_0"
REJECTED_FIXTURE_ID = "w03_original_malformed_32-0_factor_recovery_sample_0"
REJECT = "reject"
ACCEPT = "accept"
REASON_ACCEPT = "ACCEPT"
REASON_SQUARE_MISMATCH = "SQUARE_CONGRUENCE_MISMATCH"
REASON_MISSING_FIELD = "MISSING_FIELD"
REASON_BAD_BRANCH = "BAD_BRANCH"
REASON_GCD_EQUALITY_MISMATCH = "GCD_EQUALITY_MISMATCH"
REASON_DECLARED_GCD_MISMATCH = "DECLARED_GCD_MISMATCH"
REASON_STRICT_BOUNDS = "STRICT_NONTRIVIAL_BOUNDS"
FORMAT = "p011-factor-certificate-v1"
FACTOR_BASE_BOUND = 97


@dataclass(frozen=True)
class Accumulator:
    x_mod_n: int
    signed_exponents: tuple[int, ...]
    relation_count: int
    first_index: int
    last_index: int
    rows: tuple[dict[str, Any], ...]

    def merged(self, other: "Accumulator", n: int) -> "Accumulator":
        return Accumulator(
            x_mod_n=(self.x_mod_n * other.x_mod_n) % n,
            signed_exponents=tuple(
                left + right
                for left, right in zip(self.signed_exponents, other.signed_exponents)
            ),
            relation_count=self.relation_count + other.relation_count,
            first_index=min(self.first_index, other.first_index),
            last_index=max(self.last_index, other.last_index),
            rows=self.rows + other.rows,
        )


@dataclass(frozen=True)
class PivotRecord:
    mask: int
    accumulator: Accumulator


def rel(path: Path) -> str:
    return path.resolve().relative_to(ROOT).as_posix()


def read_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path: Path, payload: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def primes_to(limit: int) -> list[int]:
    primes: list[int] = []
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


def divide_over_base(value: int, factor_base: list[int]) -> dict[int, int] | None:
    remaining = abs(value)
    if remaining == 0:
        return None
    factors: dict[int, int] = {}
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
    residual: int, factors: dict[int, int], factor_base: list[int]
) -> tuple[int, ...]:
    return tuple([1 if residual < 0 else 0] + [factors.get(prime, 0) for prime in factor_base])


def vector_mask(vector: tuple[int, ...]) -> int:
    mask = 0
    for index, exponent in enumerate(vector):
        if exponent & 1:
            mask |= 1 << index
    return mask


def reduce_relation(
    mask: int,
    accumulator: Accumulator,
    basis: dict[int, PivotRecord],
    n: int,
) -> Accumulator | None:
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


def corrected_y_mod_n(accumulator: Accumulator, n: int, factor_base: list[int]) -> int:
    if any(exponent & 1 for exponent in accumulator.signed_exponents):
        raise ValueError("dependency has odd signed residual exponent")
    y = 1
    for prime, exponent in zip(factor_base, accumulator.signed_exponents[1:]):
        if exponent:
            y = (y * pow(prime, exponent // 2, n)) % n
    return y


def require_field(obj: dict[str, Any], field: str) -> tuple[bool, str | None]:
    if field not in obj:
        return False, field
    return True, None


def lint_certificate(cert: dict[str, Any]) -> tuple[str, str, dict[str, Any]]:
    diagnostics: dict[str, Any] = {}
    for field in [
        "format",
        "variant",
        "N",
        "x",
        "y",
        "branch",
        "d",
        "congruence_mod_N",
        "gcd_equality",
        "strict_bounds",
    ]:
        ok, missing = require_field(cert, field)
        if not ok:
            diagnostics["missing_field"] = missing
            return REJECT, REASON_MISSING_FIELD, diagnostics

    for field in ["x_squared_mod_N", "y_squared_mod_N"]:
        ok, missing = require_field(cert["congruence_mod_N"], field)
        if not ok:
            diagnostics["missing_field"] = f"congruence_mod_N.{missing}"
            return REJECT, REASON_MISSING_FIELD, diagnostics
    for field in ["branch", "value"]:
        ok, missing = require_field(cert["gcd_equality"], field)
        if not ok:
            diagnostics["missing_field"] = f"gcd_equality.{missing}"
            return REJECT, REASON_MISSING_FIELD, diagnostics
    for field in ["one_lt_d", "d_lt_N"]:
        ok, missing = require_field(cert["strict_bounds"], field)
        if not ok:
            diagnostics["missing_field"] = f"strict_bounds.{missing}"
            return REJECT, REASON_MISSING_FIELD, diagnostics

    n = cert["N"]
    x = cert["x"]
    y = cert["y"]
    d = cert["d"]
    branch = cert["branch"]
    if cert["format"] != FORMAT or branch not in {"minus", "plus"}:
        diagnostics["format"] = cert["format"]
        diagnostics["branch"] = branch
        return REJECT, REASON_BAD_BRANCH, diagnostics
    if cert["variant"] != f"square_congruence_gcd_{branch}" or cert["gcd_equality"]["branch"] != branch:
        diagnostics["variant"] = cert["variant"]
        diagnostics["gcd_equality_branch"] = cert["gcd_equality"]["branch"]
        diagnostics["branch"] = branch
        return REJECT, REASON_BAD_BRANCH, diagnostics

    x2 = pow(x, 2, n)
    y2 = pow(y, 2, n)
    diagnostics["x_squared_mod_N"] = x2
    diagnostics["y_squared_mod_N"] = y2
    if x2 != y2:
        return REJECT, REASON_SQUARE_MISMATCH, diagnostics

    observed_gcd = math.gcd(max(x - y, 0), n) if branch == "minus" else math.gcd(x + y, n)
    diagnostics["observed_gcd"] = observed_gcd
    if cert["gcd_equality"]["value"] != observed_gcd:
        diagnostics["declared_gcd_equality_value"] = cert["gcd_equality"]["value"]
        return REJECT, REASON_GCD_EQUALITY_MISMATCH, diagnostics
    if d != observed_gcd:
        diagnostics["declared_d"] = d
        return REJECT, REASON_DECLARED_GCD_MISMATCH, diagnostics
    strict = cert["strict_bounds"]
    if strict["one_lt_d"] is not True or strict["d_lt_N"] is not True or not (1 < d < n):
        diagnostics["strict_bounds"] = strict
        return REJECT, REASON_STRICT_BOUNDS, diagnostics
    return ACCEPT, REASON_ACCEPT, diagnostics


def select_fixture_cases() -> list[dict[str, Any]]:
    fixture = read_json(P059_FIXTURE_PATH)
    wanted = {ACCEPTED_FIXTURE_ID, REJECTED_FIXTURE_ID}
    selected = [case for case in fixture["cases"] if case["id"] in wanted]
    if {case["id"] for case in selected} != wanted:
        raise ValueError(f"missing required fixture case from {P059_FIXTURE_PATH}")
    return sorted(selected, key=lambda case: [REJECTED_FIXTURE_ID, ACCEPTED_FIXTURE_ID].index(case["id"]))


def replay_selected_linter_cases(cases: list[dict[str, Any]]) -> dict[str, Any]:
    rows = []
    mismatch_count = 0
    for case in cases:
        observed_outcome, observed_reason, diagnostics = lint_certificate(case["certificate"])
        mismatch = (
            observed_outcome != case["expected_outcome"]
            or observed_reason != case["expected_reason_code"]
        )
        mismatch_count += int(mismatch)
        rows.append(
            {
                "id": case["id"],
                "row_class": case["row_class"],
                "source_row_id": case["source_row_id"],
                "expected_outcome": case["expected_outcome"],
                "expected_reason_code": case["expected_reason_code"],
                "observed_outcome": observed_outcome,
                "observed_reason_code": observed_reason,
                "mismatch": mismatch,
                "diagnostics": diagnostics,
            }
        )
    return {
        "selected_case_count": len(rows),
        "mismatch_count": mismatch_count,
        "counts_by_observed_reason": dict(Counter(row["observed_reason_code"] for row in rows)),
        "row_results": rows,
    }


def source_row_32_0() -> dict[str, Any]:
    source = read_json(P014_W02_JSON)
    return next(row for row in source["rows"] if row["sample_id"] == "32-0")


def reconstruct_dependency(accepted_case: dict[str, Any], rejected_case: dict[str, Any]) -> dict[str, Any]:
    source_row = source_row_32_0()
    target = rejected_case["source_notes"]
    target_key = (
        int(target["dependency_size"]),
        int(target["first_convergent_index"]),
        int(target["last_convergent_index"]),
        int(accepted_case["x"]),
    )
    n = int(source_row["N"])
    factor_base = primes_to(FACTOR_BASE_BOUND)
    cap = int(source_row["convergent_cap"])
    basis: dict[int, PivotRecord] = {}
    a0 = math.isqrt(n)
    m = 0
    d = 1
    a = a0
    p_nm2, p_nm1 = 0, 1
    q_nm2, q_nm1 = 1, 0

    for k in range(cap):
        p_mod_n = (a * p_nm1 + p_nm2) % n
        q_mod_n = (a * q_nm1 + q_nm2) % n
        next_m = d * a - m
        numerator = n - next_m * next_m
        if numerator % d != 0:
            raise ValueError(f"continued-fraction divisibility failed at k={k}")
        next_d = numerator // d
        next_a = (a0 + next_m) // next_d
        residual = -next_d if k % 2 == 0 else next_d
        factors = divide_over_base(residual, factor_base)
        if factors is not None:
            vector = signed_exponent_vector(residual, factors, factor_base)
            relation = {
                "convergent_index": k,
                "p_mod_N": p_mod_n,
                "q_mod_N": q_mod_n,
                "signed_residual_r": residual,
                "residual_mod_N": residual % n,
                "abs_residual_factorization": {str(prime): exp for prime, exp in factors.items()},
                "modular_relation_check": {
                    "p_squared_mod_N": pow(p_mod_n, 2, n),
                    "residual_mod_N": residual % n,
                    "holds": pow(p_mod_n, 2, n) == residual % n,
                },
            }
            dependency = reduce_relation(
                vector_mask(vector),
                Accumulator(p_mod_n, vector, 1, k, k, (relation,)),
                basis,
                n,
            )
            if dependency is not None:
                observed_key = (
                    dependency.relation_count,
                    dependency.first_index,
                    dependency.last_index,
                    dependency.x_mod_n,
                )
                if observed_key == target_key:
                    return summarize_dependency(dependency, accepted_case, rejected_case, n, factor_base)
        p_nm2, p_nm1 = p_nm1, p_mod_n
        q_nm2, q_nm1 = q_nm1, q_mod_n
        m, d, a = next_m, next_d, next_a
    raise ValueError(f"target dependency not found: {target_key}")


def summarize_dependency(
    dependency: Accumulator,
    accepted_case: dict[str, Any],
    rejected_case: dict[str, Any],
    n: int,
    factor_base: list[int],
) -> dict[str, Any]:
    rows = sorted(dependency.rows, key=lambda row: row["convergent_index"])
    x_from_rows = 1
    residual_product_mod_n = 1
    sign_count = 0
    for row in rows:
        x_from_rows = (x_from_rows * row["p_mod_N"]) % n
        residual_product_mod_n = (residual_product_mod_n * row["residual_mod_N"]) % n
        sign_count += int(row["signed_residual_r"] < 0)
    y_from_residuals = corrected_y_mod_n(dependency, n, factor_base)
    exponent_totals = {
        "sign": dependency.signed_exponents[0],
        "prime_exponents": {
            str(prime): exponent
            for prime, exponent in zip(factor_base, dependency.signed_exponents[1:])
            if exponent
        },
    }
    return {
        "source_row_id": accepted_case["source_row_id"],
        "N": n,
        "factor_base_bound": FACTOR_BASE_BOUND,
        "factor_base": factor_base,
        "dependency_size_with_multiplicity": dependency.relation_count,
        "first_convergent_index": dependency.first_index,
        "last_convergent_index": dependency.last_index,
        "relation_rows": rows,
        "duplicate_convergent_indices": sorted(
            index
            for index in {row["convergent_index"] for row in rows}
            if sum(1 for row in rows if row["convergent_index"] == index) > 1
        ),
        "signed_residual_exponent_totals": exponent_totals,
        "all_signed_exponents_even": all(exponent % 2 == 0 for exponent in dependency.signed_exponents),
        "negative_residual_count_even": sign_count % 2 == 0,
        "x_from_product_p_mod_N": x_from_rows,
        "accepted_fixture_x": accepted_case["x"],
        "corrected_y_from_residual_square_root_mod_N": y_from_residuals,
        "accepted_fixture_y": accepted_case["y"],
        "original_rejected_y": rejected_case["y"],
        "residual_product_mod_N": residual_product_mod_n,
        "x_square_mod_N": pow(x_from_rows, 2, n),
        "corrected_y_square_mod_N": pow(y_from_residuals, 2, n),
        "original_y_square_mod_N": pow(rejected_case["y"], 2, n),
        "denominator_free_congruence_holds": pow(x_from_rows, 2, n) == pow(y_from_residuals, 2, n),
        "original_compact_congruence_holds": pow(x_from_rows, 2, n) == pow(rejected_case["y"], 2, n),
        "q_denominator_usage_boundary": (
            "q_k is reconstructed only modulo N to document the continued-fraction row; "
            "the aggregate x/y endpoint multiplies p_k residues and residual factors only."
        ),
        "retained_source_data_gap": (
            "P014-W04 JSON retains dependency size, first/last convergent indices, x, corrected y, "
            "and gcd data, but not full integer convergent p_k and q_k values for the selected "
            "k up to 39673. This artifact therefore checks the reconstructed modular relation "
            "p_k^2 == r_k (mod N) and denominator-free aggregate endpoint, not a Lean proof over "
            "the full exact p_k^2 - N*q_k^2 = r_k source rows."
        ),
    }


def build_result() -> dict[str, Any]:
    cases = select_fixture_cases()
    rejected_case = next(case for case in cases if case["id"] == REJECTED_FIXTURE_ID)
    accepted_case = next(case for case in cases if case["id"] == ACCEPTED_FIXTURE_ID)
    linter_replay = replay_selected_linter_cases(cases)
    dependency = reconstruct_dependency(accepted_case, rejected_case)
    source_paths = [P059_FIXTURE_PATH, P014_W02_JSON, P014_W03_JSON, P014_W04_JSON]
    return {
        "work_order_id": WORK_ORDER_ID,
        "status": "passed"
        if linter_replay["mismatch_count"] == 0
        and dependency["denominator_free_congruence_holds"]
        and not dependency["original_compact_congruence_holds"]
        else "blocked",
        "generated_at_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "selected_fixture_ids": {
            "accepted": ACCEPTED_FIXTURE_ID,
            "rejected": REJECTED_FIXTURE_ID,
        },
        "source_paths": [rel(path) for path in source_paths],
        "source_sha256": {rel(path): sha256_file(path) for path in source_paths},
        "selected_supplied_certificate_cases": [
            {
                "id": case["id"],
                "row_class": case["row_class"],
                "source_artifact_path": case["source_artifact_path"],
                "source_row_id": case["source_row_id"],
                "N": case["N"],
                "x": case["x"],
                "y": case["y"],
                "branch": case["branch"],
                "declared_d": case["declared_d"],
                "expected_outcome": case["expected_outcome"],
                "expected_reason_code": case["expected_reason_code"],
            }
            for case in cases
        ],
        "linter_replay": linter_replay,
        "accepted_relation_witness": dependency,
        "claim_boundary": (
            "Finite evidence only for P059 fixture rows "
            f"{ACCEPTED_FIXTURE_ID} and {REJECTED_FIXTURE_ID}, over toy semiprime N=2386591561. "
            "The checked endpoint is denominator-free: y is reconstructed from signed residual "
            "factors, not from a product of q_k denominators."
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
        assert pow(p_full, 2, n) == residual % n
        p_nm2, p_nm1 = p_nm1, p_full
        q_nm2, q_nm1 = q_nm1, q_full
        m, d, a = next_m, next_d, next_a

    result = build_result()
    assert result["status"] == "passed"
    witness = result["accepted_relation_witness"]
    assert witness["x_from_product_p_mod_N"] == 2162071595
    assert witness["corrected_y_from_residual_square_root_mod_N"] == 1811955009
    assert witness["denominator_free_congruence_holds"] is True
    assert witness["original_compact_congruence_holds"] is False
    assert result["linter_replay"]["mismatch_count"] == 0


def update_manifest() -> None:
    manifest = read_json(MANIFEST_PATH) if MANIFEST_PATH.exists() else {"problem": "problem_72"}
    descriptions = {
        Path(__file__).resolve(): "P072-W01 compact CPU extractor and two-row supplied-certificate replay.",
        RESULT_PATH: "P072-W01 JSON fixture/result for the selected accepted and rejected compact rows.",
        LEAN_PATH: "Lean finite fixture for the denominator-free aggregate congruence endpoint.",
        RESULT_NOTE_PATH: "P072-W01 human-readable result with commands, pass/fail status, and boundaries.",
    }
    commands = {
        Path(__file__).resolve(): "n/a: source file",
        RESULT_PATH: f"python3 {rel(Path(__file__).resolve())}",
        LEAN_PATH: f"lean {rel(LEAN_PATH)}",
        RESULT_NOTE_PATH: "written as P072-W01 result note",
    }
    retained = [
        entry
        for entry in manifest.get("artifacts", [])
        if entry.get("path") not in {rel(path) for path in descriptions}
    ]
    for path, description in descriptions.items():
        if not path.exists():
            continue
        retained.append(
            {
                "path": rel(path),
                "sha256": sha256_file(path),
                "command": commands[path],
                "parameters": {
                    "accepted_fixture_id": ACCEPTED_FIXTURE_ID,
                    "rejected_fixture_id": REJECTED_FIXTURE_ID,
                    "factor_base_bound": FACTOR_BASE_BOUND,
                },
                "description": description,
            }
        )
    manifest["problem"] = "problem_72"
    manifest["artifacts"] = sorted(retained, key=lambda entry: entry["path"])
    write_json(MANIFEST_PATH, manifest)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true", help="run local recurrence and fixture checks")
    parser.add_argument("--update-manifest", action="store_true", help="update the P072 artifact manifest")
    parser.add_argument("--output", type=Path, default=RESULT_PATH, help="result JSON path")
    args = parser.parse_args()

    if args.self_test:
        self_test()
    elif args.update_manifest:
        update_manifest()
    else:
        result = build_result()
        write_json(args.output, result)
        if result["status"] != "passed":
            return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
