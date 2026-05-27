#!/usr/bin/env python3
"""Tiny fail-closed package guard demo."""

REQUIRED = {"row_id", "source_label", "payload_path", "endpoint_theorem"}


def admissible(row: dict[str, str]) -> bool:
    return REQUIRED.issubset(row) and all(row[key] for key in REQUIRED)


def main() -> None:
    accepted = {
        "row_id": "toy-positive",
        "source_label": "supplied_fixture",
        "payload_path": "payload.json",
        "endpoint_theorem": "toyEndpoint",
    }
    aggregate_only = {"row_id": "summary", "count": "17"}
    missing_source = {
        "row_id": "damaged",
        "payload_path": "payload.json",
        "endpoint_theorem": "toyEndpoint",
    }
    for row in (accepted, aggregate_only, missing_source):
        print(row["row_id"], admissible(row))


if __name__ == "__main__":
    main()
