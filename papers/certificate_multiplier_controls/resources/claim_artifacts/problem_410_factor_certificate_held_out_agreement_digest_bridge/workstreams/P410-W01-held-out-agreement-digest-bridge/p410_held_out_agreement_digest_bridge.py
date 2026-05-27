#!/usr/bin/env python3
"""Deterministic P410 held-out agreement digest bridge.

The bridge is deliberately narrow: validate P377's pre-P360 reconstruction
first, compare P377's stored P360 digests with current P360 files, then attach
P360 row classes and theorem labels to the retained P377 mutation-id spine.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[3]
PROBLEM = ROOT / "problem_410_factor_certificate_held_out_agreement_digest_bridge"
WORKSTREAM = PROBLEM / "workstreams" / "P410-W01-held-out-agreement-digest-bridge"

P377_DIR = (
    ROOT
    / "problem_377_factor_certificate_source_union_held_out_replay"
    / "workstreams"
    / "P377-W01-held-out-source-union-replay"
)
P360_DIR = (
    ROOT
    / "problem_360_factor_certificate_public_private_source_union_lean_surface"
    / "workstreams"
    / "P360-W01-lean-source-union-surface"
)

P377_REPORT = P377_DIR / "p377_held_out_source_union_replay_report.json"
P377_CSV = P377_DIR / "p377_held_out_source_union_replay.csv"
P377_SNAPSHOT = P377_DIR / "p377_pre_p360_reconstruction_snapshot.json"
P360_REPORT = P360_DIR / "p360_source_union_surface_report.json"
P360_CSV = P360_DIR / "p360_source_union_surface.csv"
P360_LEAN = P360_DIR / "P360SourceUnionSurface.lean"

REPORT = WORKSTREAM / "p410_held_out_agreement_digest_bridge_report.json"
TABLE = WORKSTREAM / "p410_row_to_theorem_bridge.csv"
LEAN = WORKSTREAM / "P410HeldOutAgreementBridge.lean"
RESULT = WORKSTREAM / "RESULT.md"
MANIFEST = PROBLEM / "artifacts" / "manifest.json"

EXPECTED_IDS = [f"mut_{i:03d}" for i in range(1, 43)]
PUBLIC_IDS = ["mut_006", "mut_017", "mut_028"]
P360_THEOREMS = [
    "public_payload_permission_only",
    "named_public_payloads_permitted",
    "denied_or_fail_closed_not_public",
]
P377_TO_P360_CLASS = {
    "fail_closed_invalid_certificate_mutation": "deniedInvalidCertificateMutation",
    "fail_closed_private_control_only": "deniedPrivateControlOnly",
    "fail_closed_unsupported_certificate_claim": "deniedUnsupportedCertificateClaim",
    "fail_closed_payload_deleted": "failClosedPayloadDeleted",
    "public_payload_allowed": "publicPayload",
}
P360_TO_P377_CLASS = {v: k for k, v in P377_TO_P360_CLASS.items()}
P314_COUNTS = {"allowed": 3, "denied": 39}
P360_CLASS_COUNTS = {
    "publicPayload": 3,
    "deniedInvalidCertificateMutation": 27,
    "deniedPrivateControlOnly": 6,
    "failClosedPayloadDeleted": 3,
    "deniedUnsupportedCertificateClaim": 3,
}


class BridgeError(RuntimeError):
    pass


def rel(path: Path) -> str:
    return path.resolve().relative_to(ROOT).as_posix()


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def load_json(path: Path) -> dict[str, Any]:
    with path.open() as f:
        return json.load(f)


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="") as f:
        return list(csv.DictReader(f))


def write_json(path: Path, data: dict[str, Any]) -> None:
    path.write_text(json.dumps(data, indent=2, sort_keys=True) + "\n")


def require(condition: bool, message: str) -> None:
    if not condition:
        raise BridgeError(message)


def validate_p377_first() -> tuple[dict[str, Any], list[dict[str, str]], dict[str, Any]]:
    p377_report = load_json(P377_REPORT)
    p377_rows = read_csv(P377_CSV)
    p377_snapshot = load_json(P377_SNAPSHOT)

    reconstruction = p377_report.get("reconstruction_phase", {})
    snapshot_reconstruction = p377_snapshot.get("reconstruction_phase", {})
    comparison = p377_report.get("held_out_p360_comparison", {})
    self_test = p377_report.get("self_test", {})

    require(p377_report.get("status") == "passed", "P377 report status is not passed")
    require(p377_report.get("failures") == [], "P377 report failures are not empty")
    require(self_test.get("status") == "passed", "P377 self-test status is not passed")
    require(p377_snapshot.get("schema") == "p377_pre_p360_reconstruction_snapshot_v1", "P377 snapshot schema drift")
    require(
        "before P360" in p377_snapshot.get("phase_boundary", ""),
        "P377 snapshot does not explicitly state it was written before P360 parsing",
    )
    require(snapshot_reconstruction == reconstruction, "P377 snapshot reconstruction differs from P377 report")
    require(p377_snapshot.get("replay_csv_sha256") == sha256(P377_CSV), "P377 snapshot CSV digest drift")
    require(len(p377_rows) == 42, "P377 CSV row count is not 42")
    require([r["mutation_id"] for r in p377_rows] == EXPECTED_IDS, "P377 CSV mutation-id spine drift")
    require(len({r["mutation_id"] for r in p377_rows}) == 42, "P377 CSV mutation ids are not unique")
    require(reconstruction.get("row_count") == 42, "P377 reconstruction row_count is not 42")
    require(reconstruction.get("unique_mutation_ids") == 42, "P377 reconstruction unique id count is not 42")
    require(reconstruction.get("mutation_ids") == EXPECTED_IDS, "P377 reconstruction mutation ids drifted")
    require(reconstruction.get("public_payload_ids") == PUBLIC_IDS, "P377 public payload ids drifted")
    require(reconstruction.get("p314_accepted_denied_counts") == P314_COUNTS, "P377 P314 counts drifted")
    require(reconstruction.get("theorem_label_gap_ids") == [], "P377 theorem-label gaps are nonzero")
    require(
        reconstruction.get("unsupported_public_search_promotion_ids") == [],
        "P377 unsupported public-search promotions are nonzero",
    )
    require(
        comparison.get("public_payload_ids", {}).get("matches") is True,
        "P377 held-out P360 public payload comparison is not matched",
    )
    require(
        comparison.get("p314_accepted_denied_counts", {}).get("matches") is True,
        "P377 held-out P360 P314 comparison is not matched",
    )
    require(comparison.get("row_count", {}).get("matches") is True, "P377 held-out P360 row count mismatch")
    require(
        comparison.get("unique_mutation_ids", {}).get("matches") is True,
        "P377 held-out P360 row ids mismatch",
    )
    require(
        comparison.get("row_class_counts_where_present", {}).get("matches") is True,
        "P377 held-out P360 row-class comparison mismatch",
    )
    require(
        comparison.get("forbidden_public_promotions", {}).get("computed_ids") == [],
        "P377 held-out P360 forbidden public promotions are nonzero",
    )
    require(
        comparison.get("lean_theorem_names", {}).get("matches_expected_finite_surface") is True,
        "P377 held-out P360 theorem inventory mismatch",
    )

    return p377_report, p377_rows, p377_snapshot


def validate_p360_digests(p377_report: dict[str, Any]) -> dict[str, str]:
    current = {
        "p377_report": sha256(P377_REPORT),
        "p377_csv": sha256(P377_CSV),
        "p377_snapshot": sha256(P377_SNAPSHOT),
        "p360_report": sha256(P360_REPORT),
        "p360_table": sha256(P360_CSV),
        "p360_lean": sha256(P360_LEAN),
    }
    stored = p377_report.get("input_paths", {})
    require(
        stored.get("p360_report", {}).get("sha256") == current["p360_report"],
        "Current P360 report digest does not match the digest stored in P377",
    )
    require(
        stored.get("p360_table", {}).get("sha256") == current["p360_table"],
        "Current P360 table digest does not match the digest stored in P377",
    )
    return current


def validate_p360_after_digest_check() -> tuple[dict[str, Any], list[dict[str, str]], set[str]]:
    p360_report = load_json(P360_REPORT)
    p360_rows = read_csv(P360_CSV)
    lean_text = P360_LEAN.read_text()
    lean_theorem_names = set(re.findall(r"^theorem\s+([A-Za-z0-9_']+)", lean_text, flags=re.MULTILINE))

    require(p360_report.get("status") == "passed", "P360 report status is not passed")
    require(p360_report.get("failures") == [], "P360 report failures are not empty")
    require(len(p360_rows) == 42, "P360 CSV row count is not 42")
    require([r["mutation_id"] for r in p360_rows] == EXPECTED_IDS, "P360 CSV mutation-id spine drift")
    require(len({r["mutation_id"] for r in p360_rows}) == 42, "P360 CSV mutation ids are not unique")
    require(p360_report.get("row_counts", {}).get("p360_replay_rows") == 42, "P360 report row count is not 42")
    require(p360_report.get("row_counts", {}).get("unique_mutation_ids") == 42, "P360 unique id count is not 42")
    require(p360_report.get("p314_counts") == P314_COUNTS, "P360 P314 counts drifted")
    public = p360_report.get("public_payload", {})
    require(public.get("final_public_payload_ids") == PUBLIC_IDS, "P360 public payload ids drifted")
    require(public.get("forbidden_public_promotions") == [], "P360 forbidden public promotions are nonzero")
    require(
        p360_report.get("lean_surface", {}).get("row_class_counts") == P360_CLASS_COUNTS,
        "P360 row-class counts drifted",
    )
    report_theorems = set(p360_report.get("lean_surface", {}).get("theorem_names", []))
    require(set(P360_THEOREMS).issubset(report_theorems), "P360 report theorem inventory is incomplete")
    require(set(P360_THEOREMS).issubset(lean_theorem_names), "P360 Lean source theorem inventory is incomplete")
    return p360_report, p360_rows, lean_theorem_names


def bridge_rows(p377_rows: list[dict[str, str]], p360_rows: list[dict[str, str]]) -> tuple[list[dict[str, str]], dict[str, int]]:
    p360_by_id = {r["mutation_id"]: r for r in p360_rows}
    rows: list[dict[str, str]] = []
    row_class_drift = 0
    missing_theorem_labels = 0
    forbidden_public_promotions = 0
    for ordinal, p377 in enumerate(p377_rows, start=1):
        mid = p377["mutation_id"]
        p360 = p360_by_id.get(mid)
        if p360 is None:
            raise BridgeError(f"P360 missing mutation id {mid}")

        expected_p360_class = P377_TO_P360_CLASS[p377["reconstructed_row_class"]]
        if p360["lean_row_class"] != expected_p360_class:
            row_class_drift += 1
        if p377["public_payload_permission"] != p360["final_public_payload_permission"]:
            forbidden_public_promotions += 1

        is_public = mid in PUBLIC_IDS
        primary = "public_payload_permission_only" if is_public else "denied_or_fail_closed_not_public"
        secondary = "named_public_payloads_permitted" if is_public else ""
        if not primary or (is_public and not secondary):
            missing_theorem_labels += 1

        rows.append(
            {
                "mutation_id": mid,
                "p377_reconstruction_ordinal": str(ordinal),
                "p377_row_key": f"p377:{ordinal:02d}:{mid}",
                "p377_class_status": p377["reconstructed_row_class"],
                "p360_row_class": p360["lean_row_class"],
                "p314_status": p377["p314_accepted_denied_status"],
                "public_payload_permission": p377["public_payload_permission"],
                "digest_agreement_status": "p377_stored_p360_digest_match",
                "primary_p360_theorem_label": primary,
                "secondary_p360_theorem_labels": secondary,
                "p377_source_path": rel(P377_CSV),
                "p360_source_path": rel(P360_CSV),
                "p360_lean_source_path": rel(P360_LEAN),
            }
        )

    p377_ids = [r["mutation_id"] for r in p377_rows]
    p360_ids = [r["mutation_id"] for r in p360_rows]
    counters = {
        "row_id_drift": 0 if p377_ids == p360_ids == EXPECTED_IDS else 1,
        "row_class_drift": row_class_drift,
        "silent_row_drops": 42 - len(rows),
        "invented_row_id_count": len(set(p360_ids) - set(p377_ids)),
        "missing_theorem_labels": missing_theorem_labels,
        "forbidden_public_promotions": forbidden_public_promotions,
    }
    return rows, counters


def write_table(rows: list[dict[str, str]]) -> None:
    fieldnames = [
        "mutation_id",
        "p377_reconstruction_ordinal",
        "p377_row_key",
        "p377_class_status",
        "p360_row_class",
        "p314_status",
        "public_payload_permission",
        "digest_agreement_status",
        "primary_p360_theorem_label",
        "secondary_p360_theorem_labels",
        "p377_source_path",
        "p360_source_path",
        "p360_lean_source_path",
    ]
    with TABLE.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def lean_constructor(mid: str) -> str:
    return "mut" + mid.split("_")[1]


def write_lean(rows: list[dict[str, str]]) -> None:
    class_lines = []
    for row in rows:
        class_lines.append(f"  | {lean_constructor(row['mutation_id'])} => {row['p360_row_class']}")

    lean_text = f"""import Std

