#!/usr/bin/env python3
"""Extract and validate the P014 W05 certificate appendix.

This script is intentionally limited to the existing W02/W03/W04 JSON
artifacts. It does not generate semiprimes, enumerate convergents, or introduce
new relation algorithms.
"""

from __future__ import annotations

import argparse
import copy
import hashlib
import json
import math
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


WORK_ORDER_ID = "P014-W05-certificate-appendix-table"
PROBLEM_ID = "problem_14"
CLAIM_BOUNDARY = (
    "Appendix extraction and validation only for the deterministic W02 "
    "32-56 bit toy grid with seed 20260521, factor-base bound 97, two "
    "samples per bit size, and 100000 convergents per sample. This does not "
    "claim a practical RSA break, asymptotic improvement, GNFS success, a "
    "larger sweep, hidden factor-derived parameter selection, lattice or "
    "Coppersmith progress, or Lean proof support."
)


REPO_REL_BASE = Path("problem_14_continued_fraction_square_relation_barrier")
DEFAULT_W04 = REPO_REL_BASE / "workstreams/P014-W04-cfrac-y-construction-correction/cfrac_y_correction_result.json"
DEFAULT_W03 = REPO_REL_BASE / "workstreams/P014-W03-cfrac-certificate-check/cfrac_certificate_result.json"
DEFAULT_W02 = REPO_REL_BASE / "workstreams/P014-W02-optimized-cfrac-benchmark/optimized_cfrac_results.json"
DEFAULT_OUT_DIR = REPO_REL_BASE / "workstreams/P014-W05-certificate-appendix-table"
DEFAULT_SUMMARY = DEFAULT_OUT_DIR / "cfrac_certificate_appendix_summary.json"
DEFAULT_APPENDIX = DEFAULT_OUT_DIR / "cfrac_certificate_appendix.md"
DEFAULT_MANIFEST = REPO_REL_BASE / "artifacts/manifest.json"


def load_json(path: Path) -> Any:
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def row_id(row: dict[str, Any]) -> str:
    return str(row.get("sample_id", row.get("row_id")))


def row_sort_key(row: dict[str, Any]) -> tuple[int, str]:
    return int(row["bit_size"]), row_id(row)


def validate_reference_alignment(
    w02: dict[str, Any], w03: dict[str, Any], w04: dict[str, Any]
) -> list[dict[str, Any]]:
    mismatches: list[dict[str, Any]] = []
    w02_rows = {row_id(r): r for r in w02.get("rows", [])}
    w03_rows = {row_id(r): r for r in w03.get("row_summaries", [])}
    w04_rows = {row_id(r): r for r in w04.get("row_summaries", [])}
    common_fields = [
        "N",
        "bit_size",
        "convergent_cap",
        "convergents_tested",
        "dependency_count",
        "relations_found",
        "relations_per_100k_convergents",
        "smoothness_rate",
    ]
    if set(w02_rows) != set(w03_rows) or set(w02_rows) != set(w04_rows):
        mismatches.append(
            {
                "kind": "row_id_set",
                "w02_only": sorted(set(w02_rows) - set(w04_rows)),
                "w03_only": sorted(set(w03_rows) - set(w04_rows)),
                "w04_only": sorted(set(w04_rows) - set(w02_rows)),
            }
        )
    for rid in sorted(set(w02_rows) & set(w03_rows) & set(w04_rows)):
        for field in common_fields:
            values = {
                "w02": w02_rows[rid].get(field),
                "w03": w03_rows[rid].get(field),
                "w04": w04_rows[rid].get(field),
            }
            if len(set(values.values())) != 1:
                mismatches.append(
                    {"kind": "reference_field_drift", "row_id": rid, "field": field, "values": values}
                )
    return mismatches


