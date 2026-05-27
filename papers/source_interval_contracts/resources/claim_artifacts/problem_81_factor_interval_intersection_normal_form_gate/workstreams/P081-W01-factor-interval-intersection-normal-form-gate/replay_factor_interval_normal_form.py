#!/usr/bin/env python3
"""Normalize retained supplied interval rows into closed p-interval intersections."""

from __future__ import annotations

import argparse
import hashlib
import json
import math
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


WORKSTREAM = Path(__file__).resolve().parent
PROBLEM = WORKSTREAM.parents[1]
REPO = PROBLEM.parent
P067_JSON = (
    REPO
    / "problem_67_supplied_balance_ratio_fermat_lower_bound"
    / "workstreams"
    / "P067-W01-supplied-balance-ratio-fermat-table"
    / "supplied_balance_ratio_fermat_table.json"
)
P063_W01_RESULT = (
    REPO
    / "problem_63_reciprocal_quotient_interval_composition_kernel"
    / "workstreams"
    / "P063-W01-reciprocal-band-composition-kernel"
    / "RESULT.md"
)
P063_W02_RESULT = (
    REPO
    / "problem_63_reciprocal_quotient_interval_composition_kernel"
    / "workstreams"
    / "P063-W02-quotient-band-witness-composition-kernel"
    / "RESULT.md"
)
P068_JSON = (
    REPO
    / "problem_68_approx_phi_interval_lean_boundary"
    / "workstreams"
    / "P068-W01-approx-phi-interval-lean-boundary"
    / "selected_p054_row_replay.json"
)
P068_RESULT = P068_JSON.with_name("RESULT.md")
RESULT_JSON = WORKSTREAM / "factor_interval_normal_form_replay.json"
LEAN_FILE = WORKSTREAM / "FactorIntervalIntersectionNormalForm.lean"
RESULT_MD = WORKSTREAM / "RESULT.md"
MANIFEST = PROBLEM / "artifacts" / "manifest.json"