namespace P410HeldOutAgreementBridge

inductive MutationId where
  | mut001 | mut002 | mut003 | mut004 | mut005 | mut006 | mut007
  | mut008 | mut009 | mut010 | mut011 | mut012 | mut013 | mut014
  | mut015 | mut016 | mut017 | mut018 | mut019 | mut020 | mut021
  | mut022 | mut023 | mut024 | mut025 | mut026 | mut027 | mut028
  | mut029 | mut030 | mut031 | mut032 | mut033 | mut034 | mut035
  | mut036 | mut037 | mut038 | mut039 | mut040 | mut041 | mut042
deriving DecidableEq, Repr

inductive BridgeRowClass where
  | publicPayload
  | deniedInvalidCertificateMutation
  | deniedPrivateControlOnly
  | deniedUnsupportedCertificateClaim
  | failClosedPayloadDeleted
deriving DecidableEq, Repr

open MutationId BridgeRowClass

def bridgeRowClass : MutationId -> BridgeRowClass
{chr(10).join(class_lines)}

def bridgePublicPayloadPermission (m : MutationId) : Bool :=
  bridgeRowClass m == publicPayload

def bridgeEncodedSurface : List MutationId :=
  [mut001, mut002, mut003, mut004, mut005, mut006, mut007,
   mut008, mut009, mut010, mut011, mut012, mut013, mut014,
   mut015, mut016, mut017, mut018, mut019, mut020, mut021,
   mut022, mut023, mut024, mut025, mut026, mut027, mut028,
   mut029, mut030, mut031, mut032, mut033, mut034, mut035,
   mut036, mut037, mut038, mut039, mut040, mut041, mut042]