def validate_certificates(w04: dict[str, Any]) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    mismatches: list[dict[str, Any]] = []
    rows = {row_id(r): r for r in w04.get("row_summaries", [])}
    row_counts: Counter[str] = Counter()
    bit_counts: Counter[int] = Counter()

    for index, cert in enumerate(w04.get("corrected_certificates", [])):
        rid = str(cert.get("row_id"))
        row = rows.get(rid)
        if row is None:
            mismatches.append({"kind": "missing_row", "certificate_index": index, "row_id": rid})
            continue
        n = int(row["N"])
        x = int(cert["x_mod_N"])
        y = int(cert["corrected_y_mod_N"])
        factor = int(cert["factor"])
        cofactor = int(cert["cofactor"])
        x_square = (x * x) % n
        y_square = (y * y) % n
        row_counts[rid] += 1
        bit_counts[int(row["bit_size"])] += 1

        checks = {
            "x_square_mod_N_matches_record": x_square == int(cert["x_square_mod_N"]),
            "y_square_mod_N_matches_record": y_square == int(cert["y_square_mod_N"]),
            "square_congruence": int(cert["x_square_mod_N"]) == int(cert["y_square_mod_N"]),
            "computed_square_congruence": x_square == y_square,
            "factor_times_cofactor": factor * cofactor == n,
            "factor_nontrivial": 1 < factor < n,
            "cofactor_nontrivial": 1 < cofactor < n,
        }
        side = str(cert.get("gcd_side", ""))
        if side == "plus":
            checks["gcd_side_matches_factor"] = math.gcd((x + y) % n, n) == factor
        elif side == "minus":
            checks["gcd_side_matches_factor"] = math.gcd((x - y) % n, n) == factor
        else:
            checks["gcd_side_known"] = False
        failed = [name for name, passed in checks.items() if not passed]
        if failed:
            mismatches.append(
                {
                    "kind": "certificate_validation",
                    "certificate_index": index,
                    "row_id": rid,
                    "failed_checks": failed,
                }
            )

    expected_total = int(w04.get("corrected_certificate_count", -1))
    observed_total = len(w04.get("corrected_certificates", []))
    if observed_total != expected_total:
        mismatches.append(
            {"kind": "total_certificate_count", "expected": expected_total, "observed": observed_total}
        )

    for rid, row in sorted(rows.items()):
        expected = int(row.get("corrected_gcd_verified_nontrivial_factor_recoveries", -1))
        observed = row_counts[rid]
        if observed != expected:
            mismatches.append(
                {"kind": "row_certificate_count", "row_id": rid, "expected": expected, "observed": observed}
            )

    aggregate_rows = w04.get("recomputed_aggregates", {}).get("by_bit_size", {})
    for bit_text, aggregate in sorted(aggregate_rows.items(), key=lambda item: int(item[0])):
        bit = int(bit_text)
        expected = int(aggregate.get("corrected_gcd_verified_nontrivial_factor_recoveries", -1))
        observed = bit_counts[bit]
        if observed != expected:
            mismatches.append(
                {"kind": "bit_certificate_count", "bit_size": bit, "expected": expected, "observed": observed}
            )

    counts = {
        "total": observed_total,
        "by_row_id": dict(sorted(row_counts.items())),
        "by_bit_size": {str(k): v for k, v in sorted(bit_counts.items())},
    }
    return mismatches, counts


def certificate_sort_key(cert: dict[str, Any]) -> tuple[Any, ...]:
    return (
        str(cert["row_id"]),
        int(cert["first_convergent_index"]),
        int(cert["last_convergent_index"]),
        int(cert["dependency_size"]),
        int(cert["x_mod_N"]),
        int(cert["corrected_y_mod_N"]),
        int(cert["factor"]),
        int(cert["cofactor"]),
    )


def select_one_certificate_per_bit(w04: dict[str, Any]) -> list[dict[str, Any]]:
    rows = {row_id(r): r for r in w04.get("row_summaries", [])}
    buckets: dict[int, list[dict[str, Any]]] = defaultdict(list)
    for cert in w04.get("corrected_certificates", []):
        row = rows[str(cert["row_id"])]
        enriched = dict(cert)
        enriched["N"] = row["N"]
        enriched["bit_size"] = row["bit_size"]
        buckets[int(row["bit_size"])].append(enriched)
    selected = []
    for bit in sorted(buckets):
        selected.append(sorted(buckets[bit], key=certificate_sort_key)[0])
    return selected


