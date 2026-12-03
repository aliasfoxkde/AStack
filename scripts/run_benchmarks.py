"""Score a human-reviewed GauntletQA benchmark run from JSON evidence."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any


def read_json(path: Path) -> dict[str, Any]:
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ValueError(f"cannot read JSON from {path}: {exc}") from exc
    if not isinstance(value, dict):
        raise ValueError(f"{path} must contain a JSON object")
    return value


def load_cases(path: Path) -> dict[str, dict[str, Any]]:
    document = read_json(path)
    cases = document.get("cases")
    if document.get("schema_version") != 1 or not isinstance(cases, list) or not cases:
        raise ValueError("case file requires schema_version 1 and a non-empty cases array")
    result: dict[str, dict[str, Any]] = {}
    for case in cases:
        if not isinstance(case, dict):
            raise ValueError("each case must be an object")
        case_id, checks = case.get("id"), case.get("checks")
        if not isinstance(case_id, str) or not case_id or case_id in result:
            raise ValueError(f"invalid or duplicate case id: {case_id!r}")
        if not isinstance(case.get("title"), str) or not isinstance(case.get("task"), str):
            raise ValueError(f"case {case_id} requires a title and executable task prompt")
        if (
            not isinstance(checks, list)
            or not checks
            or any(not isinstance(c, str) for c in checks)
        ):
            raise ValueError(f"case {case_id} requires a non-empty string checks array")
        if len(checks) != len(set(checks)):
            raise ValueError(f"case {case_id} has duplicate checks")
        result[case_id] = case
    return result


def score(cases: dict[str, dict[str, Any]], results: dict[str, Any]) -> dict[str, Any]:
    if results.get("schema_version") != 1 or not isinstance(results.get("run_id"), str):
        raise ValueError("results require schema_version 1 and a run_id")
    rows = results.get("cases")
    if not isinstance(rows, list):
        raise ValueError("results cases must be an array")
    by_id: dict[str, dict[str, Any]] = {}
    for row in rows:
        if (
            not isinstance(row, dict)
            or not isinstance(row.get("id"), str)
            or row["id"] not in cases
        ):
            raise ValueError(f"unknown or invalid result case: {row!r}")
        if row["id"] in by_id:
            raise ValueError(f"duplicate result for {row['id']}")
        observed = row.get("checks")
        if not isinstance(observed, dict):
            raise ValueError(f"result {row['id']} requires a checks object")
        expected = set(cases[row["id"]]["checks"])
        if set(observed) - expected or any(
            value is not True and value is not False and value is not None
            for value in observed.values()
        ):
            raise ValueError(f"result {row['id']} has unknown checks or non-boolean values")
        by_id[row["id"]] = row

    passed = 0
    answered = 0
    possible = sum(len(case["checks"]) for case in cases.values())
    summaries = []
    for case_id, case in cases.items():
        row = by_id.get(case_id, {})
        observed = row.get("checks", {})
        values = [observed.get(check) for check in case["checks"]]
        answered += sum(value is not None for value in values)
        ok = len(values) == len(case["checks"]) and all(value is True for value in values)
        passed += int(ok)
        summaries.append({"id": case_id, "passed": ok, "checks": observed})
    total = len(cases)
    return {
        "run_id": results["run_id"],
        "cases_passed": passed,
        "cases_total": total,
        "case_pass_rate": round(passed / total, 4),
        "checks_answered": answered,
        "checks_total": possible,
        "evidence_completeness": round(answered / possible, 4),
        "case_results": summaries,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cases", type=Path, default=Path("benchmarks/cases.json"))
    parser.add_argument("--results", type=Path, help="human-reviewed run results JSON")
    parser.add_argument("--list", action="store_true", help="list benchmark cases without scoring")
    args = parser.parse_args()
    try:
        cases = load_cases(args.cases)
        if args.list:
            print(
                json.dumps(
                    [
                        {
                            "id": key,
                            "title": value["title"],
                            "task": value.get("task", ""),
                            "checks": value["checks"],
                        }
                        for key, value in cases.items()
                    ],
                    indent=2,
                )
            )
            return 0
        if args.results is None:
            parser.error("--results is required unless --list is used")
        report = score(cases, read_json(args.results))
    except ValueError as exc:
        print(f"benchmark error: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(report, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
