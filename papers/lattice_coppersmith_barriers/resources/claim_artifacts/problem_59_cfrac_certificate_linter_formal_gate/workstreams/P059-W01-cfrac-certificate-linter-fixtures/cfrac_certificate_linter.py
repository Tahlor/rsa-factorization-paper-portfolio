#!/usr/bin/env python3
"""Build and replay compact P059 CFRAC square-congruence fixtures."""

from __future__ import annotations

import argparse
import copy
import hashlib
import json
import math
from collections import Counter
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[3]
PROBLEM = ROOT / "problem_59_cfrac_certificate_linter_formal_gate"
WORKSTREAM = PROBLEM / "workstreams" / "P059-W01-cfrac-certificate-linter-fixtures"
FIXTURE_PATH = WORKSTREAM / "cfrac_certificate_linter_fixtures.json"
RESULT_PATH = WORKSTREAM / "cfrac_certificate_linter_result.json"
RESULT_NOTE_PATH = WORKSTREAM / "RESULT.md"
MANIFEST_PATH = PROBLEM / "artifacts" / "manifest.json"

W03_JSON = ROOT / "problem_14_continued_fraction_square_relation_barrier" / "workstreams" / "P014-W03-cfrac-certificate-check" / "cfrac_certificate_result.json"
W03_RESULT = ROOT / "problem_14_continued_fraction_square_relation_barrier" / "workstreams" / "P014-W03-cfrac-certificate-check" / "RESULT.md"
W04_JSON = ROOT / "problem_14_continued_fraction_square_relation_barrier" / "workstreams" / "P014-W04-cfrac-y-construction-correction" / "cfrac_y_correction_result.json"
W04_RESULT = ROOT / "problem_14_continued_fraction_square_relation_barrier" / "workstreams" / "P014-W04-cfrac-y-construction-correction" / "RESULT.md"
P011_SPEC = ROOT / "problem_11_proof_carrying_factor_certificate_kernel" / "workstreams" / "P011-W02-certificate-format-spec" / "CERTIFICATE_FORMAT.md"

SOURCE_PATHS = [W03_JSON, W03_RESULT, W04_JSON, W04_RESULT, P011_SPEC]

FORMAT = "p011-factor-certificate-v1"
ACCEPT = "accept"
REJECT = "reject"
REASON_ACCEPT = "ACCEPT"
REASON_MISSING_FIELD = "MISSING_FIELD"
REASON_BAD_BRANCH = "BAD_BRANCH"
REASON_SQUARE_MISMATCH = "SQUARE_CONGRUENCE_MISMATCH"
REASON_GCD_EQUALITY_MISMATCH = "GCD_EQUALITY_MISMATCH"
REASON_DECLARED_GCD_MISMATCH = "DECLARED_GCD_MISMATCH"
REASON_STRICT_BOUNDS = "STRICT_NONTRIVIAL_BOUNDS"

FINITE_CLAIM_BOUNDARY = (
    "This artifact checks only the finite named P014/P011 supplied "
    "square-congruence fixture rows in cfrac_certificate_linter_fixtures.json. "
    "It does not certify relation generation, CFRAC speed, asymptotic behavior, "
    "GNFS behavior, practical RSA breakage, or any row outside this fixture set."
)


def rel(path: Path) -> str:
    return path.resolve().relative_to(ROOT).as_posix()


def read_json(path: Path) -> Any:
    return json.loads(path.read_text())


def write_json(path: Path, obj: Any) -> None:
    path.write_text(json.dumps(obj, indent=2, sort_keys=True) + "\n")


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def source_digests() -> dict[str, str]:
    return {rel(path): sha256_file(path) for path in SOURCE_PATHS}