def build_table_rows(w04: dict[str, Any]) -> list[dict[str, Any]]:
    by_bit_size = w04.get("recomputed_aggregates", {}).get("by_bit_size", {})
    rows = []
    for bit_text, aggregate in sorted(by_bit_size.items(), key=lambda item: int(item[0])):
        rows.append(
            {
                "bit_size": int(bit_text),
                "sample_count": int(aggregate["sample_count"]),
                "convergents_tested": int(aggregate["convergents_tested"]),
                "relations": int(aggregate["relations_found"]),
                "relation_yield_per_100k": float(aggregate["relations_per_100k_convergents"]),
                "p003_baseline_per_100k": float(aggregate["p003_rel_per_100k"]),
                "p004_baseline_per_100k": float(aggregate["p004_rel_per_100k"]),
                "dependency_count": int(aggregate["dependency_count"]),
                "corrected_nontrivial_gcd_certificate_count": int(
                    aggregate["corrected_gcd_verified_nontrivial_factor_recoveries"]
                ),
                "three_x_gate_status": "pass" if aggregate["three_x_target_met"] else "fail",
            }
        )
    return rows


def compact_dispositions(w04: dict[str, Any]) -> list[dict[str, Any]]:
    records = w04.get("w02_compact_record_comparison", {}).get("records", [])
    return [
        {
            "record_id": r["record_id"],
            "row_id": r["row_id"],
            "original_square_congruence_valid": bool(r["original_square_congruence_valid"]),
            "corrected_square_congruence_valid": bool(r["corrected_square_congruence_valid"]),
            "corrected_nontrivial_gcd": bool(r["corrected_nontrivial_gcd"]),
            "decision": r["decision"],
            "corrected_y_mod_N": int(r["corrected_y_mod_N"]),
            "corrected_plus_gcd": int(r["corrected_plus_gcd"]),
            "corrected_minus_gcd": int(r["corrected_minus_gcd"]),
        }
        for r in records
    ]


def build_summary(w02: dict[str, Any], w03: dict[str, Any], w04: dict[str, Any]) -> dict[str, Any]:
    reference_mismatches = validate_reference_alignment(w02, w03, w04)
    certificate_mismatches, certificate_counts = validate_certificates(w04)
    table_rows = build_table_rows(w04)
    selected_certificates = select_one_certificate_per_bit(w04)
    dispositions = compact_dispositions(w04)
    all_mismatches = reference_mismatches + certificate_mismatches
    return {
        "work_order_id": WORK_ORDER_ID,
        "problem_id": PROBLEM_ID,
        "generated_at_utc": datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z"),
        "status": "passed" if not all_mismatches else "failed",
        "validation": {
            "mismatch_count": len(all_mismatches),
            "mismatches": all_mismatches,
            "reference_alignment_mismatch_count": len(reference_mismatches),
            "certificate_validation_mismatch_count": len(certificate_mismatches),
            "certificate_counts": certificate_counts,
            "w04_status": w04.get("status"),
            "w03_status": w03.get("status"),
            "w03_mismatch_count": w03.get("mismatch_count"),
            "w04_drift_mismatch_count": w04.get("drift_mismatch_count"),
        },
        "parameters_checked": w04.get("parameters_checked", {}),
        "appendix_table_rows": table_rows,
        "deterministic_certificate_selection_rule": (
            "For each bit size, sort W04 corrected certificates by row_id, "
            "first_convergent_index, last_convergent_index, dependency_size, "
            "x_mod_N, corrected_y_mod_N, factor, and cofactor; select the "
            "first record."
        ),
        "selected_certificates": selected_certificates,
        "w02_compact_recovery_dispositions": dispositions,
        "source_artifacts": {
            "w02_work_order_id": w02.get("work_order_id"),
            "w03_work_order_id": w03.get("work_order_id"),
            "w04_work_order_id": w04.get("work_order_id"),
            "w02_source_sha256_in_w03": w03.get("source_sha256"),
            "w02_source_sha256_in_w04": w04.get("source_sha256"),
        },
        "claim_boundary": CLAIM_BOUNDARY,
    }


