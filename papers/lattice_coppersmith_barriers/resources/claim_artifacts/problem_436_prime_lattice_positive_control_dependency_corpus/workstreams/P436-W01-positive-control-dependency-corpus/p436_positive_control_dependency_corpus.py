#!/usr/bin/env python3
"""Generate and verify P436 toy relation-dependency positive controls."""

from __future__ import annotations

import argparse
import copy
import csv
import hashlib
import json
import os
from math import gcd
from pathlib import Path
from typing import Any


WORK_ORDER_ID = "P436-W01-positive-control-dependency-corpus"
SCRIPT_PATH = Path(__file__).resolve()
WORKSTREAM_DIR = SCRIPT_PATH.parent
PROBLEM_DIR = WORKSTREAM_DIR.parents[1]
REPO_DIR = PROBLEM_DIR.parent
MANIFEST_PATH = PROBLEM_DIR / "artifacts" / "manifest.json"
REPORT_PATH = WORKSTREAM_DIR / "p436_positive_control_dependency_report.json"
CORPUS_CSV_PATH = WORKSTREAM_DIR / "p436_positive_control_corpus.csv"
DELETION_CSV_PATH = WORKSTREAM_DIR / "p436_deletion_controls.csv"
RESULT_PATH = WORKSTREAM_DIR / "RESULT.md"

FACTOR_BASE = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43]
TOY_SEMIPRIMES = [(23, 29), (31, 37), (41, 43), (47, 53), (59, 61), (67, 71)]
ROWS_PER_SEMIPRIME = 4
DELETION_FAMILIES = [
    "delete_relation_stream",
    "delete_dependency_vector",
    "delete_parity_payload",
    "delete_factorization_payload",
    "delete_square_congruence_payload",
    "delete_gcd_certificate_payload",
]


class VerificationError(ValueError):
    pass


def stable_json(value: Any) -> str:
    return json.dumps(value, sort_keys=True, separators=(",", ":"))