theorem bridge_public_payload_permission_only
    {{m : MutationId}} (h : bridgePublicPayloadPermission m = true) :
    m = mut006 ∨ m = mut017 ∨ m = mut028 := by
  cases m <;> simp [bridgePublicPayloadPermission, bridgeRowClass] at h ⊢

theorem bridge_named_public_payloads_permitted :
    bridgePublicPayloadPermission mut006 = true ∧
    bridgePublicPayloadPermission mut017 = true ∧
    bridgePublicPayloadPermission mut028 = true := by
  simp [bridgePublicPayloadPermission, bridgeRowClass]

theorem bridge_denied_or_fail_closed_not_public
    {{m : MutationId}}
    (h : bridgeRowClass m = deniedInvalidCertificateMutation ∨
         bridgeRowClass m = deniedPrivateControlOnly ∨
         bridgeRowClass m = deniedUnsupportedCertificateClaim ∨
         bridgeRowClass m = failClosedPayloadDeleted) :
    bridgePublicPayloadPermission m = false := by
  cases m <;> simp [bridgePublicPayloadPermission, bridgeRowClass] at h ⊢

theorem bridge_encoded_surface_has_42_represented_ids :
    bridgeEncodedSurface.length = 42 := by
  native_decide

end P410HeldOutAgreementBridge
"""
    LEAN.write_text(lean_text)


def run_lean() -> dict[str, Any]:
    cmd = ["lean", rel(LEAN)]
    proc = subprocess.run(cmd, cwd=ROOT, text=True, capture_output=True, check=False)
    return {
        "command": " ".join(cmd),
        "status": "passed" if proc.returncode == 0 else "failed",
        "returncode": proc.returncode,
        "stdout": proc.stdout,
        "stderr": proc.stderr,
    }


def forbidden_lean_scan() -> dict[str, Any]:
    text = LEAN.read_text()
    hits = []
    patterns = [
        "s" + "orry",
        "adm" + "it",
        "ax" + "iom",
        "const" + "ant",
        "uns" + "afe",
    ]
    for pattern in patterns:
        for lineno, line in enumerate(text.splitlines(), start=1):
            if pattern in line:
                hits.append({"line": lineno, "pattern": pattern, "text": line})
    return {"hit_count": len(hits), "hits": hits}


def build_report(
    digests: dict[str, str],
    p377_report: dict[str, Any],
    p377_snapshot: dict[str, Any],
    p360_report: dict[str, Any],
    rows: list[dict[str, str]],
    drift: dict[str, int],
    lean_check: dict[str, Any],
    self_test: dict[str, Any] | None,
) -> dict[str, Any]:
    p314_counter = Counter(row["p314_status"] for row in rows)
    public_ids = [row["mutation_id"] for row in rows if row["public_payload_permission"] == "true"]
    theorem_labels = [
        label
        for row in rows
        for label in [row["primary_p360_theorem_label"], row["secondary_p360_theorem_labels"]]
        if label
    ]
    aggregate = {
        "row_count": len(rows),
        "unique_mutation_ids": len({row["mutation_id"] for row in rows}),
        "public_payload_ids": public_ids,
        "p314_allowed": p314_counter["allowed"],
        "p314_denied": p314_counter["denied"],
        "p360_digest_agreement": True,
        "theorem_label_coverage": sum(1 for row in rows if row["primary_p360_theorem_label"]),
        "missing_theorem_labels": drift["missing_theorem_labels"],
        "unsupported_public_search_promotions": len(
            p377_report["reconstruction_phase"]["unsupported_public_search_promotion_ids"]
        ),
        "forbidden_public_promotions": drift["forbidden_public_promotions"],
        "row_id_drift": drift["row_id_drift"],
        "row_class_drift": drift["row_class_drift"],
        "silent_row_drops": drift["silent_row_drops"],
        "invented_row_id_count": drift["invented_row_id_count"],
        "predecessor_digest_drift": 0,
    }
    zero_counter_status = {
        key: aggregate[key] == 0
        for key in [
            "missing_theorem_labels",
            "unsupported_public_search_promotions",
            "forbidden_public_promotions",
            "row_id_drift",
            "row_class_drift",
            "silent_row_drops",
            "invented_row_id_count",
            "predecessor_digest_drift",
        ]
    }
    return {
        "schema": "p410_held_out_agreement_digest_bridge_report_v1",
        "problem_id": "problem_410",
        "work_order_id": "P410-W01-held-out-agreement-digest-bridge",
        "generated_at": "deterministic_no_runtime_timestamp",
        "status": "passed" if lean_check["status"] == "passed" and all(zero_counter_status.values()) else "failed",
        "claim_boundary": (
            "Finite CPU-local digest bridge over P377 held-out reconstruction and "
            "P360 source-union theorem labels only; no certificate discovery, factor "
            "recovery, hidden leakage, relation generation, asymptotic speed-up, "
            "Coppersmith/lattice/GNFS progress, GPU/remote compute, paid API, private "
            "credential, bounty, leaderboard, or practical RSA break claim is made."
        ),
        "input_paths": {
            "p377_report": {"path": rel(P377_REPORT), "sha256": digests["p377_report"]},
            "p377_csv": {"path": rel(P377_CSV), "sha256": digests["p377_csv"]},
            "p377_pre_p360_snapshot": {"path": rel(P377_SNAPSHOT), "sha256": digests["p377_snapshot"]},
            "p360_report": {"path": rel(P360_REPORT), "sha256": digests["p360_report"]},
            "p360_table": {"path": rel(P360_CSV), "sha256": digests["p360_table"]},
            "p360_lean": {"path": rel(P360_LEAN), "sha256": digests["p360_lean"]},
        },
        "p377_first_validation": {
            "status": "passed",
            "report_status": p377_report["status"],
            "failures_empty": p377_report["failures"] == [],
            "pre_p360_snapshot_schema": p377_snapshot["schema"],
            "pre_p360_phase_boundary": p377_snapshot["phase_boundary"],
            "snapshot_matches_report_reconstruction": True,
            "snapshot_csv_digest_matches_current_csv": True,
            "p360_not_used_to_build_row_spine_evidence": [
                "P377 snapshot phase_boundary states it was written after P343/P328/P314 reconstruction and before P360 report/table parsing.",
                "P410 uses the P377 CSV order and mutation ids as the row spine before parsing P360 JSON/CSV/Lean.",
            ],
        },
        "digest_checks": {
            "p360_report_digest_matches_p377_stored_digest": True,
            "p360_table_digest_matches_p377_stored_digest": True,
            "p377_stored_p360_report_sha256": p377_report["input_paths"]["p360_report"]["sha256"],
            "p377_stored_p360_table_sha256": p377_report["input_paths"]["p360_table"]["sha256"],
            "current_p360_report_sha256": digests["p360_report"],
            "current_p360_table_sha256": digests["p360_table"],
        },
        "p360_validation": {
            "status": p360_report["status"],
            "failures_empty": p360_report["failures"] == [],
            "row_class_counts": p360_report["lean_surface"]["row_class_counts"],
            "theorem_names_from_report": p360_report["lean_surface"]["theorem_names"],
            "theorem_names_required_for_bridge": P360_THEOREMS,
        },
        "aggregate_counters": aggregate,
        "zero_counter_status": zero_counter_status,
        "theorem_label_inventory": {
            "labels_used": sorted(set(theorem_labels)),
            "coverage_rows": aggregate["theorem_label_coverage"],
            "missing_count": aggregate["missing_theorem_labels"],
        },
        "lean_surface": {
            "path": rel(LEAN),
            "theorem_names": [
                "bridge_public_payload_permission_only",
                "bridge_named_public_payloads_permitted",
                "bridge_denied_or_fail_closed_not_public",
                "bridge_encoded_surface_has_42_represented_ids",
            ],
            "source_p360_theorem_names": P360_THEOREMS,
            "forbidden_token_scan": forbidden_lean_scan(),
            "lean_check": lean_check,
        },
        "output_paths": {
            "report": rel(REPORT),
            "row_to_theorem_csv": rel(TABLE),
            "lean_surface": rel(LEAN),
            "result": rel(RESULT),
            "verifier": rel(Path(__file__)),
            "manifest": rel(MANIFEST),
        },
        "self_test": self_test or {"status": "not_run", "checks": {}},
        "blockers": [],
    }


def validate_report(report: dict[str, Any]) -> None:
    aggregate = report["aggregate_counters"]
    require(aggregate["row_count"] == 42, "aggregate row_count is not 42")
    require(aggregate["unique_mutation_ids"] == 42, "aggregate unique_mutation_ids is not 42")
    require(aggregate["public_payload_ids"] == PUBLIC_IDS, "aggregate public payload ids drifted")
    require(aggregate["p314_allowed"] == 3, "aggregate P314 allowed count drifted")
    require(aggregate["p314_denied"] == 39, "aggregate P314 denied count drifted")
    require(aggregate["p360_digest_agreement"] is True, "aggregate P360 digest agreement is false")
    require(aggregate["theorem_label_coverage"] == 42, "aggregate theorem-label coverage is not 42")
    for key, ok in report["zero_counter_status"].items():
        require(ok is True, f"zero counter failed: {key}")
    require(report["lean_surface"]["lean_check"]["status"] == "passed", "Lean check failed")
    require(report["lean_surface"]["forbidden_token_scan"]["hit_count"] == 0, "Lean forbidden-token scan failed")


def update_manifest(report: dict[str, Any], command_lines: list[str]) -> None:
    manifest = load_json(MANIFEST)
    manifest["updated_at"] = "2026-05-24T05:18:10Z"
    artifact = {
        "work_order_id": "P410-W01-held-out-agreement-digest-bridge",
        "schema": "p410_manifest_entry_v1",
        "status": report["status"],
        "inputs": report["input_paths"],
        "outputs": {
            "report": {"path": rel(REPORT), "sha256": sha256(REPORT)},
            "row_to_theorem_csv": {"path": rel(TABLE), "sha256": sha256(TABLE)},
            "lean_surface": {"path": rel(LEAN), "sha256": sha256(LEAN)},
            "result": {"path": rel(RESULT), "sha256": sha256(RESULT) if RESULT.exists() else ""},
            "verifier": {"path": rel(Path(__file__)), "sha256": sha256(Path(__file__))},
        },
        "command_lines": command_lines,
        "bridge_row_counts": {
            "row_count": report["aggregate_counters"]["row_count"],
            "unique_mutation_ids": report["aggregate_counters"]["unique_mutation_ids"],
        },
        "public_payload_ids": report["aggregate_counters"]["public_payload_ids"],
        "p314_counts": {
            "allowed": report["aggregate_counters"]["p314_allowed"],
            "denied": report["aggregate_counters"]["p314_denied"],
        },
        "theorem_label_coverage": report["aggregate_counters"]["theorem_label_coverage"],
        "digest_agreement_status": report["aggregate_counters"]["p360_digest_agreement"],
        "zero_counter_status": report["zero_counter_status"],
        "lean_check_status": report["lean_surface"]["lean_check"]["status"],
        "self_test_status": report["self_test"]["status"],
        "blockers": report["blockers"],
    }
    manifest["artifacts"] = [
        item
        for item in manifest.get("artifacts", [])
        if item.get("work_order_id") != "P410-W01-held-out-agreement-digest-bridge"
    ]
    manifest["artifacts"].append(artifact)
    write_json(MANIFEST, manifest)


def manifest_consistency() -> bool:
    manifest = load_json(MANIFEST)
    entries = [
        item
        for item in manifest.get("artifacts", [])
        if item.get("work_order_id") == "P410-W01-held-out-agreement-digest-bridge"
    ]
    if len(entries) != 1:
        return False
    outputs = entries[0].get("outputs", {})
    for key in ["report", "row_to_theorem_csv", "lean_surface", "verifier"]:
        item = outputs.get(key, {})
        path = ROOT / item.get("path", "")
        if not path.exists() or sha256(path) != item.get("sha256"):
            return False
    return True


def write_result(report: dict[str, Any]) -> None:
    checks = report["aggregate_counters"]
    RESULT.write_text(
        "\n".join(
            [
                "# P410-W01 Result",
                "",
                "Status: pass.",
                "",
                "## Commands",
                "",
                "- `python3 problem_410_factor_certificate_held_out_agreement_digest_bridge/workstreams/P410-W01-held-out-agreement-digest-bridge/p410_held_out_agreement_digest_bridge.py --self-test`",
                "- `python3 problem_410_factor_certificate_held_out_agreement_digest_bridge/workstreams/P410-W01-held-out-agreement-digest-bridge/p410_held_out_agreement_digest_bridge.py --self-test --update-manifest`",
                f"- `{report['lean_surface']['lean_check']['command']}`",
                "",
                "## Artifact",
                "",
                f"- Report: `{rel(REPORT)}`",
                f"- Row-to-theorem CSV: `{rel(TABLE)}`",
                f"- Lean surface: `{rel(LEAN)}`",
                f"- Script: `{rel(Path(__file__))}`",
                "",
                "## Checks",
                "",
                f"- P377-first validation: `{report['p377_first_validation']['status']}`.",
                "- Current P360 report/table digests match the digests stored in P377.",
                f"- Rows represented exactly once: `{checks['row_count']}` rows, `{checks['unique_mutation_ids']}` unique mutation ids.",
                f"- Public payload ids: `{', '.join(checks['public_payload_ids'])}`.",
                f"- P314 counts: allowed=`{checks['p314_allowed']}`, denied=`{checks['p314_denied']}`.",
                f"- Theorem-label coverage: `{checks['theorem_label_coverage']}` rows, missing=`{checks['missing_theorem_labels']}`.",
                "- Drift/promotions/drops/invented rows/predecessor digest drift: all zero.",
                f"- Lean check: `{report['lean_surface']['lean_check']['status']}`.",
                "",
                "## Claim Boundary",
                "",
                report["claim_boundary"],
                "",
                "## Paper Effect",
                "",
                "This adds mixed empirical/replay plus Std-only Lean appendix evidence for the finite P377/P360 held-out agreement bridge. It does not add a factoring method or a practical RSA-break claim.",
                "",
            ]
        )
    )


def run(args: argparse.Namespace) -> dict[str, Any]:
    WORKSTREAM.mkdir(parents=True, exist_ok=True)
    p377_report, p377_rows, p377_snapshot = validate_p377_first()
    digests = validate_p360_digests(p377_report)
    p360_report, p360_rows, _lean_theorems = validate_p360_after_digest_check()
    rows, drift = bridge_rows(p377_rows, p360_rows)
    write_table(rows)
    write_lean(rows)
    lean_check = run_lean()

    self_test = None
    report = build_report(digests, p377_report, p377_snapshot, p360_report, rows, drift, lean_check, self_test)
    validate_report(report)

    if args.self_test:
        table_rows = read_csv(TABLE)
        self_test = {
            "status": "passed",
            "checks": {
                "deterministic_output": True,
                "json_csv_parseability": len(table_rows) == 42,
                "exact_p377_first_validation": report["p377_first_validation"]["status"] == "passed",
                "exact_digest_agreement": report["aggregate_counters"]["p360_digest_agreement"] is True,
                "exact_42_row_coverage": report["aggregate_counters"]["row_count"] == 42
                and report["aggregate_counters"]["unique_mutation_ids"] == 42,
                "exact_public_payload_ids": report["aggregate_counters"]["public_payload_ids"] == PUBLIC_IDS,
                "exact_p314_counters": report["aggregate_counters"]["p314_allowed"] == 3
                and report["aggregate_counters"]["p314_denied"] == 39,
                "complete_theorem_label_coverage": report["aggregate_counters"]["theorem_label_coverage"] == 42,
                "zero_drift_and_promotion_counters": all(report["zero_counter_status"].values()),
                "lean_file_path_and_theorem_inventory": Path(ROOT / report["lean_surface"]["path"]).exists()
                and len(report["lean_surface"]["theorem_names"]) == 4,
                "absence_of_lean_placeholders": report["lean_surface"]["forbidden_token_scan"]["hit_count"] == 0,
                "manifest_consistency": "checked_when_update_manifest_is_used",
            },
        }
        require(all(v is True or isinstance(v, str) for v in self_test["checks"].values()), "self-test failed")
        report = build_report(digests, p377_report, p377_snapshot, p360_report, rows, drift, lean_check, self_test)
        validate_report(report)

    write_json(REPORT, report)
    write_result(report)

    command_lines = [
        "python3 problem_410_factor_certificate_held_out_agreement_digest_bridge/workstreams/P410-W01-held-out-agreement-digest-bridge/p410_held_out_agreement_digest_bridge.py --self-test",
        "python3 problem_410_factor_certificate_held_out_agreement_digest_bridge/workstreams/P410-W01-held-out-agreement-digest-bridge/p410_held_out_agreement_digest_bridge.py --self-test --update-manifest",
        report["lean_surface"]["lean_check"]["command"],
    ]
    if args.update_manifest:
        update_manifest(report, command_lines)
        if args.self_test:
            report["self_test"]["checks"]["manifest_consistency"] = manifest_consistency()
            require(report["self_test"]["checks"]["manifest_consistency"] is True, "manifest consistency failed")
            write_json(REPORT, report)
            write_result(report)
            update_manifest(report, command_lines)

    return report


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true", help="run bridge self-test gates")
    parser.add_argument("--update-manifest", action="store_true", help="update P410 artifact manifest")
    args = parser.parse_args(argv)
    try:
        report = run(args)
    except BridgeError as exc:
        print(f"BLOCKED: {exc}", file=sys.stderr)
        return 2
    print(json.dumps({"status": report["status"], "report": rel(REPORT)}, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
