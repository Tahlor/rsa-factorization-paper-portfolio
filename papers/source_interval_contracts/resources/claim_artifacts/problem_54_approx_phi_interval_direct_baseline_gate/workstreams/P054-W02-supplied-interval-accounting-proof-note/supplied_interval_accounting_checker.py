#!/usr/bin/env python3
"""Audit W01 supplied-phi interval rows against exact integer accounting."""

from __future__ import annotations

import argparse
import hashlib
import json
import math
from pathlib import Path
from typing import Any


WORKSTREAM_DIR = Path(__file__).resolve().parent
PROBLEM_DIR = WORKSTREAM_DIR.parents[1]
REPO_DIR = PROBLEM_DIR.parent
W01_JSON_PATH = (
    PROBLEM_DIR
    / "workstreams"
    / "P054-W01-approx-phi-interval-baseline-catalogue"
    / "approx_phi_interval_catalogue.json"
)
AUDIT_JSON_PATH = WORKSTREAM_DIR / "supplied_interval_accounting_audit.json"
MANIFEST_PATH = PROBLEM_DIR / "artifacts" / "manifest.json"
WORK_ORDER_ID = "P054-W02-supplied-interval-accounting-proof-note"


def load_json(path: Path) -> dict[str, Any]:
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def write_json(path: Path, payload: dict[str, Any]) -> None:
    path.write_text(
        json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def canonical_pairs(rows: list[dict[str, int]]) -> list[list[int]]:
    return sorted([[int(row["p"]), int(row["q"])] for row in rows])


def row_id(row: dict[str, Any], kind: str) -> str:
    if kind == "generated":
        return (
            f"{row['family']}/sample_{row['sample_id']}/"
            f"radius_{row['error_radius']}"
        )
    return f"p030_control/{row['source_fixture_id']}"


def first_p_with_f_at_most(n: int, s_hi: int, upper: int) -> int | None:
    lo, hi = 1, upper
    answer: int | None = None
    while lo <= hi:
        mid = (lo + hi) // 2
        if mid * mid + n <= s_hi * mid:
            answer = mid
            hi = mid - 1
        else:
            lo = mid + 1
    return answer


def last_p_with_f_at_least(n: int, s_lo: int, upper: int) -> int | None:
    lo, hi = 1, upper
    answer: int | None = None
    while lo <= hi:
        mid = (lo + hi) // 2
        if mid * mid + n >= s_lo * mid:
            answer = mid
            lo = mid + 1
        else:
            hi = mid - 1
    return answer


def direct_p_interval(n: int, s_lo: int, s_hi: int) -> tuple[int | None, int | None]:
    upper = math.isqrt(n)
    lo = first_p_with_f_at_most(n, s_hi, upper)
    hi = last_p_with_f_at_least(n, s_lo, upper)
    if lo is None or hi is None or lo > hi:
        return None, None
    return lo, hi


def discriminant_candidates(n: int, s_lo: int, s_hi: int) -> dict[str, Any]:
    discriminant_candidate_count = 0
    square_parity_candidate_count = 0
    recovered: list[dict[str, int]] = []
    containment_failures: list[dict[str, int]] = []
    for s in range(s_lo, s_hi + 1):
        d = s * s - 4 * n
        if d < 0:
            continue
        discriminant_candidate_count += 1
        g = math.isqrt(d)
        if g * g != d or (s - g) % 2 or (s + g) % 2:
            continue
        square_parity_candidate_count += 1
        p = (s - g) // 2
        q = (s + g) // 2
        if p <= 0 or q <= 0:
            containment_failures.append({"s": s, "D": d, "p": p, "q": q})
            continue
        if p * q == n:
            recovered.append({"p": min(p, q), "q": max(p, q), "s": s, "D": d})
        else:
            containment_failures.append({"s": s, "D": d, "p": p, "q": q})
    return {
        "discriminant_candidate_count": discriminant_candidate_count,
        "square_parity_candidate_count": square_parity_candidate_count,
        "recovered_factor_candidates": recovered,
        "invalid_square_parity_candidates": containment_failures,
    }


def direct_candidates(
    n: int, phi_lo: int, phi_hi: int, s_lo: int, s_hi: int
) -> dict[str, Any]:
    p_lo, p_hi = direct_p_interval(n, s_lo, s_hi)
    if p_lo is None or p_hi is None:
        return {
            "p_interval": None,
            "candidate_space_size": 0,
            "recovered_factor_candidates": [],
        }
    recovered: list[dict[str, int]] = []
    for p in range(p_lo, p_hi + 1):
        if n % p:
            continue
        q = n // p
        phi = (p - 1) * (q - 1)
        if phi_lo <= phi <= phi_hi:
            recovered.append({"p": min(p, q), "q": max(p, q), "phi": phi})
    return {
        "p_interval": [p_lo, p_hi],
        "candidate_space_size": p_hi - p_lo + 1,
        "recovered_factor_candidates": recovered,
    }


def row_intervals(row: dict[str, Any], kind: str) -> tuple[int, int, int, int]:
    n = int(row["N"])
    if kind == "generated":
        phi_lo, phi_hi = [int(v) for v in row["phi_interval"]]
        s_lo, s_hi = [int(v) for v in row["s_interval"]]
        return phi_lo, phi_hi, s_lo, s_hi
    phi = int(row["phi_supplied"])
    return phi, phi, n - phi + 1, n - phi + 1


def audit_one(row: dict[str, Any], kind: str) -> dict[str, Any]:
    rid = row_id(row, kind)
    n = int(row["N"])
    phi_lo, phi_hi, s_lo, s_hi = row_intervals(row, kind)
    violations: list[str] = []

    if not (0 <= phi_lo <= phi_hi):
        violations.append("invalid_phi_interval")
    if not (s_lo <= s_hi):
        violations.append("invalid_s_interval")
    if [s_lo, s_hi] != [n - phi_hi + 1, n - phi_lo + 1]:
        violations.append("phi_to_s_interval_mapping_mismatch")
    if kind == "generated":
        expected_d_interval = [s_lo * s_lo - 4 * n, s_hi * s_hi - 4 * n]
        if row.get("D_interval") != expected_d_interval:
            violations.append("D_endpoint_formula_mismatch")
        if row.get("row_type") != "generated_approx_phi_interval":
            violations.append("generated_row_type_mismatch")
    else:
        if row.get("row_type") != "p030_exact_supplied_phi_control":
            violations.append("control_row_type_mismatch")
        if row.get("control_only_not_approx_speedup_row") is not True:
            violations.append("control_not_excluded_from_approx_speedup")

    disc = discriminant_candidates(n, s_lo, s_hi)
    direct = direct_candidates(n, phi_lo, phi_hi, s_lo, s_hi)
    recorded_direct = row["direct_p_interval_baseline"]
    disc_pairs = canonical_pairs(disc["recovered_factor_candidates"])
    direct_pairs = canonical_pairs(direct["recovered_factor_candidates"])
    recorded_disc_pairs = canonical_pairs(
        row.get("discriminant_recovered_factor_candidates", [])
    )
    recorded_direct_pairs = canonical_pairs(
        recorded_direct.get("recovered_factor_candidates", [])
    )

    if disc["invalid_square_parity_candidates"]:
        violations.append("square_parity_candidate_without_factorization")
    if disc["discriminant_candidate_count"] != row["discriminant_candidate_count"]:
        violations.append("discriminant_candidate_count_mismatch")
    if disc["square_parity_candidate_count"] != row["square_parity_candidate_count"]:
        violations.append("square_parity_candidate_count_mismatch")
    if kind == "generated" and disc_pairs != recorded_disc_pairs:
        violations.append("recorded_discriminant_candidate_mismatch")
    if direct["p_interval"] != recorded_direct["p_interval"]:
        violations.append("direct_p_interval_mismatch")
    if direct["candidate_space_size"] != recorded_direct["candidate_space_size"]:
        violations.append("direct_candidate_space_size_mismatch")
    if recorded_direct["cap_status"] != "not_capped":
        violations.append("direct_path_capped")
    if recorded_direct["candidates_tested"] != recorded_direct["candidate_space_size"]:
        violations.append("direct_path_not_fully_enumerated")
    if direct_pairs != recorded_direct_pairs:
        violations.append("recorded_direct_candidate_mismatch")
    if disc_pairs != direct_pairs:
        violations.append("discriminant_direct_pair_mismatch")
    if row["accepted_candidate_cross_check"]["agree"] is not True:
        violations.append("recorded_cross_check_not_true")

    phi_failures = []
    for candidate in disc["recovered_factor_candidates"]:
        phi = n - int(candidate["s"]) + 1
        if not (phi_lo <= phi <= phi_hi):
            phi_failures.append({"s": candidate["s"], "phi": phi})
    if phi_failures:
        violations.append("discriminant_candidate_phi_outside_supplied_interval")

    missing_disc_candidates = []
    disc_by_pair = {
        (int(candidate["p"]), int(candidate["q"])): candidate
        for candidate in disc["recovered_factor_candidates"]
    }
    for candidate in direct["recovered_factor_candidates"]:
        p = int(candidate["p"])
        q = int(candidate["q"])
        s = p + q
        d = (q - p) * (q - p)
        if not (s_lo <= s <= s_hi):
            missing_disc_candidates.append({"p": p, "q": q, "reason": "s_outside"})
        elif [p, q] not in disc_pairs:
            missing_disc_candidates.append(
                {"p": p, "q": q, "s": s, "D": d, "reason": "missing_disc_pair"}
            )
        elif disc_by_pair.get((p, q), {}).get("D") != d:
            missing_disc_candidates.append(
                {"p": p, "q": q, "s": s, "D": d, "reason": "D_mismatch"}
            )
    if missing_disc_candidates:
        violations.append("direct_candidate_without_matching_discriminant_candidate")

    return {
        "row_id": rid,
        "row_type": row["row_type"],
        "violations": violations,
        "accepted_pair_count": len(disc_pairs),
        "discriminant_candidate_count": disc["discriminant_candidate_count"],
        "direct_p_candidate_space_size": direct["candidate_space_size"],
        "is_control": kind == "control",
    }


def build_audit() -> dict[str, Any]:
    catalogue = load_json(W01_JSON_PATH)
    generated = [audit_one(row, "generated") for row in catalogue["rows"]]
    controls = [audit_one(row, "control") for row in catalogue["exact_controls"]]
    all_rows = generated + controls
    violations = [
        {
            "row_id": row["row_id"],
            "row_type": row["row_type"],
            "violations": row["violations"],
        }
        for row in all_rows
        if row["violations"]
    ]
    ten_x_rows = [
        {
            "row_id": row_id(row, "generated"),
            "family": row["family"],
            "sample_id": row["sample_id"],
            "error_radius": row["error_radius"],
            "direct_p_candidate_space_size": row["direct_p_interval_baseline"][
                "candidate_space_size"
            ],
            "discriminant_candidate_count": row["discriminant_candidate_count"],
            "direct_to_discriminant_ratio": row["ten_x_gate"][
                "direct_to_discriminant_ratio"
            ],
        }
        for row in catalogue["rows"]
        if row["ten_x_gate"]["clears"]
    ]
    return {
        "schema": "p054_w02_supplied_interval_accounting_audit_v1",
        "problem_id": "problem_54",
        "work_order_id": WORK_ORDER_ID,
        "source_catalogue": str(W01_JSON_PATH.relative_to(REPO_DIR)),
        "theorem_hypotheses": [
            "N is a positive integer and the supplied phi interval is closed with integer endpoints phi_min <= phi_max.",
            "The induced s interval is the closed interval [N - phi_max + 1, N - phi_min + 1].",
            "Accepted discriminant candidates require D=s^2-4N >= 0, D a square, matching parity of s and sqrt(D), positive factors p=(s-sqrt(D))/2 and q=(s+sqrt(D))/2, and p*q=N.",
            "Direct p candidates are fully enumerated over the W01 p interval, are divisibility checked, and are accepted only when computed phi lies in the supplied interval.",
            "P030 exact supplied-phi controls are labeled controls and excluded from approximate-interval speed-up evidence.",
        ],
        "generated_row_count": len(generated),
        "exact_control_row_count": len(controls),
        "generated_rows_with_violations": sum(1 for row in generated if row["violations"]),
        "control_rows_with_violations": sum(1 for row in controls if row["violations"]),
        "all_generated_rows_hold": all(not row["violations"] for row in generated),
        "all_control_rows_hold": all(not row["violations"] for row in controls),
        "violations": violations,
        "ten_x_generated_rows": ten_x_rows,
        "claim_boundary": (
            "Exact-integer accounting for explicitly supplied phi(N) intervals "
            "on the W01 row format only; no public-N leakage, practical RSA "
            "break, Coppersmith/lattice, side-channel, GNFS, GPU, or "
            "remote-compute claim."
        ),
    }


def update_manifest(command_line: str) -> None:
    audit = build_audit()
    write_json(AUDIT_JSON_PATH, audit)
    manifest = load_json(MANIFEST_PATH)
    artifacts = [
        entry
        for entry in manifest.get("artifacts", [])
        if entry.get("work_order_id") != WORK_ORDER_ID
    ]
    parameters = {
        "source_catalogue": str(W01_JSON_PATH.relative_to(REPO_DIR)),
        "audit_mode": "exact_integer_w01_row_format",
        "generated_row_count": audit["generated_row_count"],
        "exact_control_row_count": audit["exact_control_row_count"],
    }
    for path in [
        Path(__file__).resolve(),
        AUDIT_JSON_PATH,
        WORKSTREAM_DIR / "SUPPLIED_INTERVAL_ACCOUNTING_PROOF_NOTE.md",
        WORKSTREAM_DIR / "RESULT.md",
    ]:
        if not path.exists():
            continue
        artifacts.append(
            {
                "work_order_id": WORK_ORDER_ID,
                "path": str(path.relative_to(REPO_DIR)),
                "sha256": sha256_file(path),
                "command_line": command_line,
                "parameters": parameters,
            }
        )
    manifest["artifacts"] = artifacts
    write_json(MANIFEST_PATH, manifest)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--audit-w01", action="store_true")
    parser.add_argument("--write-audit", action="store_true")
    parser.add_argument("--update-manifest", action="store_true")
    args = parser.parse_args()

    command_line = (
        "python3 "
        "problem_54_approx_phi_interval_direct_baseline_gate/workstreams/"
        "P054-W02-supplied-interval-accounting-proof-note/"
        "supplied_interval_accounting_checker.py"
    )
    if args.update_manifest:
        update_manifest(command_line + " --update-manifest")
        print(f"updated {MANIFEST_PATH.relative_to(REPO_DIR)}")
        return

    audit = build_audit()
    if args.write_audit:
        write_json(AUDIT_JSON_PATH, audit)
        print(f"wrote {AUDIT_JSON_PATH.relative_to(REPO_DIR)}")
    if args.audit_w01:
        status = "passed" if not audit["violations"] else "failed"
        print(
            f"audit {status}: {audit['generated_row_count']} generated rows, "
            f"{audit['exact_control_row_count']} controls, "
            f"{len(audit['violations'])} violating rows"
        )
        if audit["violations"]:
            print(json.dumps(audit["violations"], indent=2, sort_keys=True))
            raise SystemExit(1)
    if not (args.audit_w01 or args.write_audit):
        print(json.dumps(audit, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