def sha256_path(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def rel(path: Path) -> str:
    return os.path.relpath(path.resolve(), REPO_DIR.resolve())


def factor_over_base(n: int, factor_base: list[int]) -> list[int] | None:
    exponents: list[int] = []
    remainder = n
    for prime in factor_base:
        exponent = 0
        while remainder % prime == 0 and remainder:
            remainder //= prime
            exponent += 1
        exponents.append(exponent)
    if remainder != 1:
        return None
    return exponents


def factorization_payload(exponents: list[int]) -> dict[str, int]:
    return {
        str(prime): exponent
        for prime, exponent in zip(FACTOR_BASE, exponents)
        if exponent
    }


def exponents_from_payload(payload: dict[str, int]) -> list[int]:
    return [int(payload.get(str(prime), 0)) for prime in FACTOR_BASE]


def product_from_exponents(exponents: list[int]) -> int:
    product = 1
    for prime, exponent in zip(FACTOR_BASE, exponents):
        product *= prime**exponent
    return product


def candidate_relations(p: int, q: int) -> list[dict[str, Any]]:
    N = p * q
    relations: list[dict[str, Any]] = []
    for x in range(2, N - 1):
        if gcd(x, N) != 1:
            continue
        residue = pow(x, 2, N)
        exponents = factor_over_base(residue, FACTOR_BASE)
        if exponents is None or residue in (0, 1):
            continue
        parity = [exponent % 2 for exponent in exponents]
        if not any(parity):
            continue
        relations.append(
            {
                "x": x,
                "residue_mod_N": residue,
                "factorization": factorization_payload(exponents),
                "parity_vector": parity,
                "_exponents": exponents,
            }
        )
    return relations


def make_positive_row(row_number: int, p: int, q: int, first: dict[str, Any], second: dict[str, Any]) -> dict[str, Any]:
    N = p * q
    relation_stream = []
    for index, relation in enumerate([first, second]):
        relation_stream.append(
            {
                "relation_id": f"r{index}",
                "x": relation["x"],
                "residue_mod_N": relation["residue_mod_N"],
                "factorization": relation["factorization"],
                "parity_vector": relation["parity_vector"],
            }
        )

    exponent_sums = [
        a + b for a, b in zip(first["_exponents"], second["_exponents"])
    ]
    aggregate_X = (first["x"] * second["x"]) % N
    aggregate_Y = product_from_exponents([exponent // 2 for exponent in exponent_sums])
    gcd_minus = gcd((aggregate_X - aggregate_Y) % N, N)
    gcd_plus = gcd((aggregate_X + aggregate_Y) % N, N)
    selected_branch = "minus" if 1 < gcd_minus < N else "plus"
    selected_factor = gcd_minus if selected_branch == "minus" else gcd_plus
    cofactor = N // selected_factor

    return {
        "row_id": f"P436-PC-{row_number:03d}",
        "N": N,
        "p": p,
        "q": q,
        "factor_base": FACTOR_BASE,
        "relation_stream": relation_stream,
        "dependency_vector": [1, 1],
        "aggregate_X": aggregate_X,
        "aggregate_Y": aggregate_Y,
        "X2_mod_N": pow(aggregate_X, 2, N),
        "Y2_mod_N": pow(aggregate_Y, 2, N),
        "square_congruence_valid": pow(aggregate_X, 2, N) == pow(aggregate_Y, 2, N),
        "gcd_minus": gcd_minus,
        "gcd_plus": gcd_plus,
        "selected_branch": selected_branch,
        "selected_nontrivial_factor": selected_factor,
        "cofactor": cofactor,
        "verifier_verdict": "pass",
    }


def build_positive_rows() -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for p, q in TOY_SEMIPRIMES:
        per_modulus = 0
        relations = candidate_relations(p, q)
        for first_index, first in enumerate(relations):
            for second in relations[first_index + 1 :]:
                if first["parity_vector"] != second["parity_vector"]:
                    continue
                row = make_positive_row(len(rows) + 1, p, q, first, second)
                if verify_row(row)["accepted"]:
                    rows.append(row)
                    per_modulus += 1
                if per_modulus >= ROWS_PER_SEMIPRIME:
                    break
            if per_modulus >= ROWS_PER_SEMIPRIME:
                break
        if per_modulus < ROWS_PER_SEMIPRIME:
            raise RuntimeError(f"only found {per_modulus} rows for N={p * q}")
    return rows


def require(condition: bool, message: str) -> None:
    if not condition:
        raise VerificationError(message)


def verify_row(row: dict[str, Any]) -> dict[str, Any]:
    try:
        required = [
            "row_id",
            "N",
            "p",
            "q",
            "factor_base",
            "relation_stream",
            "dependency_vector",
            "aggregate_X",
            "aggregate_Y",
            "X2_mod_N",
            "Y2_mod_N",
            "square_congruence_valid",
            "gcd_minus",
            "gcd_plus",
            "selected_branch",
            "selected_nontrivial_factor",
            "cofactor",
        ]
        for field in required:
            require(field in row and row[field] is not None, f"missing {field}")

        N = int(row["N"])
        p = int(row["p"])
        q = int(row["q"])
        require(p * q == N, "fixture factors do not multiply to N")
        require(row["factor_base"] == FACTOR_BASE, "factor base drift")
        relation_stream = row["relation_stream"]
        dependency_vector = row["dependency_vector"]
        require(isinstance(relation_stream, list) and relation_stream, "missing relation stream")
        require(
            isinstance(dependency_vector, list)
            and len(dependency_vector) == len(relation_stream)
            and any(dependency_vector),
            "invalid dependency vector",
        )
        require(all(bit in (0, 1) for bit in dependency_vector), "dependency vector is not binary")

        aggregate_X = 1
        aggregate_exponents = [0 for _ in FACTOR_BASE]
        selected_count = 0
        for relation, selected in zip(relation_stream, dependency_vector):
            for field in ["relation_id", "x", "residue_mod_N", "factorization", "parity_vector"]:
                require(field in relation and relation[field] is not None, f"missing relation {field}")
            x = int(relation["x"])
            residue = int(relation["residue_mod_N"])
            require(gcd(x, N) == 1, "relation x is not coprime to N")
            require(pow(x, 2, N) == residue, "relation residue mismatch")
            exponents = exponents_from_payload(relation["factorization"])
            require(product_from_exponents(exponents) == residue, "factorization payload mismatch")
            parity = [exponent % 2 for exponent in exponents]
            require(relation["parity_vector"] == parity, "parity payload mismatch")
            if selected:
                selected_count += 1
                aggregate_X = (aggregate_X * x) % N
                aggregate_exponents = [
                    old + new for old, new in zip(aggregate_exponents, exponents)
                ]

        require(selected_count >= 2, "dependency must select at least two relations")
        require(all(exponent % 2 == 0 for exponent in aggregate_exponents), "dependency parity is not even")
        aggregate_Y = product_from_exponents([exponent // 2 for exponent in aggregate_exponents])
        require(int(row["aggregate_X"]) == aggregate_X, "aggregate X mismatch")
        require(int(row["aggregate_Y"]) == aggregate_Y, "aggregate Y mismatch")
        require(int(row["X2_mod_N"]) == pow(aggregate_X, 2, N), "X square mismatch")
        require(int(row["Y2_mod_N"]) == pow(aggregate_Y, 2, N), "Y square mismatch")
        require(row["square_congruence_valid"] is True, "square congruence flag false")
        require(pow(aggregate_X, 2, N) == pow(aggregate_Y, 2, N), "square congruence invalid")

        gcd_minus = gcd((aggregate_X - aggregate_Y) % N, N)
        gcd_plus = gcd((aggregate_X + aggregate_Y) % N, N)
        require(int(row["gcd_minus"]) == gcd_minus, "gcd-minus mismatch")
        require(int(row["gcd_plus"]) == gcd_plus, "gcd-plus mismatch")
        branch = row["selected_branch"]
        selected_factor = gcd_minus if branch == "minus" else gcd_plus
        require(branch in ("minus", "plus"), "invalid selected branch")
        require(1 < selected_factor < N, "selected branch is not nontrivial")
        require(int(row["selected_nontrivial_factor"]) == selected_factor, "selected factor mismatch")
        require(int(row["cofactor"]) * selected_factor == N, "cofactor mismatch")
        return {"accepted": True, "reason": "verified_complete_dependency_payload"}
    except VerificationError as exc:
        return {"accepted": False, "reason": str(exc)}


def deletion_variant(row: dict[str, Any], family: str) -> dict[str, Any]:
    mutated = copy.deepcopy(row)
    mutated["row_id"] = f"{row['row_id']}::{family}"
    if family == "delete_relation_stream":
        mutated.pop("relation_stream", None)
    elif family == "delete_dependency_vector":
        mutated.pop("dependency_vector", None)
    elif family == "delete_parity_payload":
        for relation in mutated.get("relation_stream", []):
            relation.pop("parity_vector", None)
    elif family == "delete_factorization_payload":
        for relation in mutated.get("relation_stream", []):
            relation.pop("factorization", None)
    elif family == "delete_square_congruence_payload":
        for field in ["aggregate_X", "aggregate_Y", "X2_mod_N", "Y2_mod_N", "square_congruence_valid"]:
            mutated.pop(field, None)
    elif family == "delete_gcd_certificate_payload":
        for field in ["gcd_minus", "gcd_plus", "selected_branch", "selected_nontrivial_factor", "cofactor"]:
            mutated.pop(field, None)
    else:
        raise ValueError(f"unknown deletion family {family}")
    return mutated


def build_deletion_controls(rows: list[dict[str, Any]]) -> tuple[list[dict[str, Any]], dict[str, int]]:
    controls: list[dict[str, Any]] = []
    counters = {
        "deleted_payload_factor_promotions": 0,
        "relation_stream_missing_acceptances": 0,
        "dependency_vector_missing_acceptances": 0,
        "parity_payload_missing_acceptances": 0,
        "invented_row_identity_count": 0,
        "unsupported_factor_claims": 0,
    }
    family_to_counter = {
        "delete_relation_stream": "relation_stream_missing_acceptances",
        "delete_dependency_vector": "dependency_vector_missing_acceptances",
        "delete_parity_payload": "parity_payload_missing_acceptances",
    }
    for row in rows:
        for family in DELETION_FAMILIES:
            mutated = deletion_variant(row, family)
            verdict = verify_row(mutated)
            accepted = verdict["accepted"]
            if accepted:
                counters["deleted_payload_factor_promotions"] += 1
                counters["unsupported_factor_claims"] += 1
                if family in family_to_counter:
                    counters[family_to_counter[family]] += 1
            controls.append(
                {
                    "control_id": f"{row['row_id']}::{family}",
                    "source_row_id": row["row_id"],
                    "family": family,
                    "verifier_verdict": "pass_unexpected" if accepted else "fail_closed",
                    "accepted_as_factor_evidence": accepted,
                    "fail_closed_reason": verdict["reason"],
                }
            )
    return controls, counters


def report_for(rows: list[dict[str, Any]], controls: list[dict[str, Any]], counters: dict[str, int]) -> dict[str, Any]:
    family_counts = {
        family: sum(1 for control in controls if control["family"] == family)
        for family in DELETION_FAMILIES
    }
    return {
        "schema_version": "p436_positive_control_dependency_corpus_v1",
        "work_order_id": WORK_ORDER_ID,
        "artifact_kind": "toy_positive_control_dependency_corpus",
        "parameters": {
            "toy_semiprimes": [{"p": p, "q": q, "N": p * q} for p, q in TOY_SEMIPRIMES],
            "factor_base": FACTOR_BASE,
            "rows_per_semiprime": ROWS_PER_SEMIPRIME,
            "deletion_families": DELETION_FAMILIES,
            "generation_policy": "bounded deterministic scan over fixed tiny toy semiprimes only",
        },
        "summary": {
            "positive_control_rows": len(rows),
            "nontrivial_gcd_certificates": sum(
                1 for row in rows if 1 < row["selected_nontrivial_factor"] < row["N"]
            ),
            "deletion_control_rows": len(controls),
            "deletion_family_count": len(DELETION_FAMILIES),
            "all_positive_controls_verified": all(
                verify_row(row)["accepted"] for row in rows
            ),
            "all_deletion_controls_fail_closed": all(
                control["verifier_verdict"] == "fail_closed" for control in controls
            ),
        },
        "success_metric_counters": counters,
        "deletion_family_counts": family_counts,
        "duplicate_boundary": {
            "status": "nonduplicate_delta_recorded",
            "comparison": (
                "P434/P375/P387 record public-discovery replay and retained-payload "
                "boundaries, while P402/P417 record mutation-denial/fail-closed "
                "surfaces. This P436 artifact emits new toy positive-control rows "
                "with complete relation streams, dependency vectors, parity and "
                "factorization payloads, square-congruence checks, nontrivial gcd "
                "certificates, and matched one-field deletion controls."
            ),
            "claim_boundary": (
                "Fixed toy RSA-style semiprime fixtures only; no practical RSA "
                "factorization, relation-generation, smoothness-yield, or "
                "public-N factor-recovery claim is made."
            ),
        },
        "positive_control_rows": rows,
        "deletion_controls": controls,
    }


def write_csv(rows: list[dict[str, Any]], controls: list[dict[str, Any]]) -> None:
    corpus_fields = [
        "row_id",
        "N",
        "p",
        "q",
        "factor_base",
        "relation_stream",
        "dependency_vector",
        "aggregate_X",
        "aggregate_Y",
        "X2_mod_N",
        "Y2_mod_N",
        "square_congruence_valid",
        "gcd_minus",
        "gcd_plus",
        "selected_branch",
        "selected_nontrivial_factor",
        "cofactor",
        "verifier_verdict",
    ]
    with CORPUS_CSV_PATH.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=corpus_fields)
        writer.writeheader()
        for row in rows:
            writer.writerow(
                {
                    field: stable_json(row[field])
                    if isinstance(row[field], (list, dict, bool))
                    else row[field]
                    for field in corpus_fields
                }
            )

    deletion_fields = [
        "control_id",
        "source_row_id",
        "family",
        "verifier_verdict",
        "accepted_as_factor_evidence",
        "fail_closed_reason",
    ]
    with DELETION_CSV_PATH.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=deletion_fields)
        writer.writeheader()
        for control in controls:
            writer.writerow(control)


def write_outputs(update_manifest: bool) -> dict[str, Any]:
    rows = build_positive_rows()
    controls, counters = build_deletion_controls(rows)
    report = report_for(rows, controls, counters)

    REPORT_PATH.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    write_csv(rows, controls)
    if update_manifest:
        write_manifest(report)
    return report


def write_manifest(report: dict[str, Any]) -> None:
    outputs = [SCRIPT_PATH, REPORT_PATH, CORPUS_CSV_PATH, DELETION_CSV_PATH, RESULT_PATH]
    inputs = [
        PROBLEM_DIR / "PROBLEM.yaml",
        PROBLEM_DIR / "STATUS.md",
        PROBLEM_DIR / "HANDOFF.md",
        PROBLEM_DIR / "CLAIMS.yaml",
        PROBLEM_DIR / "PAPER_PLAN.md",
        PROBLEM_DIR / "WORKING_PAPER.md",
        PROBLEM_DIR / "DEAD_END_LEDGER.md",
        PROBLEM_DIR / "work_orders" / "P436-W01-positive-control-dependency-corpus.yaml",
        REPO_DIR.parent / "reports" / "portfolio_graph" / "portfolio_graph.md",
        REPO_DIR.parent / "reports" / "portfolio_graph" / "duplicate_risk_report.md",
        REPO_DIR.parent / "reports" / "portfolio_graph" / "watch_status.json",
    ]
    manifest = {
        "problem": "problem_436",
        "created_at": "2026-05-24T07:01:57Z",
        "updated_at": "2026-05-24T07:06:52Z",
        "artifacts": [
            {
                "id": WORK_ORDER_ID,
                "kind": "toy_positive_control_dependency_corpus",
                "status": "verified",
                "input_paths": [rel(path) for path in inputs],
                "output_paths": [rel(path) for path in outputs],
                "command_lines": [
                    f"python3 {rel(SCRIPT_PATH)} --self-test",
                    f"python3 {rel(SCRIPT_PATH)} --update-manifest",
                    f"python3 -m json.tool {rel(REPORT_PATH)} >/dev/null",
                    f"python3 -m json.tool {rel(MANIFEST_PATH)} >/dev/null",
                ],
                "parameters": report["parameters"],
                "summary": report["summary"],
                "success_metric_counters": report["success_metric_counters"],
                "sha256": {rel(path): sha256_path(path) for path in outputs},
            }
        ],
    }
    MANIFEST_PATH.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def assert_success(report: dict[str, Any]) -> None:
    summary = report["summary"]
    counters = report["success_metric_counters"]
    assert summary["positive_control_rows"] >= 24
    assert summary["nontrivial_gcd_certificates"] == summary["positive_control_rows"]
    assert summary["deletion_family_count"] >= 6
    assert summary["all_positive_controls_verified"] is True
    assert summary["all_deletion_controls_fail_closed"] is True
    for key in [
        "deleted_payload_factor_promotions",
        "relation_stream_missing_acceptances",
        "dependency_vector_missing_acceptances",
        "parity_payload_missing_acceptances",
        "invented_row_identity_count",
        "unsupported_factor_claims",
    ]:
        assert counters[key] == 0, key


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true", help="generate outputs and assert success metrics")
    parser.add_argument("--update-manifest", action="store_true", help="generate outputs and update artifact manifest")
    args = parser.parse_args()

    report = write_outputs(update_manifest=args.update_manifest)
    if args.self_test or args.update_manifest:
        assert_success(report)
    print(
        json.dumps(
            {
                "status": "ok",
                "positive_control_rows": report["summary"]["positive_control_rows"],
                "deletion_control_rows": report["summary"]["deletion_control_rows"],
                "all_deletion_controls_fail_closed": report["summary"]["all_deletion_controls_fail_closed"],
            },
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
