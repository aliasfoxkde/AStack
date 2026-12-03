import io
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

import scripts.validate_skill_catalog as catalog
from scripts.validate_skill_catalog import parse_frontmatter, validate_skill


class SkillCatalogContractTests(unittest.TestCase):
    def test_frontmatter_parses_supported_scalar_fields(self) -> None:
        self.assertEqual(
            {
                "name": "sample",
                "description": "A skill: with a colon",
                "disable-model-invocation": "false",
            },
            parse_frontmatter(
                "---\nname: 'sample'\ndescription: \"A skill: with a colon\"\n"
                "disable-model-invocation: false\n unsupported: ignored\n---\n"
            ),
        )

    def test_frontmatter_skips_invalid_lines_and_keeps_parsing(self) -> None:
        parsed = parse_frontmatter(
            "---\nname: sample\ninvalid line\n description: ignored\ndescription: retained\n---\n"
        )

        self.assertEqual({"name": "sample", "description": "retained"}, parsed)

    def test_accepts_loader_readable_skill_and_existing_reference(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            skill_dir = Path(temporary) / "sample"
            (skill_dir / "references").mkdir(parents=True)
            (skill_dir / "references" / "rules.md").write_text("# Rules\n", encoding="utf-8")
            (skill_dir / "SKILL.md").write_text(
                """---
name: sample
description: Use for sample work.
---

[Rules](references/rules.md)
""",
                encoding="utf-8",
            )

            self.assertEqual([], validate_skill(skill_dir))

    def test_rejects_name_drift_and_invalid_invocation_boolean(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            skill_dir = Path(temporary) / "sample"
            skill_dir.mkdir()
            (skill_dir / "SKILL.md").write_text(
                """---
name: other
description: Use for sample work.
disable-model-invocation: yes
---
""",
                encoding="utf-8",
            )

            errors = validate_skill(skill_dir)
            self.assertTrue(any("name must match" in error for error in errors))
            self.assertTrue(any("boolean literal" in error for error in errors))

    def test_rejects_missing_frontmatter(self) -> None:
        with self.assertRaisesRegex(ValueError, "frontmatter"):
            parse_frontmatter("# Not a skill\n")

    def test_frontmatter_requires_a_closing_delimiter(self) -> None:
        with self.assertRaisesRegex(ValueError, "missing loader-readable YAML frontmatter"):
            parse_frontmatter("---\nname: sample\ndescription: incomplete\n")

    def test_rejects_missing_file_and_invalid_frontmatter(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            skill_dir = Path(temporary) / "sample"
            skill_dir.mkdir()
            self.assertIn("missing SKILL.md", validate_skill(skill_dir)[0])
            (skill_dir / "SKILL.md").write_text("# Invalid\n", encoding="utf-8")
            self.assertIn("frontmatter", validate_skill(skill_dir)[0])

    def test_rejects_empty_fields_and_missing_reference(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            skill_dir = Path(temporary) / "sample"
            skill_dir.mkdir()
            (skill_dir / "SKILL.md").write_text(
                """---
name:
description:
---

[Missing](references/missing.md)
""",
                encoding="utf-8",
            )

            errors = validate_skill(skill_dir)
            self.assertTrue(any("name must be nonempty" in error for error in errors))
            self.assertTrue(any("description must be nonempty" in error for error in errors))
            self.assertTrue(any("missing reference" in error for error in errors))

    def test_reference_validator_accepts_external_links_anchors_and_local_files(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            skill_dir = Path(temporary) / "sample"
            (skill_dir / "references").mkdir(parents=True)
            (skill_dir / "references" / "rules.md").write_text("# Rules\n", encoding="utf-8")
            (skill_dir / "SKILL.md").write_text(
                "---\nname: sample\ndescription: Sample skill.\n---\n\n"
                "[Web](https://example.com) [Missing](references/missing.md) "
                "[Anchor](#section) [Rules](references/rules.md#start)\n",
                encoding="utf-8",
            )

            errors = validate_skill(skill_dir)
            self.assertEqual(1, len(errors))
            self.assertIn("missing reference references/missing.md", errors[0])

    def test_catalog_main_reports_valid_and_invalid_catalogs(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            skill_dir = root / "sample"
            skill_dir.mkdir()
            (skill_dir / "SKILL.md").write_text(
                "---\nname: sample\ndescription: A sample skill.\n---\n",
                encoding="utf-8",
            )
            output = io.StringIO()
            with patch.object(catalog, "SKILLS", root), redirect_stdout(output):
                self.assertEqual(0, catalog.main())
            self.assertIn("validated 1 skill", output.getvalue())

            (skill_dir / "SKILL.md").write_text("invalid\n", encoding="utf-8")
            output = io.StringIO()
            with patch.object(catalog, "SKILLS", root), redirect_stdout(output):
                self.assertEqual(1, catalog.main())
            self.assertIn("frontmatter", output.getvalue())

    def test_catalog_main_reports_missing_catalog(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            output = io.StringIO()
            with (
                patch.object(catalog, "SKILLS", Path(temporary) / "missing"),
                redirect_stdout(output),
            ):
                self.assertEqual(1, catalog.main())
            self.assertIn("catalog missing", output.getvalue())


if __name__ == "__main__":
    unittest.main()
