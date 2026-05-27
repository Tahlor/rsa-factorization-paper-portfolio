#!/usr/bin/env python3
"""P088-W01 deterministic dual-source consistency replay.

The replay is intentionally finite and local.  It checks selected toy rows from
P030, P074, and P045 and refuses to promote a row unless phi, lambda, and a
cofactor are all explicitly supplied and agree before exact-D recovery.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
from dataclasses import dataclass
from pathlib import Path
from typing import Any


WORKSTREAM = Path(__file__).resolve().parent
REPO = WORKSTREAM.parents[2]

P030_FIXTURES = REPO / "problem_30_totient_carmichael_leak_certificate_boundary" / "workstreams" / "P030-W01-phi-lambda-bridge-certificate" / "fixtures.json"
P030_RESULTS = REPO / "problem_30_totient_carmichael_leak_certificate_boundary" / "workstreams" / "P030-W01-phi-lambda-bridge-certificate" / "results.json"
P074_REPORT = REPO / "problem_74_lambda_cofactor_divisor_set_formal_gate" / "workstreams" / "P074-W01-lambda-cofactor-divisor-set-formal-gate" / "replay_report.json"
P045_CATALOGUE = REPO / "problem_45_bare_lambda_cofactor_ambiguity_gate" / "workstreams" / "P045-W01-bare-lambda-cofactor-catalogue" / "catalogue.json"

REPORT_PATH = WORKSTREAM / "replay_report.json"

ACCEPTED = "accepted_dual_source_consistent"
REJECT_MISSING = "reject_missing_cofactor"
REJECT_MISMATCH = "reject_phi_lambda_cofactor_mismatch"
REJECT_DISCRIMINANT = "reject_discriminant_not_square"
REJECT_SIDE = "reject_factor_side_condition_mismatch"


class ReplayError(RuntimeError):
    pass


@dataclass(frozen=True)
class SelectedRow:
    row_id: str
    source: str
    source_row_id: str
    source_profile: str
    N: int
    phi: int | None
    lam: int | None
    cofactor: int | None
    supplied_s: int | None
    supplied_D: int | None
    side_p: int | None
    side_q: int | None
    baseline_accepted: bool
    baseline_reason: str
    expected_reason: str


def load_json(path: Path) -> Any:
    if not path.exists():
        raise ReplayError(f"missing input: {path}")
    try:
        with path.open("r", encoding="utf-8") as handle:
            return json.load(handle)
    except json.JSONDecodeError as exc:
        raise ReplayError(f"invalid JSON in {path}: {exc}") from exc


def require_dict(value: Any, context: str) -> dict[str, Any]:
    if not isinstance(value, dict):
        raise ReplayError(f"{context} is not an object")
    return value


def require_list(value: Any, context: str) -> list[Any]:
    if not isinstance(value, list):
        raise ReplayError(f"{context} is not a list")
    return value


def require_int(row: dict[str, Any], field: str, context: str) -> int:
    value = row.get(field)
    if not isinstance(value, int):
        raise ReplayError(f"{context} lacks integer field {field!r}")
    return value


def optional_int(row: dict[str, Any], field: str, context: str) -> int | None:
    value = row.get(field)
    if value is None:
        return None
    if not isinstance(value, int):
        raise ReplayError(f"{context} has non-integer field {field!r}")
    return value


def index_by_id(rows: list[Any], id_field: str, context: str) -> dict[str, dict[str, Any]]:
    indexed: dict[str, dict[str, Any]] = {}
    for raw in rows:
        row = require_dict(raw, context)
        row_id = row.get(id_field)
        if not isinstance(row_id, str):
            raise ReplayError(f"{context} row lacks string {id_field!r}")
        indexed[row_id] = row
    return indexed


def baseline_acceptance(reason: str) -> bool:
    return reason == "accepted"


def select_rows(inputs: dict[str, Any]) -> list[SelectedRow]:
    p030_records = index_by_id(require_list(inputs["p030_fixtures"].get("records"), "P030 fixtures records"), "id", "P030 fixture")
    p030_results = index_by_id(require_list(inputs["p030_results"].get("rows"), "P030 results rows"), "id", "P030 result")
    p074_rows = index_by_id(require_list(inputs["p074_report"].get("rows"), "P074 report rows"), "row_id", "P074 row")
    p045_rows = index_by_id(require_list(inputs["p045_catalogue"].get("rows"), "P045 catalogue rows"), "row_id", "P045 row")

    selected: list[SelectedRow] = []

    fixture = p030_records.get("valid_lambda_cofactor_65")
    result = p030_results.get("valid_lambda_cofactor_65")
    if fixture is None or result is None:
        raise ReplayError("required P030 valid_lambda_cofactor_65 row is unavailable")
    selected.append(
        SelectedRow(
            row_id="p030_valid_lambda_cofactor_65",
            source="P030",
            source_row_id="valid_lambda_cofactor_65",
            source_profile="fixture_lambda_with_cofactor",
            N=require_int(fixture, "N", "P030 valid_lambda_cofactor_65"),
            phi=require_int(fixture, "phi", "P030 valid_lambda_cofactor_65"),
            lam=require_int(fixture, "lambda", "P030 valid_lambda_cofactor_65"),
            cofactor=require_int(fixture, "cofactor", "P030 valid_lambda_cofactor_65"),
            supplied_s=require_int(fixture, "s", "P030 valid_lambda_cofactor_65"),
            supplied_D=require_int(fixture, "D", "P030 valid_lambda_cofactor_65"),
            side_p=require_int(fixture, "p", "P030 valid_lambda_cofactor_65"),
            side_q=require_int(fixture, "q", "P030 valid_lambda_cofactor_65"),
            baseline_accepted=bool(result.get("accepted")),
            baseline_reason=str(result.get("reason")),
            expected_reason=ACCEPTED,
        )
    )

    p074_valid = p074_rows.get("p030_replay_valid_lambda_cofactor_65")
    if p074_valid is None:
        raise ReplayError("required P074 p030_replay_valid_lambda_cofactor_65 row is unavailable")
    p074_valid_fields = require_dict(p074_valid.get("selected_fields"), "P074 valid selected_fields")
    p074_valid_observed = require_dict(p074_valid.get("observed"), "P074 valid observed")
    p074_valid_recovered = require_dict(p074_valid_observed.get("recovered"), "P074 valid recovered")
    selected.append(
        SelectedRow(
            row_id="p074_p030_replay_valid_lambda_cofactor_65",
            source="P074",
            source_row_id="p030_replay_valid_lambda_cofactor_65",
            source_profile="replay_lambda_cofactor_candidate",
            N=require_int(p074_valid_fields, "N", "P074 valid selected_fields"),
            phi=require_int(p074_valid_observed, "candidate_phi", "P074 valid observed"),
            lam=require_int(p074_valid_fields, "lambda", "P074 valid selected_fields"),
            cofactor=require_int(p074_valid_fields, "candidate_cofactor_value", "P074 valid selected_fields"),
            supplied_s=require_int(p074_valid_observed, "candidate_sum", "P074 valid observed"),
            supplied_D=require_int(p074_valid_observed, "discriminant_value", "P074 valid observed"),
            side_p=require_int(p074_valid_recovered, "p", "P074 valid recovered"),
            side_q=require_int(p074_valid_recovered, "q", "P074 valid recovered"),
            baseline_accepted=baseline_acceptance(str(p074_valid_observed.get("reason_code"))),
            baseline_reason=str(p074_valid_observed.get("reason_code")),
            expected_reason=ACCEPTED,
        )
    )

    p074_small = p074_rows.get("generated_001_small_divisor_candidate")
    if p074_small is None:
        raise ReplayError("required P074 generated_001_small_divisor_candidate row is unavailable")
    p074_small_fields = require_dict(p074_small.get("selected_fields"), "P074 small selected_fields")
    p074_small_observed = require_dict(p074_small.get("observed"), "P074 small observed")
    selected.append(
        SelectedRow(
            row_id="p074_generated_001_small_divisor_candidate",
            source="P074",
            source_row_id="generated_001_small_divisor_candidate",
            source_profile="candidate_phi_small_divisor",
            N=require_int(p074_small_fields, "N", "P074 small selected_fields"),
            phi=require_int(p074_small_observed, "candidate_phi", "P074 small observed"),
            lam=require_int(p074_small_fields, "lambda", "P074 small selected_fields"),
            cofactor=require_int(p074_small_fields, "candidate_cofactor_value", "P074 small selected_fields"),
            supplied_s=require_int(p074_small_observed, "candidate_sum", "P074 small observed"),
            supplied_D=require_int(p074_small_observed, "discriminant_value", "P074 small observed"),
            side_p=None,
            side_q=None,
            baseline_accepted=baseline_acceptance(str(p074_small_observed.get("reason_code"))),
            baseline_reason=str(p074_small_observed.get("reason_code")),
            expected_reason=REJECT_DISCRIMINANT,
        )
    )

    p045_product = p045_rows.get("generated_001_product_side_condition_failure")
    if p045_product is None:
        raise ReplayError("required P045 generated_001_product_side_condition_failure row is unavailable")
    p045_product_side = require_dict(p045_product.get("supplied_factor_side_condition"), "P045 product supplied side condition")
    selected.append(
        SelectedRow(
            row_id="p045_generated_001_product_side_condition_failure",
            source="P045",
            source_row_id="generated_001_product_side_condition_failure",
            source_profile="candidate_phi_with_wrong_side_condition",
            N=require_int(p045_product, "N", "P045 product row"),
            phi=require_int(p045_product, "candidate_phi", "P045 product row"),
            lam=require_int(p045_product, "lambda", "P045 product row"),
            cofactor=require_int(p045_product, "candidate_cofactor_value", "P045 product row"),
            supplied_s=require_int(p045_product, "candidate_sum", "P045 product row"),
            supplied_D=require_int(p045_product, "discriminant_value", "P045 product row"),
            side_p=require_int(p045_product_side, "p", "P045 product side condition"),
            side_q=require_int(p045_product_side, "q", "P045 product side condition"),
            baseline_accepted=baseline_acceptance(str(p045_product.get("reason_code"))),
            baseline_reason=str(p045_product.get("reason_code")),
            expected_reason=REJECT_SIDE,
        )
    )

    p045_bare = p045_rows.get("generated_001_bare_lambda_no_cofactor")
    if p045_bare is None:
        raise ReplayError("required P045 generated_001_bare_lambda_no_cofactor row is unavailable")
    selected.append(
        SelectedRow(
            row_id="p045_generated_001_bare_lambda_no_cofactor",
            source="P045",
            source_row_id="generated_001_bare_lambda_no_cofactor",
            source_profile="bare_lambda_missing_cofactor",
            N=require_int(p045_bare, "N", "P045 bare row"),
            phi=optional_int(p045_bare, "candidate_phi", "P045 bare row"),
            lam=require_int(p045_bare, "lambda", "P045 bare row"),
            cofactor=optional_int(p045_bare, "candidate_cofactor_value", "P045 bare row"),
            supplied_s=optional_int(p045_bare, "candidate_sum", "P045 bare row"),
            supplied_D=optional_int(p045_bare, "discriminant_value", "P045 bare row"),
            side_p=None,
            side_q=None,
            baseline_accepted=baseline_acceptance(str(p045_bare.get("reason_code"))),
            baseline_reason=str(p045_bare.get("reason_code")),
            expected_reason=REJECT_MISSING,
        )
    )

    p045_small = p045_rows.get("generated_001_small_divisor_candidate")
    if p045_small is None:
        raise ReplayError("required P045 generated_001_small_divisor_candidate row is unavailable")
    selected.append(
        SelectedRow(
            row_id="p045_generated_001_small_divisor_candidate_true_phi_control",
            source="P045",
            source_row_id="generated_001_small_divisor_candidate",
            source_profile="true_phi_with_candidate_cofactor_control",
            N=require_int(p045_small, "N", "P045 small row"),
            phi=require_int(p045_small, "phi", "P045 small row"),
            lam=require_int(p045_small, "lambda", "P045 small row"),
            cofactor=require_int(p045_small, "candidate_cofactor_value", "P045 small row"),
            supplied_s=require_int(p045_small, "candidate_sum", "P045 small row"),
            supplied_D=require_int(p045_small, "discriminant_value", "P045 small row"),
            side_p=None,
            side_q=None,
            baseline_accepted=baseline_acceptance(str(p045_small.get("reason_code"))),
            baseline_reason=str(p045_small.get("reason_code")),
            expected_reason=REJECT_MISMATCH,
        )
    )

    return selected


def evaluate(row: SelectedRow) -> dict[str, Any]:
    checks: dict[str, Any] = {
        "has_phi": row.phi is not None,
        "has_lambda": row.lam is not None,
        "has_cofactor": row.cofactor is not None,
        "missing_source_boundary": False,
        "phi_lambda_cofactor": None,
        "sum_definition": None,
        "discriminant_definition": None,
        "square_check": None,
        "parity_check": None,
        "half_check": None,
        "product_check": None,
        "factor_side_condition_check": None,
    }
    computed: dict[str, Any] = {}

    if row.phi is None or row.lam is None or row.cofactor is None:
        checks["missing_source_boundary"] = True
        return {
            "row_id": row.row_id,
            "source": row.source,
            "source_row_id": row.source_row_id,
            "source_profile": row.source_profile,
            "reason_code": REJECT_MISSING,
            "accepted": False,
            "baseline_accepted": row.baseline_accepted,
            "baseline_reason": row.baseline_reason,
            "expected_reason": row.expected_reason,
            "checks": checks,
            "computed": computed,
            "claim_limit": "Rejected before exact-D promotion because phi/lambda/cofactor sources are not all explicit.",
        }

    phi_from_lambda = row.lam * row.cofactor
    checks["phi_lambda_cofactor"] = row.phi == phi_from_lambda
    computed["phi_from_lambda"] = phi_from_lambda
    if row.phi != phi_from_lambda:
        return {
            "row_id": row.row_id,
            "source": row.source,
            "source_row_id": row.source_row_id,
            "source_profile": row.source_profile,
            "reason_code": REJECT_MISMATCH,
            "accepted": False,
            "baseline_accepted": row.baseline_accepted,
            "baseline_reason": row.baseline_reason,
            "expected_reason": row.expected_reason,
            "checks": checks,
            "computed": computed,
            "claim_limit": "Rejected because supplied phi does not equal supplied lambda times supplied cofactor.",
        }

    s = row.N - row.phi + 1
    D = s * s - 4 * row.N
    computed["s"] = s
    computed["D"] = D
    checks["sum_definition"] = row.supplied_s == s
    checks["discriminant_definition"] = row.supplied_D == D
    if row.supplied_s is not None and row.supplied_s != s:
        return rejected_discriminant(row, checks, computed)
    if row.supplied_D is not None and row.supplied_D != D:
        return rejected_discriminant(row, checks, computed)
    if D < 0:
        return rejected_discriminant(row, checks, computed)

    g = math.isqrt(D)
    square = g * g == D
    computed["g"] = g
    checks["square_check"] = square
    if not square:
        return rejected_discriminant(row, checks, computed)

    left = s - g
    right = s + g
    parity = left % 2 == 0 and right % 2 == 0
    checks["parity_check"] = parity
    if not parity:
        return rejected_discriminant(row, checks, computed)

    p = left // 2
    q = right // 2
    computed["recovered"] = {"p": p, "q": q}
    checks["half_check"] = p == left // 2 and q == right // 2
    checks["product_check"] = p * q == row.N
    if row.side_p is None or row.side_q is None:
        checks["factor_side_condition_check"] = True
    else:
        checks["factor_side_condition_check"] = (row.side_p, row.side_q) == (p, q)

    if not checks["product_check"] or not checks["factor_side_condition_check"]:
        return {
            "row_id": row.row_id,
            "source": row.source,
            "source_row_id": row.source_row_id,
            "source_profile": row.source_profile,
            "reason_code": REJECT_SIDE,
            "accepted": False,
            "baseline_accepted": row.baseline_accepted,
            "baseline_reason": row.baseline_reason,
            "expected_reason": row.expected_reason,
            "checks": checks,
            "computed": computed,
            "claim_limit": "Rejected because exact-D factors do not satisfy the supplied factor side condition or product check.",
        }

    return {
        "row_id": row.row_id,
        "source": row.source,
        "source_row_id": row.source_row_id,
        "source_profile": row.source_profile,
        "reason_code": ACCEPTED,
        "accepted": True,
        "baseline_accepted": row.baseline_accepted,
        "baseline_reason": row.baseline_reason,
        "expected_reason": row.expected_reason,
        "checks": checks,
        "computed": computed,
        "claim_limit": "Accepted only as a finite explicitly supplied phi/lambda/cofactor toy certificate row.",
    }


def rejected_discriminant(row: SelectedRow, checks: dict[str, Any], computed: dict[str, Any]) -> dict[str, Any]:
    return {
        "row_id": row.row_id,
        "source": row.source,
        "source_row_id": row.source_row_id,
        "source_profile": row.source_profile,
        "reason_code": REJECT_DISCRIMINANT,
        "accepted": False,
        "baseline_accepted": row.baseline_accepted,
        "baseline_reason": row.baseline_reason,
        "expected_reason": row.expected_reason,
        "checks": checks,
        "computed": computed,
        "claim_limit": "Rejected before factor promotion because exact-D discriminant checks fail.",
    }


def digest(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def build_report() -> dict[str, Any]:
    inputs = {
        "p030_fixtures": load_json(P030_FIXTURES),
        "p030_results": load_json(P030_RESULTS),
        "p074_report": load_json(P074_REPORT),
        "p045_catalogue": load_json(P045_CATALOGUE),
    }
    selected = select_rows(inputs)
    observed = [evaluate(row) for row in selected]

    baseline_outcome_mismatches = [
        row["row_id"] for row in observed if bool(row["accepted"]) != bool(row["baseline_accepted"])
    ]
    expected_reason_mismatches = [
        row["row_id"] for row in observed if row["reason_code"] != row["expected_reason"]
    ]
    represented_reason_codes = sorted({row["reason_code"] for row in observed})
    required_reason_codes = [
        ACCEPTED,
        REJECT_MISSING,
        REJECT_MISMATCH,
        REJECT_DISCRIMINANT,
        REJECT_SIDE,
    ]
    missing_reason_codes = [code for code in required_reason_codes if code not in represented_reason_codes]

    input_paths = {
        "p030_fixtures": str(P030_FIXTURES.relative_to(REPO)),
        "p030_results": str(P030_RESULTS.relative_to(REPO)),
        "p074_report": str(P074_REPORT.relative_to(REPO)),
        "p045_catalogue": str(P045_CATALOGUE.relative_to(REPO)),
    }
    input_sha256 = {name: digest(REPO / rel) for name, rel in input_paths.items()}

    return {
        "schema": "p088_dual_source_consistency_replay_v1",
        "work_order": "P088-W01-dual-source-consistency-gate",
        "inputs": input_paths,
        "input_sha256": input_sha256,
        "predicate_order": [
            REJECT_MISSING,
            REJECT_MISMATCH,
            REJECT_DISCRIMINANT,
            REJECT_SIDE,
            ACCEPTED,
        ],
        "selected_row_ids": [row["row_id"] for row in observed],
        "rows": observed,
        "summary": {
            "rows": len(observed),
            "accepted": sum(1 for row in observed if row["accepted"]),
            "rejected": sum(1 for row in observed if not row["accepted"]),
            "baseline_outcome_mismatches": baseline_outcome_mismatches,
            "expected_reason_mismatches": expected_reason_mismatches,
            "represented_reason_codes": represented_reason_codes,
            "missing_required_reason_codes": missing_reason_codes,
            "status": "passed"
            if not baseline_outcome_mismatches and not expected_reason_mismatches and not missing_reason_codes
            else "failed",
        },
        "claim_boundary": (
            "Finite CPU-local replay over named toy rows only. Accepted rows require explicit phi, lambda, "
            "and cofactor consistency plus exact-D recovery checks. Missing cofactor rows support only the "
            "bare-lambda ambiguity boundary, not recovery."
        ),
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--report", type=Path, default=REPORT_PATH)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()

    report = build_report()
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    summary = report["summary"]
    print(
        "P088 replay {status}: rows={rows} accepted={accepted} rejected={rejected} "
        "baseline_outcome_mismatches={baseline} expected_reason_mismatches={reason}".format(
            status=summary["status"],
            rows=summary["rows"],
            accepted=summary["accepted"],
            rejected=summary["rejected"],
            baseline=len(summary["baseline_outcome_mismatches"]),
            reason=len(summary["expected_reason_mismatches"]),
        )
    )

    if args.self_test and summary["status"] != "passed":
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