def make_certificate(N: int, x: int, y: int, branch: str, d: int) -> dict[str, Any]:
    return {
        "format": FORMAT,
        "variant": f"square_congruence_gcd_{branch}",
        "N": N,
        "x": x,
        "y": y,
        "branch": branch,
        "d": d,
        "congruence_mod_N": {
            "x_squared_mod_N": pow(x, 2, N),
            "y_squared_mod_N": pow(y, 2, N),
        },
        "gcd_equality": {
            "branch": branch,
            "value": math.gcd(max(x - y, 0), N) if branch == "minus" else math.gcd(x + y, N),
        },
        "strict_bounds": {
            "one_lt_d": 1 < d,
            "d_lt_N": d < N,
        },
    }


def fixture_row(
    row_id: str,
    row_class: str,
    source_artifact_path: Path,
    source_row_id: str | None,
    N: int,
    x: int,
    y: int,
    branch: str,
    declared_d: int,
    expected_outcome: str,
    expected_reason_code: str,
    lean_ready: bool,
    source_notes: dict[str, Any] | None = None,
    certificate_override: dict[str, Any] | None = None,
) -> dict[str, Any]:
    certificate = certificate_override if certificate_override is not None else make_certificate(N, x, y, branch, declared_d)
    return {
        "id": row_id,
        "row_class": row_class,
        "source_artifact_path": rel(source_artifact_path),
        "source_row_id": source_row_id,
        "N": N,
        "x": x,
        "y": y,
        "branch": branch,
        "declared_d": declared_d,
        "expected_outcome": expected_outcome,
        "expected_reason_code": expected_reason_code,
        "lean_ready": lean_ready,
        "source_notes": source_notes or {},
        "certificate": certificate,
    }


def row_n_by_id(w04: dict[str, Any]) -> dict[str, int]:
    return {row["sample_id"]: row["N"] for row in w04["row_summaries"]}


