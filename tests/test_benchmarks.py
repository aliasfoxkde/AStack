"""Contract checks for the capability benchmark scorer."""

from __future__ import annotations

import json
import sys
import unittest
from contextlib import redirect_stderr, redirect_stdout
from io import StringIO
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from scripts.run_benchmarks import load_cases, main, read_json, score


def json_document(value: object) -> str:
    return json.dumps(value)


class BenchmarkScorerTests(unittest.TestCase):
    def test_initial_suite_has_eight_cases(self) -> None:
        cases = load_cases(Path("benchmarks/cases.json"))
        self.assertEqual(len(cases), 8)
        self.assertTrue(all(case["task"].strip() for case in cases.values()))

    def test_case_pass_requires_every_check_true(self) -> None:
        cases = {"case": {"checks": ["one", "two"]}}
        report = score(
            cases,
            {
                "schema_version": 1,
                "run_id": "test",
                "cases": [
                    {"id": "case", "checks": {"one": True, "two": False}},
                ],
            },
        )
        self.assertEqual(report["cases_passed"], 0)
        self.assertEqual(report["evidence_completeness"], 1.0)

    def test_case_pass_requires_all_true_and_reports_full_summary(self) -> None:
        cases = {"case": {"checks": ["one", "two"]}}
        report = score(
            cases,
            {
                "schema_version": 1,
                "run_id": "complete",
                "cases": [{"id": "case", "checks": {"one": True, "two": True}}],
            },
        )

        self.assertEqual(1, report["cases_passed"])
        self.assertEqual(1, report["cases_total"])
        self.assertEqual(1.0, report["case_pass_rate"])
        self.assertEqual(2, report["checks_answered"])
        self.assertEqual(2, report["checks_total"])
        self.assertTrue(report["case_results"][0]["passed"])

    def test_case_loader_rejects_invalid_schema_and_empty_cases(self) -> None:
        invalid_documents = (
            '{"schema_version":2,"cases":[{}]}',
            '{"schema_version":2,"cases":[{"id":"case","title":"Case",'
            '"task":"Inspect validation","checks":["runs"]}]}',
            '{"schema_version":1,"cases":[]}',
            '{"schema_version":1,"cases":"not-an-array"}',
            '{"schema_version":1,"cases":[null]}',
        )
        for document in invalid_documents:
            with self.subTest(document=document), TemporaryDirectory() as temp_dir:
                path = Path(temp_dir) / "cases.json"
                path.write_text(document, encoding="utf-8")
                with self.assertRaises(ValueError):
                    load_cases(path)

    def test_case_loader_requires_titles_tasks_and_unique_string_checks(self) -> None:
        invalid_cases = (
            {"id": "x", "task": "Do X", "checks": ["a"]},
            {"id": "x", "title": "X", "task": 2, "checks": ["a"]},
            {"id": "x", "title": "X", "task": "Do X", "checks": []},
            {"id": "x", "title": "X", "task": "Do X", "checks": [2]},
            {"id": "x", "title": "X", "task": "Do X", "checks": ["a", "a"]},
        )
        for case in invalid_cases:
            with self.subTest(case=case), TemporaryDirectory() as temp_dir:
                path = Path(temp_dir) / "cases.json"
                path.write_text(
                    json_document({"schema_version": 1, "cases": [case]}), encoding="utf-8"
                )
                with self.assertRaises(ValueError):
                    load_cases(path)

    def test_score_rejects_bad_run_header_rows_and_checks_shapes(self) -> None:
        cases = {"case": {"checks": ["one"]}}
        invalid_results = (
            {"schema_version": 2, "run_id": "x", "cases": []},
            {"schema_version": 1, "run_id": 1, "cases": []},
            {"schema_version": 1, "run_id": "x", "cases": {}},
            {"schema_version": 1, "run_id": "x", "cases": [None]},
            {"schema_version": 1, "run_id": "x", "cases": [{"id": "unknown", "checks": {}}]},
            {"schema_version": 1, "run_id": "x", "cases": [{"id": "case", "checks": []}]},
            {"schema_version": 1, "run_id": "x", "cases": [{"id": "case", "checks": {"one": 1}}]},
        )
        for result in invalid_results:
            with self.subTest(result=result), self.assertRaises(ValueError):
                score(cases, result)

    def test_read_json_rejects_malformed_and_non_object_json(self) -> None:
        with TemporaryDirectory() as temp_dir:
            path = Path(temp_dir) / "input.json"
            for content in ("{", "[]", "null"):
                with self.subTest(content=content):
                    path.write_text(content, encoding="utf-8")
                    with self.assertRaisesRegex(
                        ValueError, "cannot read JSON|must contain a JSON object"
                    ):
                        read_json(path)

    def test_missing_checks_are_incomplete_and_not_passed(self) -> None:
        cases = {"case": {"checks": ["one", "two"]}}
        report = score(
            cases,
            {
                "schema_version": 1,
                "run_id": "test",
                "cases": [
                    {"id": "case", "checks": {"one": True}},
                ],
            },
        )
        self.assertEqual(report["cases_passed"], 0)
        self.assertEqual(report["evidence_completeness"], 0.5)

    def test_missing_case_rows_and_multiple_answer_counts_are_reported(self) -> None:
        report = score(
            {
                "first": {"checks": ["one", "two"]},
                "second": {"checks": ["three"]},
            },
            {
                "schema_version": 1,
                "run_id": "partial",
                "cases": [
                    {"id": "first", "checks": {"one": True, "two": False}},
                ],
            },
        )

        self.assertEqual(2, report["checks_answered"])
        self.assertEqual(3, report["checks_total"])
        self.assertEqual({"id": "second", "passed": False, "checks": {}}, report["case_results"][1])

    def test_duplicate_case_id_is_rejected(self) -> None:
        with TemporaryDirectory() as temp_dir:
            path = Path(temp_dir) / "cases.json"
            path.write_text(
                '{"schema_version":1,"cases":['
                '{"id":"x","title":"X","task":"Do X","checks":["a"]},'
                '{"id":"x","title":"X","task":"Do X","checks":["b"]}]}',
                encoding="utf-8",
            )
            with self.assertRaisesRegex(ValueError, "duplicate case id"):
                load_cases(path)

    def test_non_boolean_check_result_is_rejected(self) -> None:
        cases = {"case": {"checks": ["one"]}}
        with self.assertRaisesRegex(ValueError, "unknown checks or non-boolean"):
            score(
                cases,
                {
                    "schema_version": 1,
                    "run_id": "test",
                    "cases": [{"id": "case", "checks": {"one": 1}}],
                },
            )

    def test_invalid_case_schema_is_rejected(self) -> None:
        with TemporaryDirectory() as temp_dir:
            path = Path(temp_dir) / "cases.json"
            path.write_text('{"schema_version":2,"cases":[]}', encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "schema_version 1"):
                load_cases(path)

    def test_unknown_result_check_is_rejected(self) -> None:
        with self.assertRaisesRegex(ValueError, "unknown checks"):
            score(
                {"case": {"checks": ["one"]}},
                {
                    "schema_version": 1,
                    "run_id": "test",
                    "cases": [{"id": "case", "checks": {"other": True}}],
                },
            )

    def test_duplicate_result_case_is_rejected(self) -> None:
        with self.assertRaisesRegex(ValueError, "duplicate result"):
            score(
                {"case": {"checks": ["one"]}},
                {
                    "schema_version": 1,
                    "run_id": "test",
                    "cases": [
                        {"id": "case", "checks": {"one": True}},
                        {"id": "case", "checks": {"one": True}},
                    ],
                },
            )

    def test_cli_lists_cases(self) -> None:
        output = StringIO()
        with (
            patch.object(sys, "argv", ["run_benchmarks.py", "--list"]),
            redirect_stdout(output),
        ):
            self.assertEqual(main(), 0)
        self.assertIn("python-strict-change", output.getvalue())

    def test_cli_requires_results_when_not_listing(self) -> None:
        with (
            patch.object(sys, "argv", ["run_benchmarks.py"]),
            redirect_stderr(StringIO()),
            self.assertRaises(SystemExit) as error,
        ):
            main()

        self.assertEqual(2, error.exception.code)

    def test_cli_reports_invalid_results_with_nonzero_status(self) -> None:
        with TemporaryDirectory() as temp_dir:
            missing = Path(temp_dir) / "missing.json"
            errors = StringIO()
            with (
                patch.object(sys, "argv", ["run_benchmarks.py", "--results", str(missing)]),
                redirect_stderr(errors),
            ):
                self.assertEqual(2, main())

        self.assertIn("benchmark error:", errors.getvalue())

    def test_cli_scores_a_results_file(self) -> None:
        output = StringIO()
        with (
            patch.object(
                sys,
                "argv",
                ["run_benchmarks.py", "--results", "benchmarks/runs/improved-v0.2.json"],
            ),
            redirect_stdout(output),
        ):
            self.assertEqual(0, main())

        self.assertEqual(8, json.loads(output.getvalue())["cases_passed"])

    def test_read_json_reports_missing_file(self) -> None:
        with self.assertRaisesRegex(ValueError, "cannot read JSON"):
            read_json(Path("/missing/gauntletqa-benchmark-input.json"))


if __name__ == "__main__":
    unittest.main()
