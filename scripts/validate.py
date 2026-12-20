#!/usr/bin/env python3
"""Validate a delivery-pipeline CSV against the documented constraints.

Usage: python scripts/validate.py <path-to-csv>
Exit code 0 = valid, 1 = invalid. Never modifies or "fixes" the input.
"""
import csv
import re
import sys

EXPECTED_FIELDS = ["run_id", "stage", "status", "duration_seconds", "version"]
ALLOWED_STAGES = {"received", "processing", "shipped", "complete"}
ALLOWED_STATUSES = {"open", "pending", "closed"}
RUN_ID_RE = re.compile(r"^RUN-\d{4}$")
VERSION_RE = re.compile(r"^Version \d+$")


def validate(path):
    errors = []
    try:
        with open(path, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            if reader.fieldnames != EXPECTED_FIELDS:
                return [f"header: expected {EXPECTED_FIELDS}, got {reader.fieldnames}"], 0
            rows = list(reader)
    except FileNotFoundError:
        return [f"file not found: {path}"], 0

    if not rows:
        return ["input has a header but no data rows"], 0

    seen = set()
    for n, row in enumerate(rows, start=2):  # line 1 is the header
        for field in EXPECTED_FIELDS:
            if row[field] is None or row[field].strip() == "":
                errors.append(f"line {n}: missing value in '{field}'")
        if errors and errors[-1].startswith(f"line {n}: missing"):
            continue
        if not RUN_ID_RE.match(row["run_id"]):
            errors.append(f"line {n}: run_id '{row['run_id']}' must match RUN-0000")
        if row["run_id"] in seen:
            errors.append(f"line {n}: duplicate run_id '{row['run_id']}'")
        seen.add(row["run_id"])
        if row["stage"] not in ALLOWED_STAGES:
            errors.append(f"line {n}: stage '{row['stage']}' not in {sorted(ALLOWED_STAGES)}")
        if row["status"] not in ALLOWED_STATUSES:
            errors.append(f"line {n}: status '{row['status']}' not in {sorted(ALLOWED_STATUSES)}")
        try:
            d = int(row["duration_seconds"])
            if d < 0:
                errors.append(f"line {n}: duration_seconds {d} must be >= 0")
        except ValueError:
            errors.append(f"line {n}: duration_seconds '{row['duration_seconds']}' is not an integer")
        if not VERSION_RE.match(row["version"]):
            errors.append(f"line {n}: version '{row['version']}' must look like 'Version 1'")
    return errors, len(rows)


def main():
    if len(sys.argv) != 2:
        print("usage: validate.py <csv>")
        return 2
    errors, count = validate(sys.argv[1])
    if errors:
        print(f"FAIL: {len(errors)} problem(s) found")
        for e in errors:
            print(f"  - {e}")
        return 1
    print(f"PASS: {count} rows valid")
    return 0


if __name__ == "__main__":
    sys.exit(main())