def build_fixture_set() -> dict[str, Any]:
    w03 = read_json(W03_JSON)
    w04 = read_json(W04_JSON)
    row_to_n = row_n_by_id(w04)
    rows: list[dict[str, Any]] = []

    for row in w03["row_summaries"]:
        for index, sample in enumerate(row.get("factor_recovery_sample", [])):
            source_row_id = f"{row['sample_id']}:factor_recovery_sample[{index}]"
            rows.append(
                fixture_row(
                    row_id=f"w03_original_malformed_{source_row_id.replace(':', '_').replace('[', '_').replace(']', '')}",
                    row_class="w03_original_malformed_compact",
                    source_artifact_path=W03_JSON,
                    source_row_id=source_row_id,
                    N=row["N"],
                    x=sample["x_mod_N"],
                    y=sample["y_mod_N"],
                    branch=sample["gcd_side"],
                    declared_d=sample["factor"],
                    expected_outcome=REJECT,
                    expected_reason_code=REASON_SQUARE_MISMATCH,
                    lean_ready=True,
                    source_notes={
                        "dependency_size": sample["dependency_size"],
                        "first_convergent_index": sample["first_convergent_index"],
                        "last_convergent_index": sample["last_convergent_index"],
                    },
                )
            )

    for record in w04["w02_compact_record_comparison"]["records"]:
        N = row_to_n[record["row_id"]]
        x = record["original_x_mod_N"]
        y = record["corrected_y_mod_N"]
        if record["decision"] == "repairable_with_corrected_y":
            p011_minus_gcd = math.gcd(max(x - y, 0), N)
            p011_plus_gcd = math.gcd(x + y, N)
            if 1 < p011_minus_gcd < N:
                branch = "minus"
                declared_d = p011_minus_gcd
            else:
                branch = "plus"
                declared_d = p011_plus_gcd
            rows.append(
                fixture_row(
                    row_id=f"w04_compact_repair_{record['record_id'].replace(':', '_').replace('[', '_').replace(']', '')}",
                    row_class="w04_repairable_corrected_compact",
                    source_artifact_path=W04_JSON,
                    source_row_id=record["record_id"],
                    N=N,
                    x=x,
                    y=y,
                    branch=branch,
                    declared_d=declared_d,
                    expected_outcome=ACCEPT,
                    expected_reason_code=REASON_ACCEPT,
                    lean_ready=True,
                    source_notes={
                        "decision": record["decision"],
                        "p011_minus_gcd": p011_minus_gcd,
                        "p011_plus_gcd": p011_plus_gcd,
                    },
                )
            )
        elif record["decision"] == "excluded_trivial_under_corrected_formula":
            branch = "minus"
            declared_d = record["corrected_minus_gcd"]
            rows.append(
                fixture_row(
                    row_id=f"w04_compact_trivial_{record['record_id'].replace(':', '_').replace('[', '_').replace(']', '')}",
                    row_class="w04_corrected_but_trivial_compact",
                    source_artifact_path=W04_JSON,
                    source_row_id=record["record_id"],
                    N=N,
                    x=x,
                    y=y,
                    branch=branch,
                    declared_d=declared_d,
                    expected_outcome=REJECT,
                    expected_reason_code=REASON_STRICT_BOUNDS,
                    lean_ready=True,
                    source_notes={"decision": record["decision"]},
                )
            )
        else:
            raise ValueError(f"unexpected compact decision: {record['decision']}")

    sample_targets = ["32-0", "40-0", "48-0", "56-0"]
    for target in sample_targets:
        index, cert = next(
            (i, c) for i, c in enumerate(w04["corrected_certificates"]) if c["row_id"] == target
        )
        rows.append(
            fixture_row(
                row_id=f"w04_corrected_certificate_{index}_{target}",
                row_class="w04_corrected_certificate_sample",
                source_artifact_path=W04_JSON,
                source_row_id=f"corrected_certificates[{index}]",
                N=row_to_n[cert["row_id"]],
                x=cert["x_mod_N"],
                y=cert["corrected_y_mod_N"],
                branch=cert["gcd_side"],
                declared_d=cert["factor"],
                expected_outcome=ACCEPT,
                expected_reason_code=REASON_ACCEPT,
                lean_ready=True,
                source_notes={
                    "corrected_certificate_row_id": cert["row_id"],
                    "dependency_size": cert["dependency_size"],
                    "first_convergent_index": cert["first_convergent_index"],
                    "last_convergent_index": cert["last_convergent_index"],
                },
            )
        )

    base = rows[-4]
    missing_cert = copy.deepcopy(base["certificate"])
    missing_cert.pop("y")
    rows.append(
        fixture_row(
            row_id="deliberate_missing_y_field",
            row_class="deliberate_malformed_dependency",
            source_artifact_path=W04_JSON,
            source_row_id=base["source_row_id"],
            N=base["N"],
            x=base["x"],
            y=base["y"],
            branch=base["branch"],
            declared_d=base["declared_d"],
            expected_outcome=REJECT,
            expected_reason_code=REASON_MISSING_FIELD,
            lean_ready=False,
            source_notes={"mutation": "certificate.y omitted"},
            certificate_override=missing_cert,
        )
    )

    bad_branch_cert = copy.deepcopy(base["certificate"])
    bad_branch_cert["branch"] = "sideways"
    bad_branch_cert["gcd_equality"]["branch"] = "sideways"
    rows.append(
        fixture_row(
            row_id="deliberate_wrong_branch",
            row_class="deliberate_malformed_dependency",
            source_artifact_path=W04_JSON,
            source_row_id=base["source_row_id"],
            N=base["N"],
            x=base["x"],
            y=base["y"],
            branch="sideways",
            declared_d=base["declared_d"],
            expected_outcome=REJECT,
            expected_reason_code=REASON_BAD_BRANCH,
            lean_ready=False,
            source_notes={"mutation": "certificate.branch and gcd_equality.branch set outside vocabulary"},
            certificate_override=bad_branch_cert,
        )
    )

    mismatched_d_cert = copy.deepcopy(base["certificate"])
    mismatched_d_cert["d"] = base["declared_d"] + 1
    mismatched_d_cert["strict_bounds"] = {"one_lt_d": True, "d_lt_N": True}
    rows.append(
        fixture_row(
            row_id="deliberate_mismatched_declared_gcd",
            row_class="deliberate_malformed_dependency",
            source_artifact_path=W04_JSON,
            source_row_id=base["source_row_id"],
            N=base["N"],
            x=base["x"],
            y=base["y"],
            branch=base["branch"],
            declared_d=base["declared_d"] + 1,
            expected_outcome=REJECT,
            expected_reason_code=REASON_DECLARED_GCD_MISMATCH,
            lean_ready=False,
            source_notes={"mutation": "certificate.d incremented while gcd_equality.value remains recomputed value"},
            certificate_override=mismatched_d_cert,
        )
    )

    bounds_cert = make_certificate(base["N"], base["y"], base["y"], "minus", base["N"])
    rows.append(
        fixture_row(
            row_id="deliberate_failed_strict_nontrivial_bounds",
            row_class="deliberate_malformed_dependency",
            source_artifact_path=W04_JSON,
            source_row_id=base["source_row_id"],
            N=base["N"],
            x=base["y"],
            y=base["y"],
            branch="minus",
            declared_d=base["N"],
            expected_outcome=REJECT,
            expected_reason_code=REASON_STRICT_BOUNDS,
            lean_ready=False,
            source_notes={"mutation": "x=y so minus gcd is N"},
            certificate_override=bounds_cert,
        )
    )

    return {
        "fixture_set": "P059-W01-cfrac-certificate-linter-fixtures",
        "work_order_id": "P059-W01-cfrac-certificate-linter-fixtures",
        "source_digests": source_digests(),
        "reason_code_vocabulary": [
            REASON_ACCEPT,
            REASON_MISSING_FIELD,
            REASON_BAD_BRANCH,
            REASON_SQUARE_MISMATCH,
            REASON_GCD_EQUALITY_MISMATCH,
            REASON_DECLARED_GCD_MISMATCH,
            REASON_STRICT_BOUNDS,
        ],
        "claim_boundary": FINITE_CLAIM_BOUNDARY,
        "cases": rows,
    }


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

    N = cert["N"]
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

    x2 = pow(x, 2, N)
    y2 = pow(y, 2, N)
    diagnostics["x_squared_mod_N"] = x2
    diagnostics["y_squared_mod_N"] = y2
    if x2 != y2:
        return REJECT, REASON_SQUARE_MISMATCH, diagnostics

    observed_gcd = math.gcd(max(x - y, 0), N) if branch == "minus" else math.gcd(x + y, N)
    diagnostics["observed_gcd"] = observed_gcd
    if cert["gcd_equality"]["value"] != observed_gcd:
        diagnostics["declared_gcd_equality_value"] = cert["gcd_equality"]["value"]
        return REJECT, REASON_GCD_EQUALITY_MISMATCH, diagnostics

    if d != observed_gcd:
        diagnostics["declared_d"] = d
        return REJECT, REASON_DECLARED_GCD_MISMATCH, diagnostics

    strict = cert["strict_bounds"]
    if strict["one_lt_d"] is not True or strict["d_lt_N"] is not True or not (1 < d < N):
        diagnostics["strict_bounds"] = strict
        return REJECT, REASON_STRICT_BOUNDS, diagnostics

    return ACCEPT, REASON_ACCEPT, diagnostics


