#!/usr/bin/env python3
"""P087-W01 CPU classifier for supplied certificate offset normal form.

The script only replays existing finite fixtures.  It does not search for
multipliers or broaden the retained P017/P034/P069 rows.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any


REPO_ROOT = Path(__file__).resolve().parents[3]
WORKSTREAM_DIR = Path(__file__).resolve().parent
DEFAULT_REPORT = WORKSTREAM_DIR / "certificate_offset_normal_form_report.json"

P033_FIXTURES = REPO_ROOT / (
    "problem_33_multiplier_certificate_source_gate/workstreams/"
    "P033-W01-source-precondition-gate/fixtures.json"
)
P033_PRECONDITIONS = REPO_ROOT / (
    "problem_33_multiplier_certificate_source_gate/workstreams/"
    "P033-W01-source-precondition-gate/lean_preconditions.json"
)
P034_REPLAY = REPO_ROOT / (
    "problem_34_multiplier_fermat_offset_transfer_barrier/workstreams/"
    "P034-W01-factor-pair-offset-transfer/p017_multiplier_offset_replay.json"
)
P069_REPLAY = REPO_ROOT / (
    "problem_69_multiplier_same_parity_minimum_offset_gate/workstreams/"
    "P069-W01-same-parity-minimum-offset-gate/same_parity_minimum_offset_replay.json"
)

ADMISSIBLE_SOURCE_LABELS = {
    "p028_fixture_public",
    "public_test_fixture_mutation",
    "declared_public_constant",
}
INADMISSIBLE_SOURCE_REASONS = {
    "hidden_factor_derived": "inadmissible_hidden_factor_source",
    "search_derived_or_undeclared": "inadmissible_search_or_undeclared_source",
}


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load_json(path: Path) -> Any:
    return json.loads(path.read_text())


def square_congruence(modulus: int, x: int, y: int) -> bool:
    return modulus > 0 and (x * x) % modulus == (y * y) % modulus


def ceil_sqrt(n: int) -> int | None:
    if n < 0:
        return None
    root = math.isqrt(n)
    return root if root * root == n else root + 1


def source_status(case: dict[str, Any]) -> tuple[bool | None, str | None]:
    label = case.get("k_source_label")
    declared = case.get("k_source_admissible")
    if not isinstance(label, str) or not isinstance(declared, bool):
        return None, "malformed_source_metadata"
    if label in ADMISSIBLE_SOURCE_LABELS:
        return True, None
    if label in INADMISSIBLE_SOURCE_REASONS:
        return False, INADMISSIBLE_SOURCE_REASONS[label]
    return False, "inadmissible_unknown_source"


def branch_report(n: int, x: int, y: int) -> dict[str, dict[str, Any]] | None:
    if n <= 1:
        return None
    branches: dict[str, dict[str, Any]] = {}
    for branch, value in (("minus", x - y), ("plus", x + y)):
        gcd_value = math.gcd(value, n)
        branches[branch] = {
            "gcd": gcd_value,
            "lower_premise": 1 < gcd_value,
            "upper_premise": gcd_value < n,
            "nontrivial": 1 < gcd_value < n,
        }
    return branches


def p033_gate(case: dict[str, Any]) -> dict[str, Any]:
    k = int(case["k"])
    n = int(case["N"])
    x = int(case["x"])
    y = int(case["y"])
    source_admissible, source_reason = source_status(case)
    branches = branch_report(n, x, y)
    transfer_premise_status = square_congruence(k * n, x, y) if k > 0 and n > 0 else False
    mod_n_congruence = square_congruence(n, x, y)
    result: dict[str, Any] = {
        "case": case.get("name"),
        "k": k,
        "N": n,
        "x": x,
        "y": y,
        "T": k * n if k > 0 and n > 0 else None,
        "source_admissible": source_admissible,
        "source_reason": source_reason,
        "transfer_premise_status": transfer_premise_status,
        "mod_N_congruence": mod_n_congruence,
        "selected_branch": case.get("selected_branch"),
        "branches": branches,
    }
    if source_reason is not None or source_admissible is not True:
        result.update(gate_disposition="reject", factor_branch_ready=False, rejection_reason=source_reason)
        return result
    if k <= 0:
        result.update(gate_disposition="reject", factor_branch_ready=False, rejection_reason="nonpositive_k")
        return result
    if n <= 1:
        result.update(gate_disposition="reject", factor_branch_ready=False, rejection_reason="invalid_N")
        return result
    if not transfer_premise_status:
        reason = "kN_congruence_failed_mod_N_only" if mod_n_congruence else "kN_congruence_failed"
        result.update(gate_disposition="reject", factor_branch_ready=False, rejection_reason=reason)
        return result
    if not mod_n_congruence:
        result.update(gate_disposition="reject", factor_branch_ready=False, rejection_reason="transfer_failed")
        return result
    mode = case.get("mode")
    selected = case.get("selected_branch")
    if mode == "transfer_only" and selected is None:
        result.update(gate_disposition="accept_transfer_only", factor_branch_ready=False, rejection_reason=None)
        return result
    if mode != "selected_branch" or selected not in ("minus", "plus") or branches is None:
        result.update(gate_disposition="reject", factor_branch_ready=False, rejection_reason="malformed_branch_selection")
        return result
    factor_ready = bool(branches[selected]["nontrivial"])
    result.update(
        gate_disposition="accept_branch_ready" if factor_ready else "accept_transfer_only",
        factor_branch_ready=factor_ready,
        rejection_reason=None,
    )
    return result


def classify_p033_fixture(case: dict[str, Any]) -> dict[str, Any]:
    gate = p033_gate(case)
    k = gate["k"]
    n = gate["N"]
    x = gate["x"]
    y = gate["y"]
    target = gate["T"]
    exact_row = target is not None and x * x == target + y * y
    s = ceil_sqrt(target) if target is not None else None
    offset = x - s if exact_row and s is not None and s <= x else None
    source_or_transfer_ok = gate["gate_disposition"] != "reject" and gate["transfer_premise_status"]
    if not source_or_transfer_ok:
        verdict = "reject_source_or_transfer_gate"
    elif exact_row:
        verdict = "accept_exact_fermat_normal_form"
    else:
        verdict = "accept_transfer_only_non_fermat"
    row = {
        **gate,
        "ceil_sqrt_T": s,
        "exact_fermat_row": exact_row,
        "offset": offset,
        "normal_form_verdict": verdict,
        "expected_gate_disposition": case.get("expected_gate_disposition"),
        "expected_factor_branch_ready": case.get("expected_factor_branch_ready"),
        "expected_rejection_reason": case.get("expected_rejection_reason"),
        "expected_source_admissible": case.get("k_source_admissible"),
    }
    return row


def p034_key(row: dict[str, Any]) -> tuple[Any, ...]:
    return (
        row["sample_id"],
        row["bits"],
        row["family"],
        row["retained_k"],
        row["retained_rank"],
    )


def classify_joined_replay_row(p034: dict[str, Any], p069: dict[str, Any]) -> dict[str, Any]:
    pair = p034.get("pair_explanation")
    minimum_pair = p069.get("minimum_pair")
    offset_mismatch = False
    pair_mismatch = False
    if p034.get("square_found"):
        offset_mismatch = p034.get("first_square_offset") != p069.get("minimum_pair", {}).get("offset")
        pair_mismatch = {
            key: pair.get(key) if pair else None
            for key in ("u", "v", "A", "B", "offset")
        } != {
            key: minimum_pair.get(key) if minimum_pair else None
            for key in ("u", "v", "A", "B", "offset")
        }

    if p034.get("square_found"):
        verdict = "accept_offset_fixture_from_p034_p069"
    elif p034.get("target_mod4") == 2:
        verdict = "reject_no_same_parity_no_square_kN_2_mod_4"
    elif p034.get("skipped_reason") == "scan_cap_exhausted":
        verdict = "non_normal_form_scan_cap_exhausted_minimum_offset_recorded"
    else:
        verdict = "non_normal_form_retained_row_without_square"

    return {
        "sample_id": p034["sample_id"],
        "bits": p034["bits"],
        "family": p034["family"],
        "retained_k": p034["retained_k"],
        "retained_rank": p034["retained_rank"],
        "target_mod4": p034["target_mod4"],
        "square_found": p034["square_found"],
        "skipped_reason": p034["skipped_reason"],
        "ceil_sqrt_kN": p034["ceil_sqrt_kN"],
        "p034_first_square_offset": p034["first_square_offset"],
        "p069_minimum_offset": minimum_pair.get("offset") if minimum_pair else None,
        "minimum_offset_exceeds_or_equals_scan_cap": p069.get("minimum_offset_exceeds_or_equals_scan_cap"),
        "same_parity_pair_count": p069.get("same_parity_pair_count"),
        "mod4_no_difference_of_squares_verified": p034.get("mod4_no_difference_of_squares_verified"),
        "mod4_no_same_parity_pair_verified": p069.get("mod4_no_same_parity_pair_verified"),
        "pair_explanation": pair,
        "minimum_pair": minimum_pair,
        "normal_form_verdict": verdict,
        "offset_mismatch": offset_mismatch,
        "pair_mismatch": pair_mismatch,
    }


def build_report(command_lines: list[str]) -> dict[str, Any]:
    fixtures_payload = load_json(P033_FIXTURES)
    preconditions_payload = load_json(P033_PRECONDITIONS)
    p034_payload = load_json(P034_REPLAY)
    p069_payload = load_json(P069_REPLAY)

    p033_rows = [classify_p033_fixture(case) for case in fixtures_payload["cases"]]
    p033_by_case = {row["case"]: row for row in p033_rows}
    p033_mismatches = []
    for row in p033_rows:
        failed = {}
        for key, expected_key in (
            ("gate_disposition", "expected_gate_disposition"),
            ("factor_branch_ready", "expected_factor_branch_ready"),
            ("rejection_reason", "expected_rejection_reason"),
            ("source_admissible", "expected_source_admissible"),
        ):
            if row.get(key) != row.get(expected_key):
                failed[key] = {"computed": row.get(key), "expected": row.get(expected_key)}
        equation_status = row["T"] is not None and row["x"] * row["x"] == row["T"] + row["y"] * row["y"]
        if row["exact_fermat_row"] != equation_status:
            failed["exact_fermat_row"] = {"computed": row["exact_fermat_row"], "expected": equation_status}
        if failed:
            p033_mismatches.append({"case": row["case"], "failed": failed})

    emitted_rows = []
    emitted_mismatches = []
    for emitted in preconditions_payload["rows"]:
        case_name = emitted["case"]
        fixture_row = p033_by_case.get(case_name)
        if fixture_row is None:
            emitted_mismatches.append({"case": case_name, "failed": {"case": "missing_from_fixtures"}})
            continue
        failed = {}
        for key in ("k", "N", "x", "y", "gate_disposition", "source_admissible", "transfer_premise_status"):
            if emitted.get(key) != fixture_row.get(key):
                failed[key] = {"computed": fixture_row.get(key), "emitted": emitted.get(key)}
        if fixture_row["gate_disposition"] == "reject":
            failed["gate_disposition"] = {"computed": "reject", "emitted": emitted.get("gate_disposition")}
        selected = emitted.get("selected_branch_premises") or {}
        if selected:
            branch = fixture_row["branches"][selected["selected_branch"]]
            if selected.get("gcd_value") != branch["gcd"]:
                failed["selected_branch_gcd"] = {"computed": branch["gcd"], "emitted": selected.get("gcd_value")}
        if failed:
            emitted_mismatches.append({"case": case_name, "failed": failed})
        emitted_rows.append(
            {
                "case": case_name,
                "normal_form_verdict": fixture_row["normal_form_verdict"],
                "exact_fermat_row": fixture_row["exact_fermat_row"],
                "offset": fixture_row["offset"],
                "gate_disposition": fixture_row["gate_disposition"],
            }
        )

    emitted_case_names = {row["case"] for row in preconditions_payload["rows"]}
    accepted_case_names = {row["case"] for row in p033_rows if row["gate_disposition"] != "reject"}
    for missing_case in sorted(accepted_case_names - emitted_case_names):
        emitted_mismatches.append({"case": missing_case, "failed": {"emitted_row": "missing_accepted_row"}})
    for unexpected_case in sorted(emitted_case_names - accepted_case_names):
        emitted_mismatches.append({"case": unexpected_case, "failed": {"emitted_row": "unexpected_rejected_row"}})

    p069_by_key = {p034_key(row): row for row in p069_payload["row_checks"]}
    joined_rows = []
    join_mismatches = []
    for p034 in p034_payload["row_checks"]:
        key = p034_key(p034)
        p069 = p069_by_key.get(key)
        if p069 is None:
            join_mismatches.append({"key": key, "failed": "missing_p069_row"})
            continue
        joined = classify_joined_replay_row(p034, p069)
        joined_rows.append(joined)
        if joined["offset_mismatch"] or joined["pair_mismatch"]:
            join_mismatches.append(
                {
                    "key": key,
                    "offset_mismatch": joined["offset_mismatch"],
                    "pair_mismatch": joined["pair_mismatch"],
                }
            )
        if p034["target_mod4"] == 2 and not (
            p034.get("mod4_no_difference_of_squares_verified")
            and p069.get("mod4_no_same_parity_pair_verified")
        ):
            join_mismatches.append({"key": key, "failed": "mod4_obstruction_not_preserved"})
        if p034.get("skipped_reason") == "scan_cap_exhausted" and p069.get("minimum_offset_exceeds_or_equals_scan_cap") is not True:
            join_mismatches.append({"key": key, "failed": "scan_cap_minimum_offset_not_at_or_beyond_cap"})

    selected_rows = [row for row in joined_rows if row["square_found"]]
    examples_by_verdict: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for row in joined_rows:
        if len(examples_by_verdict[row["normal_form_verdict"]]) < 3:
            examples_by_verdict[row["normal_form_verdict"]].append(row)

    p034_p069_counts = Counter(row["normal_form_verdict"] for row in joined_rows)
    p033_verdict_counts = Counter(row["normal_form_verdict"] for row in p033_rows)

    first_mismatch = None
    for mismatch_source, mismatches in (
        ("p033_fixture", p033_mismatches),
        ("p033_emitted_preconditions", emitted_mismatches),
        ("p034_p069_join", join_mismatches),
    ):
        if mismatches:
            first_mismatch = {"source": mismatch_source, "mismatch": mismatches[0]}
            break

    source_paths = {
        "p033_fixtures": str(P033_FIXTURES.relative_to(REPO_ROOT)),
        "p033_preconditions": str(P033_PRECONDITIONS.relative_to(REPO_ROOT)),
        "p034_replay": str(P034_REPLAY.relative_to(REPO_ROOT)),
        "p069_replay": str(P069_REPLAY.relative_to(REPO_ROOT)),
    }
    source_digests = {name: sha256(REPO_ROOT / path) for name, path in source_paths.items()}
    return {
        "problem_id": "problem_87",
        "work_order_id": "P087-W01-certificate-offset-normal-form-gate",
        "claim_boundary": (
            "Finite CPU replay over supplied P033/P034/P069 fixtures only; no "
            "multiplier search, public-N-only factoring method, asymptotic claim, "
            "or practical RSA breakage."
        ),
        "source_paths": source_paths,
        "source_digests": source_digests,
        "commands": command_lines,
        "theorem_status": {
            "lean_file": str((WORKSTREAM_DIR / "certificate_offset_normal_form_gate.lean").relative_to(REPO_ROOT)),
            "status": "checked_by_command_when_lean_command_succeeds",
            "checked_theorems": [
                "exact_certificate_row_at_offset",
                "exact_row_induces_same_parity_factor_pair",
                "exact_certificate_first_success_from_minimum_midpoint",
            ],
            "imports_only": ["Std"],
            "placeholder_token_gate": "rg -n \"s[o]rry|adm[i]t|ax[i]om|uns[a]fe\"",
        },
        "row_counts": {
            "p033_fixture_rows": len(p033_rows),
            "p033_emitted_precondition_rows": len(preconditions_payload["rows"]),
            "p034_rows": len(p034_payload["row_checks"]),
            "p069_rows": len(p069_payload["row_checks"]),
            "p034_p069_joined_rows": len(joined_rows),
            "selected_p034_p069_rows": len(selected_rows),
            "selected_square_found_rows": sum(1 for row in selected_rows if row["square_found"]),
        },
        "verdict_counts": {
            "p033": dict(sorted(p033_verdict_counts.items())),
            "p034_p069": dict(sorted(p034_p069_counts.items())),
            "combined": dict(sorted((p033_verdict_counts + p034_p069_counts).items())),
        },
        "mismatch_counts": {
            "p033_fixture_mismatches": len(p033_mismatches),
            "p033_emitted_precondition_mismatches": len(emitted_mismatches),
            "p034_p069_join_mismatches": len(join_mismatches),
            "selected_square_offset_mismatches": sum(1 for row in selected_rows if row["offset_mismatch"]),
            "selected_square_pair_mismatches": sum(1 for row in selected_rows if row["pair_mismatch"]),
        },
        "first_mismatch": first_mismatch,
        "p033_rows": p033_rows,
        "p033_emitted_precondition_rows": emitted_rows,
        "selected_p034_p069_rows": selected_rows,
        "p034_p069_non_square_examples": {
            verdict: rows for verdict, rows in sorted(examples_by_verdict.items()) if verdict != "accept_offset_fixture_from_p034_p069"
        },
        "p034_source_summary": p034_payload.get("summary"),
        "p069_source_summary": p069_payload.get("summary"),
        "zero_mismatch_replay": first_mismatch is None,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--write-json", action="store_true")
    parser.add_argument("--output", type=Path, default=DEFAULT_REPORT)
    args = parser.parse_args()

    command_lines = [
        "python3 problem_87_multiplier_certificate_offset_normal_form_gate/workstreams/"
        "P087-W01-certificate-offset-normal-form-gate/classify_certificate_offset_normal_form.py "
        "--self-test --write-json"
    ]
    report = build_report(command_lines)
    if args.write_json:
        args.output.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    if args.self_test and not report["zero_mismatch_replay"]:
        print(json.dumps(report["first_mismatch"], indent=2, sort_keys=True))
        return 1
    print(
        "P087 classifier replay: "
        f"P033 rows={report['row_counts']['p033_fixture_rows']}, "
        f"P033 emitted={report['row_counts']['p033_emitted_precondition_rows']}, "
        f"P034/P069 joined={report['row_counts']['p034_p069_joined_rows']}, "
        f"selected square rows={report['row_counts']['selected_square_found_rows']}, "
        f"mismatches={sum(report['mismatch_counts'].values())}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
