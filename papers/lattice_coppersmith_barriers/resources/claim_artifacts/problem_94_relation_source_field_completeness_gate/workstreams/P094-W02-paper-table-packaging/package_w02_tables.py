#!/usr/bin/env python3
"""Package P094-W01 retained-field evidence into W02 publication tables."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Iterable


WORK_ORDER_ID = "P094-W02-paper-table-packaging"
W01_WORK_ORDER_ID = "P094-W01-source-field-completeness-linter"
CLAIM_BOUNDARY = (
    "Retained-field classification only. The packaged tables do not assert "
    "relation generation, smoothness-yield improvement, dependency-discovery "
    "speed-up, GNFS/lattice performance, asymptotic factoring, or practical "
    "RSA breakage."
)


def repo_root() -> Path:
    return Path(__file__).resolve().parents[3]


def problem_root() -> Path:
    return Path(__file__).resolve().parents[2]


def rel(path: Path) -> str:
    return path.resolve().relative_to(repo_root()).as_posix()


def read_json(path: Path) -> dict:
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def write_json(path: Path, payload: dict) -> None:
    with path.open("w", encoding="utf-8") as handle:
        json.dump(payload, handle, indent=2, sort_keys=True)
        handle.write("\n")


def md_escape(value: object) -> str:
    text = str(value)
    return text.replace("|", "\\|").replace("\n", "<br>")


def br_join(values: Iterable[str]) -> str:
    values = list(values)
    return "<br>".join(md_escape(value) for value in values) if values else "none"


def make_payload(required_table: dict, report: dict, w01_dir: Path) -> dict:
    classifications = []
    for item in report["classifications"]:
        strict_missing = item["strict_replay_missing_fields"]
        classifications.append(
            {
                "id": item["id"],
                "source_path": item["path"],
                "source_sha256": item["sha256"],
                "expected_label": item["expected_label"],
                "observed_label": item["observed_label"],
                "expected_vs_observed_mismatch": item[
                    "expected_vs_observed_mismatch"
                ],
                "expected_boundary": item["expected_boundary"],
                "strict_recorded_row_rank_replay_missing_fields": strict_missing[
                    "strict_recorded_row_rank_replay"
                ],
                "strict_square_congruence_gcd_certificate_missing_fields": strict_missing[
                    "strict_square_congruence_gcd_certificate"
                ],
            }
        )

    return {
        "schema_version": 1,
        "problem_id": "problem_94",
        "work_order_id": WORK_ORDER_ID,
        "derived_from_work_order_id": W01_WORK_ORDER_ID,
        "derived_from": [
            rel(w01_dir / "source_field_completeness_report.json"),
            rel(w01_dir / "required_field_table.json"),
            rel(w01_dir / "required_field_table.md"),
            rel(w01_dir / "RESULT.md"),
        ],
        "claim_boundary": CLAIM_BOUNDARY,
        "expected_vs_observed_mismatch_count": report[
            "expected_vs_observed_mismatch_count"
        ],
        "claim_classes": required_table["claim_types"],
        "classification_summary": classifications,
        "p018_p046_boundary": {
            "source_id": "P018_W01_results",
            "strict_recorded_row_rank_replay_missing_fields": next(
                item
                for item in classifications
                if item["id"] == "P018_W01_results"
            )["strict_recorded_row_rank_replay_missing_fields"],
            "strict_square_congruence_gcd_certificate_missing_fields": next(
                item
                for item in classifications
                if item["id"] == "P018_W01_results"
            )["strict_square_congruence_gcd_certificate_missing_fields"],
            "note": (
                "P018 W01 retained aggregate rows and capped certificate summaries, "
                "not the relation stream and parity/dependency data needed for "
                "P046 strict all-recorded replay."
            ),
        },
    }


def write_markdown(path: Path, payload: dict) -> None:
    lines = [
        "# P094 W02 Publication Retained-Field Gate",
        "",
        "This table package is derived only from checked P094-W01 artifacts:",
    ]
    lines.extend(f"- `{source}`" for source in payload["derived_from"])
    lines.extend(
        [
            "",
            payload["claim_boundary"],
            "",
            "## Required Retained Fields",
            "",
            "| claim class | required retained fields | sufficient for | not sufficient for |",
            "| --- | --- | --- | --- |",
        ]
    )
    for item in payload["claim_classes"]:
        lines.append(
            "| `{}` | {} | {} | {} |".format(
                md_escape(item["claim_type"]),
                br_join(item["required_fields"]),
                md_escape(item["sufficient_for"]),
                md_escape(item["not_sufficient_for"]),
            )
        )

    lines.extend(
        [
            "",
            "## Finite Classification Summary",
            "",
            "The W01 report records `expected_vs_observed_mismatch_count = 0`.",
            "",
            "| source artifact | expected label | observed label | mismatch | strict replay fields still missing |",
            "| --- | --- | --- | ---: | --- |",
        ]
    )
    for item in payload["classification_summary"]:
        missing = (
            "rank replay: "
            + br_join(item["strict_recorded_row_rank_replay_missing_fields"])
            + "<br>gcd certificate: "
            + br_join(item["strict_square_congruence_gcd_certificate_missing_fields"])
        )
        lines.append(
            "| `{}` | `{}` | `{}` | {} | {} |".format(
                md_escape(item["id"]),
                md_escape(item["expected_label"]),
                md_escape(item["observed_label"]),
                "1" if item["expected_vs_observed_mismatch"] else "0",
                missing,
            )
        )

    p018 = payload["p018_p046_boundary"]
    lines.extend(
        [
            "",
            "## P018/P046 Strict-Replay Boundary",
            "",
            p018["note"],
            "",
            "For strict recorded-row rank replay, P018 W01 is missing:",
            "",
        ]
    )
    lines.extend(
        f"- {field}"
        for field in p018["strict_recorded_row_rank_replay_missing_fields"]
    )
    lines.extend(
        [
            "",
            "For strict square-congruence gcd certificate replay, P018 W01 is missing:",
            "",
        ]
    )
    lines.extend(
        f"- {field}"
        for field in p018[
            "strict_square_congruence_gcd_certificate_missing_fields"
        ]
    )
    lines.extend(
        [
            "",
            "This preserves the W01 claim boundary: the artifact is a retained-field "
            "gate over named local sources, not evidence of new relations, faster "
            "dependency discovery, improved smoothness yield, GNFS/lattice "
            "performance, or practical RSA breakage.",
            "",
        ]
    )
    path.write_text("\n".join(lines), encoding="utf-8")


def main() -> int:
    problem = problem_root()
    w01_dir = problem / "workstreams" / W01_WORK_ORDER_ID
    out_dir = Path(__file__).resolve().parent
    required_table = read_json(w01_dir / "required_field_table.json")
    report = read_json(w01_dir / "source_field_completeness_report.json")
    payload = make_payload(required_table, report, w01_dir)
    write_json(out_dir / "publication_retained_field_gate.json", payload)
    write_markdown(out_dir / "publication_retained_field_gate.md", payload)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