def replay_fixture(fixture: dict[str, Any]) -> dict[str, Any]:
    row_results = []
    mismatch_count = 0
    for case in fixture["cases"]:
        observed_outcome, observed_reason, diagnostics = lint_certificate(case["certificate"])
        mismatch = (
            observed_outcome != case["expected_outcome"]
            or observed_reason != case["expected_reason_code"]
        )
        mismatch_count += int(mismatch)
        row_results.append(
            {
                "id": case["id"],
                "source_row_id": case["source_row_id"],
                "row_class": case["row_class"],
                "expected_outcome": case["expected_outcome"],
                "expected_reason_code": case["expected_reason_code"],
                "observed_outcome": observed_outcome,
                "observed_reason_code": observed_reason,
                "mismatch": mismatch,
                "lean_ready": case["lean_ready"],
                "diagnostics": diagnostics,
            }
        )

    expected_outcomes = Counter(case["expected_outcome"] for case in fixture["cases"])
    expected_reasons = Counter(case["expected_reason_code"] for case in fixture["cases"])
    observed_reasons = Counter(row["observed_reason_code"] for row in row_results)
    class_counts = Counter(case["row_class"] for case in fixture["cases"])
    accepted_w04_sample_bits = sorted(
        {
            case["source_notes"]["corrected_certificate_row_id"].split("-")[0]
            for case in fixture["cases"]
            if case["row_class"] == "w04_corrected_certificate_sample"
            and case["expected_outcome"] == ACCEPT
        }
    )

    return {
        "work_order_id": fixture["work_order_id"],
        "fixture_path": rel(FIXTURE_PATH),
        "row_count": len(fixture["cases"]),
        "counts_by_expected_outcome": dict(sorted(expected_outcomes.items())),
        "counts_by_expected_reason_code": dict(sorted(expected_reasons.items())),
        "observed_reason_codes": dict(sorted(observed_reasons.items())),
        "row_class_counts": dict(sorted(class_counts.items())),
        "accepted_w04_corrected_certificate_sample_bits": accepted_w04_sample_bits,
        "mismatch_count": mismatch_count,
        "mismatches": [row for row in row_results if row["mismatch"]],
        "row_results": row_results,
        "source_digests": source_digests(),
        "finite_claim_boundary": FINITE_CLAIM_BOUNDARY,
    }


