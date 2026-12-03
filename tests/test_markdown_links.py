"""Tests for the dependency-free Markdown link validator."""

import tempfile
import unittest
from pathlib import Path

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
                "![Logo](assets/logo.svg \"Logo\")\n",
                encoding="utf-8",
            )

            self.assertEqual([], validate_markdown_links(root))

    def test_reports_missing_and_out_of_root_targets_with_line_numbers(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary) / "repo"
            root.mkdir()
            readme = root / "README.md"
            readme.write_text(
                "# Project\n"
                "[Missing](docs/not-here.md)\n"
                "[Outside](../secret.md)\n",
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
            "```markdown",
            "[Not a real link](missing.md)",
            "```",
            "[Real link](present.md)",
        ]
        filtered = strip_fenced_code([line.replace("@", bt) for line in lines])
        self.assertEqual(["# Example", "", "", "", "[Real link](present.md)"], filtered)

    def test_supports_titled_and_angle_bracket_destinations(self) -> None:
        self.assertEqual("docs/guide.md", parse_destination("docs/guide.md \"A guide\""))
        self.assertEqual("docs/guide with spaces.md", parse_destination("<docs/guide with spaces.md>"))

    def test_reports_missing_repository_root(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            missing = Path(temporary) / "missing"
            self.assertTrue(any("does not exist" in error for error in validate_markdown_links(missing)))


if __name__ == "__main__":
    unittest.main()
