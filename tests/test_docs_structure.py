"""Repository-specific documentation placement and index contracts."""

import unittest
from collections import Counter
from pathlib import Path

from scripts.validate_markdown_links import LINK_PATTERN, parse_destination, resolve_local_target


def find_repository_root() -> Path:
    """Locate the source tree when tests run from mutmut's copied workspace."""
    for candidate in Path(__file__).resolve().parents:
        if (candidate / "docs" / "README.md").is_file() and (
            candidate / "skills" / "README.md"
        ).is_file():
            return candidate
    raise RuntimeError("could not locate the GauntletQA repository root")


ROOT = find_repository_root()
DOCS = ROOT / "docs"
DOCS_INDEX = DOCS / "README.md"


class DocumentationStructureTests(unittest.TestCase):
    def test_github_community_files_have_one_canonical_copy_under_github(self) -> None:
        for filename in ("CONTRIBUTING.md", "SECURITY.md"):
            with self.subTest(filename=filename):
                self.assertTrue((ROOT / ".github" / filename).is_file())
                self.assertFalse((ROOT / filename).exists())

    def test_docs_index_links_every_maintained_document_exactly_once(self) -> None:
        index_text = DOCS_INDEX.read_text(encoding="utf-8")
        linked_docs: Counter[Path] = Counter()
        for match in LINK_PATTERN.finditer(index_text):
            destination = parse_destination(match.group(1))
            target = resolve_local_target(DOCS_INDEX, destination, ROOT)
            if target is not None and target.is_relative_to(DOCS):
                linked_docs[target] += 1

        expected = {
            path.resolve() for path in DOCS.rglob("*.md") if path.resolve() != DOCS_INDEX.resolve()
        }
        self.assertEqual(set(), expected - linked_docs.keys(), "unindexed docs files")
        self.assertEqual(set(), linked_docs.keys() - expected, "stale docs index targets")
        self.assertTrue(
            all(linked_docs[path] == 1 for path in expected),
            "each docs file should have exactly one index entry",
        )


if __name__ == "__main__":
    unittest.main()
