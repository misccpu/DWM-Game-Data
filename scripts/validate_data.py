#!/usr/bin/env python3
"""Validate every registered CSV dataset against its JSON Schema."""

from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path
from typing import Any

from jsonschema import Draft202012Validator


ROOT = Path(__file__).resolve().parents[1]
REGISTRY_PATH = ROOT / "validation" / "datasets.json"


def allows_null(property_schema: dict[str, Any]) -> bool:
    schema_type = property_schema.get("type")
    if isinstance(schema_type, list) and "null" in schema_type:
        return True
    if schema_type == "null":
        return True
    return any(
        isinstance(branch, dict) and allows_null(branch)
        for keyword in ("anyOf", "oneOf")
        for branch in property_schema.get(keyword, [])
    )


def convert_cell(value: str, property_schema: dict[str, Any]) -> Any:
    """Convert CSV text to the JSON value type declared by its property schema."""
    if value == "":
        return None if allows_null(property_schema) else ""

    expected = property_schema.get("type")
    if isinstance(expected, list):
        expected = next((item for item in expected if item != "null"), None)

    if expected == "integer":
        # Reject decimal-looking values rather than silently truncating them.
        return int(value)
    if expected == "number":
        return float(value)
    if expected == "boolean":
        normalized = value.strip().lower()
        if normalized in {"true", "1"}:
            return True
        if normalized in {"false", "0"}:
            return False
        raise ValueError(f"cannot parse {value!r} as boolean")
    return value


def load_registry() -> list[dict[str, str]]:
    payload = json.loads(REGISTRY_PATH.read_text(encoding="utf-8"))
    if payload.get("version") != 1:
        raise ValueError("Unsupported validation registry version")
    return payload["datasets"]


def validate_dataset(dataset: dict[str, str]) -> tuple[int, list[str]]:
    csv_path = ROOT / dataset["path"]
    schema_path = ROOT / dataset["schema"]
    errors: list[str] = []

    if not csv_path.is_file():
        return 0, [f"{dataset['path']}: dataset file does not exist"]
    if not schema_path.is_file():
        return 0, [f"{dataset['path']}: schema file does not exist: {dataset['schema']}"]

    try:
        schema = json.loads(schema_path.read_text(encoding="utf-8"))
        Draft202012Validator.check_schema(schema)
    except Exception as exc:
        return 0, [f"{dataset['path']}: invalid schema {dataset['schema']}: {exc}"]

    validator = Draft202012Validator(schema)
    properties = schema.get("properties", {})

    try:
        with csv_path.open("r", encoding="utf-8-sig", newline="") as stream:
            reader = csv.DictReader(stream)
            headers = reader.fieldnames
            if headers is None:
                return 0, [f"{dataset['path']}: CSV is empty or has no header"]
            if len(headers) != len(set(headers)):
                errors.append(f"{dataset['path']}: duplicate CSV column names")
            expected_headers = set(properties)
            actual_headers = set(headers)
            if actual_headers != expected_headers:
                missing = sorted(expected_headers - actual_headers)
                extra = sorted(actual_headers - expected_headers)
                if missing:
                    errors.append(f"{dataset['path']}: missing columns: {', '.join(missing)}")
                if extra:
                    errors.append(f"{dataset['path']}: unexpected columns: {', '.join(extra)}")

            row_count = 0
            for row_number, raw_row in enumerate(reader, start=2):
                row_count += 1
                if None in raw_row:
                    errors.append(f"{dataset['path']}:{row_number}: row has more values than the header")
                    continue
                if any(value is None for value in raw_row.values()):
                    errors.append(f"{dataset['path']}:{row_number}: row has fewer values than the header")
                    continue

                record: dict[str, Any] = {}
                for field, raw_value in raw_row.items():
                    if field not in properties:
                        continue
                    try:
                        record[field] = convert_cell(raw_value, properties[field])
                    except (TypeError, ValueError) as exc:
                        errors.append(
                            f"{dataset['path']}:{row_number}:{field}: "
                            f"cannot convert {raw_value!r}: {exc}"
                        )

                if len(record) != len(properties):
                    continue

                for issue in validator.iter_errors(record):
                    location = ".".join(str(part) for part in issue.absolute_path)
                    field = f":{location}" if location else ""
                    errors.append(
                        f"{dataset['path']}:{row_number}{field}: {issue.message}"
                    )

    except (OSError, UnicodeError, csv.Error) as exc:
        return 0, [f"{dataset['path']}: could not read CSV: {exc}"]

    return row_count, errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dataset", help="Validate only the dataset at this repository-relative path")
    args = parser.parse_args()

    try:
        datasets = load_registry()
    except Exception as exc:
        print(f"ERROR: could not load validation registry: {exc}", file=sys.stderr)
        return 2

    if args.dataset:
        datasets = [item for item in datasets if item["path"] == args.dataset]
        if not datasets:
            print(f"ERROR: dataset is not registered: {args.dataset}", file=sys.stderr)
            return 2

    total_rows = 0
    total_errors = 0
    for dataset in datasets:
        row_count, errors = validate_dataset(dataset)
        total_rows += row_count
        total_errors += len(errors)
        status = "PASS" if not errors else "FAIL"
        print(f"{status}  {dataset['path']} ({row_count} rows)")
        for error in errors:
            print(f"  - {error}")

    print()
    print(
        f"Validated {len(datasets)} dataset(s), {total_rows} row(s): "
        f"{total_errors} error(s)."
    )
    return 1 if total_errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
