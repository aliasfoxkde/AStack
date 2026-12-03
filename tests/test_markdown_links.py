"""Tests for the dependency-free Markdown link validator."""

import contextlib
import io
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from scripts import validate_markdown_links as validator
from scripts.validate_markdown_links import (
    parse_destination,
    strip_fenced_code,
    validate_file,
    validate_markdown_links,
)


class MarkdownLinkValidatorTests(unittest.TestCase):
    def test_valid_relative_external_anchor_and_image_links(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            docs = root / "docs"
            assets = root / "assets"
            docs.mkdir()
            assets.mkdir()
            (docs / "README.md").write_text("# Docs\n", encoding="utf-8")
            (docs / "guide.md").write_text("# Guide\n", encoding="utf-8")
            (assets / "logo.svg").write_text("<svg/>\n", encoding="utf-8")
            readme = root / "README.md"
            readme.write_text(
                "[Guide](docs/guide.md)\n"
                "[Docs](docs/)\n"
                "[Top](#top)\n"
                "[Web](https://example.com)\n"
                "[Email](mailto:team@example.com)\n"
                '![Logo](assets/logo.svg "Logo")\n',
                encoding="utf-8",
            )

            self.assertEqual([], validate_markdown_links(root))

    def test_reports_missing_and_out_of_root_targets_with_line_numbers(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary) / "repo"
            root.mkdir()
            readme = root / "README.md"
            readme.write_text(
                "# Project\n[Missing](docs/not-here.md)\n[Outside](../secret.md)\n",
                encoding="utf-8",
            )

            errors = validate_file(readme, root)
            self.assertEqual(2, len(errors))
            self.assertIn("README.md:2", errors[0])
            self.assertIn("docs/not-here.md", errors[0])
            self.assertIn("README.md:3", errors[1])
            self.assertIn("../secret.md", errors[1])

    def test_ignores_links_inside_fenced_code_blocks(self) -> None:
        lines = [
            "# Example",
            "~~~markdown",
            "[Not a real link](missing.md)",
            "~~~",
            "[Real link](present.md)",
        ]
        filtered = strip_fenced_code(lines)
        self.assertEqual(["# Example", "", "", "", "[Real link](present.md)"], filtered)

    def test_fences_require_a_matching_character_and_sufficient_length_to_close(self) -> None:
        lines = ["```", "~~~", "``", "still fenced", "```", "outside"]
        self.assertEqual(["", "", "", "", "", "outside"], strip_fenced_code(lines))

    def test_supports_titled_and_angle_bracket_destinations(self) -> None:
        self.assertEqual("docs/guide.md", parse_destination('docs/guide.md "A guide"'))
        self.assertEqual(
            "docs/guide with spaces.md", parse_destination("<docs/guide with spaces.md>")
        )

    def test_reports_missing_repository_root(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            missing = Path(temporary) / "missing"
            self.assertTrue(
                any("does not exist" in error for error in validate_markdown_links(missing))
            )

    def test_directory_links_accept_index_and_existing_directories(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            docs = root / "docs"
            empty = root / "empty"
            docs.mkdir()
            empty.mkdir()
            (docs / "index.md").write_text("# Index\n", encoding="utf-8")
            readme = root / "README.md"
            readme.write_text("[Docs](docs/)\n[Empty](empty/)\n", encoding="utf-8")

            self.assertEqual([], validate_file(readme, root))

    def test_empty_destination_is_ignored(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            readme = root / "README.md"
            readme.write_text("[empty]( )\n", encoding="utf-8")

            self.assertEqual([], validate_file(readme, root))

    def test_repository_walk_skips_ignored_directories_and_symlinked_markdown(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            ignored = root / "node_modules"
            ignored.mkdir()
            (ignored / "generated.md").write_text("[bad](missing.md)\n", encoding="utf-8")
            (root / "real.md").write_text("# Valid\n", encoding="utf-8")
            (root / "linked.md").symlink_to(root / "real.md")

            self.assertEqual([], validate_markdown_links(root))

    def test_main_reports_link_errors(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / "README.md").write_text("[Missing](missing.md)\n", encoding="utf-8")
            output = io.StringIO()

            with patch.object(validator, "ROOT", root), contextlib.redirect_stdout(output):
                result = validator.main()

            self.assertEqual(1, result)
            self.assertIn("unresolved local link", output.getvalue())

    def test_main_reports_count_of_valid_markdown_files(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / "README.md").write_text("# Valid\n", encoding="utf-8")
            output = io.StringIO()

            with patch.object(validator, "ROOT", root), contextlib.redirect_stdout(output):
                result = validator.main()

            self.assertEqual(0, result)
            self.assertIn("1 file(s)", output.getvalue())


if __name__ == "__main__":
    unittest.main()