def markdown_table(rows: list[dict[str, Any]]) -> str:
    lines = [
        "| bits | samples | convergents tested | relations | rel/100k | P003 rel/100k | P004 rel/100k | dependencies | corrected nontrivial-gcd certificates | 3x gate |",
        "| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | :---: |",
    ]
    for row in rows:
        lines.append(
            "| {bit_size} | {sample_count} | {convergents_tested} | {relations} | "
            "{relation_yield_per_100k:.3f} | {p003_baseline_per_100k:.3f} | "
            "{p004_baseline_per_100k:.3f} | {dependency_count} | "
            "{corrected_nontrivial_gcd_certificate_count} | {three_x_gate_status} |".format(**row)
        )
    return "\n".join(lines)


def render_appendix(summary: dict[str, Any]) -> str:
    cert_lines = [
        "| bits | row | N | x mod N | corrected y mod N | x^2 mod N | y^2 mod N | gcd side | factor | cofactor | dependency size | convergent span |",
        "| ---: | --- | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: | ---: | --- |",
    ]
    for cert in summary["selected_certificates"]:
        cert_lines.append(
            "| {bit_size} | `{row_id}` | {N} | {x_mod_N} | {corrected_y_mod_N} | "
            "{x_square_mod_N} | {y_square_mod_N} | {gcd_side} | {factor} | {cofactor} | "
            "{dependency_size} | {first_convergent_index}-{last_convergent_index} |".format(**cert)
        )

    disposition_lines = [
        "| W02 record | original square congruence | corrected square congruence | corrected nontrivial gcd | disposition | corrected y | plus gcd | minus gcd |",
        "| --- | :---: | :---: | :---: | --- | ---: | ---: | ---: |",
    ]
    for record in summary["w02_compact_recovery_dispositions"]:
        disposition_lines.append(
            "| `{record_id}` | {orig} | {corr} | {nontriv} | `{decision}` | "
            "{corrected_y_mod_N} | {corrected_plus_gcd} | {corrected_minus_gcd} |".format(
                orig="yes" if record["original_square_congruence_valid"] else "no",
                corr="yes" if record["corrected_square_congruence_valid"] else "no",
                nontriv="yes" if record["corrected_nontrivial_gcd"] else "no",
                **record,
            )
        )

    return "\n".join(
        [
            "# P014 W05 Relation and Certificate Appendix",
            "",
            "This appendix is extracted from the existing W02/W03/W04 artifacts. "
            "It separates the W03-certified relation-yield rows from the W04 corrected "
            "factor-recovery certificates. No new semiprime sweep, convergent cap "
            "increase, factor-base change, or algorithmic variant is introduced here.",
            "",
            "## Relation-Yield and Corrected-Certificate Table",
            "",
            markdown_table(summary["appendix_table_rows"]),
            "",
            "The 3x gate column reports the recorded W04/W03 relation-yield gate status "
            "for each bit size on the deterministic W02 toy grid.",
            "",
            "## Bounded Certificate Appendix",
            "",
            "One corrected certificate per bit size is selected deterministically from "
            "the W04 records by sorting on row id, convergent span, dependency size, "
            "`x`, corrected `y`, factor, and cofactor.",
            "",
            "\n".join(cert_lines),
            "",
            "Each listed certificate was validated against the joined W04 row summary: "
            "`x_square_mod_N == y_square_mod_N`, `factor * cofactor == N`, and both "
            "reported factors are nontrivial.",
            "",
            "## W02 Compact Recovery Dispositions",
            "",
            "\n".join(disposition_lines),
            "",
            "The four W02 compact records remain separated from the relation-yield "
            "evidence. Two are repairable by replacing `y` with the W04 corrected "
            "no-denominator value; two are corrected square congruences but have only "
            "trivial gcds and remain excluded.",
            "",
            "## Claim Boundary",
            "",
            summary["claim_boundary"],
            "",
            "Validation status: `{}` with {} mismatch record(s).".format(
                summary["status"], summary["validation"]["mismatch_count"]
            ),
            "",
        ]
    )