def update_manifest() -> None:
    if MANIFEST_PATH.exists():
        manifest = read_json(MANIFEST_PATH)
    else:
        manifest = {"problem": "problem_59", "artifacts": []}

    descriptions = {
        FIXTURE_PATH: "Compact P059 CFRAC supplied-certificate accept/reject fixture table.",
        Path(__file__).resolve(): "Deterministic pure-Python linter and fixture builder for P059-W01.",
        RESULT_PATH: "JSON replay result for the compact P059 fixture table.",
        RESULT_NOTE_PATH: "Human-readable result note with commands, criteria, and claim boundary.",
    }
    commands = {
        FIXTURE_PATH: f"python3 {rel(Path(__file__).resolve())} --refresh-fixtures",
        Path(__file__).resolve(): "n/a: source file",
        RESULT_PATH: f"python3 {rel(Path(__file__).resolve())} --self-test",
        RESULT_NOTE_PATH: "written as P059-W01 result note",
    }
    retained = [
        entry
        for entry in manifest.get("artifacts", [])
        if entry.get("path") not in {rel(path) for path in descriptions}
    ]
    for path, description in descriptions.items():
        retained.append(
            {
                "path": rel(path),
                "sha256": sha256_file(path),
                "command": commands[path],
                "description": description,
            }
        )
    manifest["artifacts"] = sorted(retained, key=lambda entry: entry["path"])
    write_json(MANIFEST_PATH, manifest)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--refresh-fixtures", action="store_true", help="rebuild compact fixture JSON")
    parser.add_argument("--self-test", action="store_true", help="replay fixtures and write result JSON")
    parser.add_argument("--update-manifest", action="store_true", help="update P059 artifact manifest")
    args = parser.parse_args()

    if args.refresh_fixtures:
        write_json(FIXTURE_PATH, build_fixture_set())

    if args.self_test:
        if not FIXTURE_PATH.exists():
            write_json(FIXTURE_PATH, build_fixture_set())
        fixture = read_json(FIXTURE_PATH)
        result = replay_fixture(fixture)
        write_json(RESULT_PATH, result)
        if result["mismatch_count"] != 0:
            return 1

    if args.update_manifest:
        update_manifest()

    if not (args.refresh_fixtures or args.self_test or args.update_manifest):
        parser.error("choose at least one action")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
