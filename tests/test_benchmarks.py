"""Contract checks for the capability benchmark scorer."""

from __future__ import annotations

import sys
import unittest
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from scripts.run_benchmarks import load_cases, main, read_json, score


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

    def test_read_json_reports_missing_file(self) -> None:
        with self.assertRaisesRegex(ValueError, "cannot read JSON"):
            read_json(Path("/missing/gauntletqa-benchmark-input.json"))


if __name__ == "__main__":
    unittest.main()