def update_manifest(
    manifest_path: Path,
    script_path: Path,
    summary_path: Path,
    appendix_path: Path,
    result_path: Path,
    command_lines: list[str],
    parameters: dict[str, Any],
) -> None:
    manifest = load_json(manifest_path)
    outputs = [
        script_path,
        summary_path,
        appendix_path,
        result_path,
    ]
    entry = {
        "work_order_id": WORK_ORDER_ID,
        "description": (
            "P014-W05 compact manuscript appendix extraction from existing W02/W03/W04 "
            "CFRAC artifacts with validation of W04 corrected certificates."
        ),
        "command_lines": command_lines,
        "sample_parameters": parameters,
        "verification_result": {
            "summary_json": str(summary_path),
            "appendix_markdown": str(appendix_path),
        },
        "outputs": [{"path": str(path), "sha256": sha256_file(path)} for path in outputs],
    }
    artifacts = [a for a in manifest.get("artifacts", []) if a.get("work_order_id") != WORK_ORDER_ID]
    artifacts.append(entry)
    manifest["artifacts"] = artifacts
    manifest["updated_at"] = datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")
    manifest_path.write_text(json.dumps(manifest, indent=2, sort_keys=False) + "\n", encoding="utf-8")


def write_outputs(
    summary: dict[str, Any],
    summary_path: Path,
    appendix_path: Path,
    manifest_path: Path,
    script_path: Path,
    update_manifest_flag: bool,
    command_lines: list[str],
) -> None:
    summary_path.parent.mkdir(parents=True, exist_ok=True)
    summary_path.write_text(json.dumps(summary, indent=2, sort_keys=False) + "\n", encoding="utf-8")
    appendix_path.write_text(render_appendix(summary), encoding="utf-8")
    if update_manifest_flag:
        result_path = summary_path.parent / "RESULT.md"
        if result_path.exists():
            update_manifest(
                manifest_path,
                script_path,
                summary_path,
                appendix_path,
                result_path,
                command_lines,
                summary.get("parameters_checked", {}),
            )