def ceil_div(a: int, b: int) -> int:
    if b <= 0:
        raise ValueError("positive denominator required")
    return -(-a // b)


def ceil_sqrt(n: int) -> int:
    if n < 0:
        raise ValueError("square root input must be nonnegative")
    s = math.isqrt(n)
    return s if s * s == n else s + 1


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def rel(path: Path) -> str:
    return path.resolve().relative_to(REPO.resolve()).as_posix()


def closed_intersection(a: dict[str, int], b: dict[str, int]) -> dict[str, int | bool]:
    lo = max(a["lo"], b["lo"])
    hi = min(a["hi"], b["hi"])
    nonempty = lo <= hi
    return {"lo": lo, "hi": hi, "nonempty": nonempty, "candidate_count": hi - lo + 1 if nonempty else 0}


def direct_recovery(N: int, lo: int, hi: int, expected_p: int) -> dict[str, Any]:
    if lo > hi:
        return {"recovered": False, "recovered_factors": [], "expected_factor_recovered": False}
    recovered = [x for x in range(lo, hi + 1) if x > 1 and N % x == 0]
    return {
        "recovered": bool(recovered),
        "recovered_factors": recovered,
        "expected_factor_recovered": expected_p in recovered,
    }


def ratio_bounds_to_p_interval(N: int, r_lo: dict[str, Any], r_hi: dict[str, Any]) -> dict[str, int]:
    p_lo = ceil_sqrt(ceil_div(N * int(r_hi["den"]), int(r_hi["num"])))
    p_hi = math.isqrt((N * int(r_lo["den"])) // int(r_lo["num"]))
    return {"lo": p_lo, "hi": p_hi}


def p067_source_interval(row: dict[str, Any]) -> dict[str, Any]:
    supplied = row["supplied_band"]
    if row["family"] == "ratio_band_q_over_p":
        interval = ratio_bounds_to_p_interval(row["N"], supplied["r_lo"], supplied["r_hi"])
        return {
            "role": "ratio_band_q_over_p_promoted_to_p_interval",
            "lo": interval["lo"],
            "hi": interval["hi"],
            "formula": (
                "ceil_sqrt(ceil(N*r_hi.den/r_hi.num)) <= p <= "
                "floor_sqrt(floor(N*r_lo.den/r_lo.num))"
            ),
        }
    if row["family"] == "p_interval_band":
        return {
            "role": "direct_supplied_p_interval",
            "lo": int(supplied["p_lo"]),
            "hi": int(supplied["p_hi"]),
            "formula": "retained supplied closed p interval",
        }
    raise ValueError(f"unsupported P067 family: {row['family']}")


def normalize_p067_row(row: dict[str, Any]) -> dict[str, Any]:
    source_interval = p067_source_interval(row)
    recorded = row["induced_factor_interval"]
    declared_interval = {
        "role": "recorded_induced_factor_interval",
        "lo": int(recorded["p_lo"]),
        "hi": int(recorded["p_hi"]),
    }
    intersection = closed_intersection(source_interval, declared_interval)
    expected_containment = bool(intersection["nonempty"] and intersection["lo"] <= row["p"] <= intersection["hi"])
    recovery = direct_recovery(row["N"], int(intersection["lo"]), int(intersection["hi"]), row["p"])
    recorded_recovery = row["direct_supplied_interval_baseline"]
    mismatches = {
        "source_endpoint_vs_recorded": (
            source_interval["lo"] != recorded["p_lo"] or source_interval["hi"] != recorded["p_hi"]
        ),
        "intersection_endpoint_vs_recorded": (
            intersection["lo"] != recorded["p_lo"] or intersection["hi"] != recorded["p_hi"]
        ),
        "candidate_count": intersection["candidate_count"] != recorded["candidate_count"],
        "direct_recovery_status": recovery["recovered"] != recorded_recovery["recovered"],
        "direct_recovered_expected_factor": recovery["expected_factor_recovered"]
        != (row["p"] in recorded_recovery["recovered_factors"]),
        "expected_factor_containment": expected_containment
        != (not row["arithmetic_mismatch_flags"]["factor_interval_containment_mismatch"]),
    }
    return {
        "row_id": row["row_id"],
        "source_problem": "problem_67",
        "family": row["family"],
        "band_label": row["band_label"],
        "N": row["N"],
        "expected_p": row["p"],
        "expected_q": row["q"],
        "source_interval": source_interval,
        "declared_interval": declared_interval,
        "intersection": intersection,
        "direct_recovery": recovery,
        "expected_factor_containment": expected_containment,
        "mismatches": mismatches,
        "mismatch_count": sum(1 for value in mismatches.values() if value),
    }


def normalize_p068_row(row: dict[str, Any]) -> dict[str, Any]:
    if not row.get("accepted_direct_pairs"):
        raise ValueError("P068 selected row has no retained accepted_direct_pairs")
    p, q = row["accepted_direct_pairs"][0]
    lo, hi = row["direct_p_interval"]
    source_interval = {
        "role": "retained_direct_p_interval_from_selected_phi_row",
        "lo": int(lo),
        "hi": int(hi),
        "formula": "retained direct_p_interval; no unsupplied phi leakage inferred",
    }
    declared_interval = {
        "role": "single_row_supplied_interval_boundary",
        "lo": int(lo),
        "hi": int(hi),
    }
    intersection = closed_intersection(source_interval, declared_interval)
    expected_containment = bool(intersection["nonempty"] and intersection["lo"] <= p <= intersection["hi"])
    recovery = direct_recovery(row["N"], int(intersection["lo"]), int(intersection["hi"]), p)
    mismatches = {
        "intersection_endpoint_vs_recorded": [intersection["lo"], intersection["hi"]] != row["direct_p_interval"],
        "candidate_count": intersection["candidate_count"] != row["direct_p_candidate_space_size"],
        "direct_recovery_status": not recovery["expected_factor_recovered"],
        "accepted_pair_agreement": not bool(row["accepted_factor_pair_agreement"]),
        "expected_factor_containment": not expected_containment,
    }
    return {
        "row_id": f"p068-{row['selected_row_id']}",
        "source_problem": "problem_68",
        "family": "approx_phi_retained_direct_p_interval",
        "band_label": "selected_p054_row",
        "N": row["N"],
        "expected_p": p,
        "expected_q": q,
        "source_interval": source_interval,
        "declared_interval": declared_interval,
        "intersection": intersection,
        "direct_recovery": recovery,
        "expected_factor_containment": expected_containment,
        "mismatches": mismatches,
        "mismatch_count": sum(1 for value in mismatches.values() if value),
    }


def schema_complete(report: dict[str, Any]) -> bool:
    top_level = {
        "schema",
        "problem_id",
        "work_order_id",
        "row_count",
        "source_counts",
        "summary",
        "rows",
        "source_handling",
        "claim_boundary",
    }
    row_keys = {
        "row_id",
        "source_problem",
        "family",
        "N",
        "expected_p",
        "source_interval",
        "declared_interval",
        "intersection",
        "direct_recovery",
        "expected_factor_containment",
        "mismatches",
        "mismatch_count",
    }
    interval_keys = {"lo", "hi"}
    if not top_level <= set(report):
        return False
    for row in report["rows"]:
        if not row_keys <= set(row):
            return False
        if not interval_keys <= set(row["source_interval"]):
            return False
        if not interval_keys <= set(row["declared_interval"]):
            return False
        if not (interval_keys | {"nonempty", "candidate_count"}) <= set(row["intersection"]):
            return False
    return True


def build_report() -> dict[str, Any]:
    p067 = json.loads(P067_JSON.read_text(encoding="utf-8"))
    p068 = json.loads(P068_JSON.read_text(encoding="utf-8"))
    rows = [normalize_p067_row(row) for row in p067["rows"]]
    rows.append(normalize_p068_row(p068))

    source_counts: dict[str, int] = {}
    family_counts: dict[str, int] = {}
    mismatch_rows = []
    for row in rows:
        source_counts[row["source_problem"]] = source_counts.get(row["source_problem"], 0) + 1
        family_counts[row["family"]] = family_counts.get(row["family"], 0) + 1
        if row["mismatch_count"]:
            mismatch_rows.append(row)

    endpoint_mismatch_count = sum(
        1
        for row in rows
        if row["mismatches"].get("source_endpoint_vs_recorded")
        or row["mismatches"].get("intersection_endpoint_vs_recorded")
    )
    containment_mismatch_count = sum(1 for row in rows if row["mismatches"].get("expected_factor_containment"))
    direct_recovery_mismatch_count = sum(1 for row in rows if row["mismatches"].get("direct_recovery_status"))
    candidate_count_mismatch_count = sum(1 for row in rows if row["mismatches"].get("candidate_count"))

    report = {
        "schema": "p081_factor_interval_intersection_normal_form_replay_v1",
        "problem_id": "problem_81",
        "work_order_id": "P081-W01-factor-interval-intersection-normal-form-gate",
        "row_count": len(rows),
        "source_counts": dict(sorted(source_counts.items())),
        "family_counts": dict(sorted(family_counts.items())),
        "summary": {
            "success_metric_met": len(rows) >= 80 and not mismatch_rows,
            "row_gate_met": len(rows) >= 80,
            "mismatch_count": len(mismatch_rows),
            "endpoint_mismatch_count": endpoint_mismatch_count,
            "candidate_count_mismatch_count": candidate_count_mismatch_count,
            "direct_recovery_mismatch_count": direct_recovery_mismatch_count,
            "expected_factor_containment_mismatch_count": containment_mismatch_count,
            "first_mismatch": mismatch_rows[0] if mismatch_rows else None,
            "all_expected_factors_contained": all(row["expected_factor_containment"] for row in rows),
            "all_intersections_nonempty": all(row["intersection"]["nonempty"] for row in rows),
        },
        "source_handling": {
            "p067": {
                "included": True,
                "included_rows": len(p067["rows"]),
                "source_path": rel(P067_JSON),
                "sha256": sha256(P067_JSON),
                "normalization": (
                    "ratio rows recompute the promoted p interval from retained rational q/p "
                    "bounds; direct rows use the retained supplied p interval; each is "
                    "intersected with the P067 recorded induced_factor_interval."
                ),
            },
            "p068": {
                "included": True,
                "included_rows": 1,
                "source_path": rel(P068_JSON),
                "sha256": sha256(P068_JSON),
                "normalization": (
                    "only the retained direct_p_interval is used, as a single-row supplied "
                    "interval boundary; no unsupplied approximate-phi leakage is inferred."
                ),
            },
            "p063": {
                "included": False,
                "source_evidence_only": True,
                "reason": (
                    "P063 W01/W02 were read as theorem/replay baselines. W01 does not use "
                    "P063 aggregate replay JSON as row-level input; the row gate is already "
                    "met by retained P067/P068 rows, so representative P019 reconstruction "
                    "is left out of this bounded artifact."
                ),
                "reviewed_paths": [
                    rel(P063_W01_RESULT),
                    rel(P063_W02_RESULT),
                ],
                "sha256": {
                    rel(P063_W01_RESULT): sha256(P063_W01_RESULT),
                    rel(P063_W02_RESULT): sha256(P063_W02_RESULT),
                },
            },
        },
        "checked_fields": [
            "closed interval endpoint max/min intersection",
            "candidate_count",
            "direct divisibility recovery status where retained",
            "expected factor containment",
        ],
        "source_digests": {
            rel(P067_JSON): sha256(P067_JSON),
            rel(P068_JSON): sha256(P068_JSON),
            rel(P068_RESULT): sha256(P068_RESULT),
            rel(P063_W01_RESULT): sha256(P063_W01_RESULT),
            rel(P063_W02_RESULT): sha256(P063_W02_RESULT),
        },
        "claim_boundary": (
            "Finite CPU-local replay for explicitly supplied factor-interval records "
            "and direct enumeration consequences only; no public-N leakage, source "
            "discovery, asymptotic speed-up, Coppersmith/lattice/GNFS claim, GPU, "
            "remote-compute, paid API, external factor database, or practical RSA-break claim."
        ),
        "rows": rows,
    }
    if not schema_complete(report):
        raise AssertionError("report schema completeness check failed")
    return report


def self_test() -> None:
    assert closed_intersection({"lo": 2, "hi": 7}, {"lo": 5, "hi": 9}) == {
        "lo": 5,
        "hi": 7,
        "nonempty": True,
        "candidate_count": 3,
    }
    assert closed_intersection({"lo": 2, "hi": 3}, {"lo": 4, "hi": 5}) == {
        "lo": 4,
        "hi": 3,
        "nonempty": False,
        "candidate_count": 0,
    }
    assert direct_recovery(15, 2, 5, 3)["expected_factor_recovered"] is True
    assert direct_recovery(77, 2, 6, 7)["expected_factor_recovered"] is False
    assert ratio_bounds_to_p_interval(15, {"num": 5, "den": 3}, {"num": 5, "den": 2}) == {
        "lo": 3,
        "hi": 3,
    }
    report = build_report()
    assert report["row_count"] >= 80
    assert report["source_counts"]["problem_67"] == 90
    assert report["source_counts"]["problem_68"] == 1
    assert report["summary"]["mismatch_count"] == 0
    assert report["summary"]["endpoint_mismatch_count"] == 0
    assert report["summary"]["candidate_count_mismatch_count"] == 0
    assert report["summary"]["direct_recovery_mismatch_count"] == 0
    assert report["summary"]["expected_factor_containment_mismatch_count"] == 0
    assert report["summary"]["all_expected_factors_contained"] is True
    assert report["summary"]["success_metric_met"] is True
    assert schema_complete(report)


def write_report(report: dict[str, Any]) -> None:
    RESULT_JSON.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def update_manifest(report: dict[str, Any]) -> None:
    artifacts = [
        {
            "path": rel(Path(__file__)),
            "kind": "deterministic_python_replay_script",
            "sha256": sha256(Path(__file__)),
            "command": f"python3 {rel(Path(__file__))} --self-test",
            "description": "Normalizes retained supplied rows into closed p-interval intersections.",
        },
        {
            "path": rel(RESULT_JSON),
            "kind": "compact_json_report",
            "sha256": sha256(RESULT_JSON),
            "command": f"python3 {rel(Path(__file__))} --update-manifest",
            "description": (
                "Replay report over retained supplied interval rows with endpoint, "
                "candidate-count, direct-recovery, and containment mismatch counts."
            ),
            "row_count": report["row_count"],
            "summary": report["summary"],
        },
        {
            "path": rel(LEAN_FILE),
            "kind": "lean_theorem",
            "sha256": sha256(LEAN_FILE),
            "command": f"lean {rel(LEAN_FILE)}",
            "description": "Closed Nat interval intersection containment theorem.",
        },
    ]
    if RESULT_MD.exists():
        artifacts.append(
            {
                "path": rel(RESULT_MD),
                "kind": "result_note",
                "sha256": sha256(RESULT_MD),
                "description": "Concise W01 result note with commands, assumptions, and claim boundary.",
            }
        )

    manifest = {
        "problem": "problem_81",
        "updated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "artifacts": artifacts,
        "commands": [
            f"python3 {rel(Path(__file__))} --self-test",
            f"python3 {rel(Path(__file__))} --update-manifest",
            f"lean {rel(LEAN_FILE)}",
            f"rg -n \"s[o]rry|adm[i]t|ax[i]om|uns[a]fe\" {rel(WORKSTREAM)}",
            f"python3 -m json.tool {rel(RESULT_JSON)} >/dev/null",
            f"python3 -m json.tool {rel(MANIFEST)} >/dev/null",
        ],
        "claim_boundary": report["claim_boundary"],
    }
    MANIFEST.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--update-manifest", action="store_true")
    parser.add_argument("--no-write-json", action="store_true")
    args = parser.parse_args()

    if args.self_test:
        self_test()
    report = build_report()
    if not args.no_write_json:
        write_report(report)
    if args.update_manifest:
        update_manifest(report)
    print(
        json.dumps(
            {
                "row_count": report["row_count"],
                "source_counts": report["source_counts"],
                "mismatch_count": report["summary"]["mismatch_count"],
                "endpoint_mismatch_count": report["summary"]["endpoint_mismatch_count"],
                "expected_factor_containment_mismatch_count": report["summary"][
                    "expected_factor_containment_mismatch_count"
                ],
                "success_metric_met": report["summary"]["success_metric_met"],
                "result_json": rel(RESULT_JSON),
            },
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