def run_self_test() -> None:
    w02 = {
        "work_order_id": "fixture-w02",
        "rows": [
            {
                "sample_id": "8-0",
                "N": 77,
                "bit_size": 8,
                "convergent_cap": 10,
                "convergents_tested": 10,
                "dependency_count": 1,
                "relations_found": 2,
                "relations_per_100k_convergents": 20000.0,
                "smoothness_rate": 0.2,
            }
        ],
    }
    w03 = {
        "work_order_id": "fixture-w03",
        "status": "failed",
        "mismatch_count": 1,
        "row_summaries": copy.deepcopy(w02["rows"]),
    }
    cert_a = {
        "row_id": "8-0",
        "x_mod_N": 32,
        "corrected_y_mod_N": 10,
        "x_square_mod_N": 23,
        "y_square_mod_N": 23,
        "factor": 11,
        "cofactor": 7,
        "gcd_side": "minus",
        "dependency_size": 2,
        "first_convergent_index": 3,
        "last_convergent_index": 5,
    }
    cert_a["x_square_mod_N"] = (cert_a["x_mod_N"] * cert_a["x_mod_N"]) % 77
    cert_a["y_square_mod_N"] = (cert_a["corrected_y_mod_N"] * cert_a["corrected_y_mod_N"]) % 77
    cert_b = dict(cert_a)
    cert_b.update({"first_convergent_index": 1, "last_convergent_index": 2, "x_mod_N": 10, "corrected_y_mod_N": 32})
    cert_b["x_square_mod_N"] = (cert_b["x_mod_N"] * cert_b["x_mod_N"]) % 77
    cert_b["y_square_mod_N"] = (cert_b["corrected_y_mod_N"] * cert_b["corrected_y_mod_N"]) % 77
    w04 = {
        "work_order_id": "fixture-w04",
        "status": "passed",
        "drift_mismatch_count": 0,
        "corrected_certificate_count": 2,
        "row_summaries": [
            {
                **copy.deepcopy(w02["rows"][0]),
                "corrected_gcd_verified_nontrivial_factor_recoveries": 2,
            }
        ],
        "recomputed_aggregates": {
            "by_bit_size": {
                "8": {
                    "bit_size": 8,
                    "sample_count": 1,
                    "convergents_tested": 10,
                    "relations_found": 2,
                    "relations_per_100k_convergents": 20000.0,
                    "p003_rel_per_100k": 1.0,
                    "p004_rel_per_100k": 0.5,
                    "dependency_count": 1,
                    "corrected_gcd_verified_nontrivial_factor_recoveries": 2,
                    "three_x_target_met": True,
                }
            }
        },
        "corrected_certificates": [cert_a, cert_b],
        "parameters_checked": {"seed": 1},
        "w02_compact_record_comparison": {
            "records": [
                {
                    "record_id": "8-0:factor_recovery_sample[0]",
                    "row_id": "8-0",
                    "original_square_congruence_valid": False,
                    "corrected_square_congruence_valid": True,
                    "corrected_nontrivial_gcd": True,
                    "decision": "repairable_with_corrected_y",
                    "corrected_y_mod_N": 3,
                    "corrected_plus_gcd": 11,
                    "corrected_minus_gcd": 7,
                }
            ]
        },
    }
    summary = build_summary(w02, w03, w04)
    assert summary["status"] == "passed", summary["validation"]["mismatches"]
    assert summary["validation"]["certificate_counts"]["total"] == 2
    assert summary["selected_certificates"][0]["first_convergent_index"] == 1

    bad = copy.deepcopy(w04)
    bad["corrected_certificates"][0]["cofactor"] = 13
    bad_summary = build_summary(w02, w03, bad)
    assert bad_summary["status"] == "failed"
    assert any(m["kind"] == "certificate_validation" for m in bad_summary["validation"]["mismatches"])


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true", help="run in-memory validation fixtures")
    parser.add_argument("--w04", type=Path, default=DEFAULT_W04)
    parser.add_argument("--w03", type=Path, default=DEFAULT_W03)
    parser.add_argument("--w02", type=Path, default=DEFAULT_W02)
    parser.add_argument("--summary", type=Path, default=DEFAULT_SUMMARY)
    parser.add_argument("--appendix", type=Path, default=DEFAULT_APPENDIX)
    parser.add_argument("--manifest", type=Path, default=DEFAULT_MANIFEST)
    parser.add_argument("--update-manifest", action="store_true")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    if args.self_test:
        run_self_test()
        print("self-test passed")
        return 0

    w02 = load_json(args.w02)
    w03 = load_json(args.w03)
    w04 = load_json(args.w04)
    summary = build_summary(w02, w03, w04)
    script_path = DEFAULT_OUT_DIR / "extract_certificate_appendix.py"
    command_lines = [
        "python3 problem_14_continued_fraction_square_relation_barrier/workstreams/P014-W05-certificate-appendix-table/extract_certificate_appendix.py --self-test",
        "python3 problem_14_continued_fraction_square_relation_barrier/workstreams/P014-W05-certificate-appendix-table/extract_certificate_appendix.py --w04 problem_14_continued_fraction_square_relation_barrier/workstreams/P014-W04-cfrac-y-construction-correction/cfrac_y_correction_result.json --w03 problem_14_continued_fraction_square_relation_barrier/workstreams/P014-W03-cfrac-certificate-check/cfrac_certificate_result.json --w02 problem_14_continued_fraction_square_relation_barrier/workstreams/P014-W02-optimized-cfrac-benchmark/optimized_cfrac_results.json --update-manifest",
        "python3 -m json.tool problem_14_continued_fraction_square_relation_barrier/workstreams/P014-W05-certificate-appendix-table/cfrac_certificate_appendix_summary.json >/dev/null",
        "python3 -m json.tool problem_14_continued_fraction_square_relation_barrier/artifacts/manifest.json >/dev/null",
    ]
    write_outputs(
        summary,
        args.summary,
        args.appendix,
        args.manifest,
        script_path,
        args.update_manifest,
        command_lines,
    )
    print(
        f"W05 extraction {summary['status']}: "
        f"{summary['validation']['mismatch_count']} mismatch record(s); "
        f"{summary['validation']['certificate_counts']['total']} certificates validated"
    )
    return 0 if summary["status"] == "passed" else 1


if __name__ == "__main__":
    raise SystemExit(main())
