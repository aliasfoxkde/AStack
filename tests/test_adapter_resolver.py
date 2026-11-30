import io
import json
import sys
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

import scripts.resolve_adapter as resolver
from scripts.resolve_adapter import load_registry, resolve_adapters


class AdapterResolverTests(unittest.TestCase):
    def test_default_selection_loads_no_adapters(self) -> None:
        self.assertEqual([], resolve_adapters(load_registry(), "web", []))

    def test_only_matching_enabled_adapter_is_returned(self) -> None:
        selected = resolve_adapters(load_registry(), "web", ["modern-web-guidance", "aegis"])

        self.assertEqual(["modern-web-guidance"], [adapter["id"] for adapter in selected])
        self.assertFalse(selected[0]["loadable"])
        self.assertTrue(selected[0]["review_required"])

    def test_pinned_and_reviewed_third_party_source_is_loadable(self) -> None:
        registry = {
            "adapters": {
                "reviewed": {
                    "capabilities": ["web"],
                    "third_party": True,
                    "revision": "a" * 40,
                    "review_date": "2026-11-30",
                    "local_deviations": "none",
                    "required_tools": [],
                    "reference": "references/web.md",
                }
            }
        }

        selected = resolve_adapters(registry, "web", ["reviewed"])

        self.assertTrue(selected[0]["loadable"])
        self.assertFalse(selected[0]["review_required"])

    def test_tag_without_review_provenance_is_not_loadable(self) -> None:
        registry = {
            "adapters": {
                "unreviewed": {
                    "capabilities": ["web"],
                    "third_party": True,
                    "revision": "v1.2.3",
                    "reference": "references/web.md",
                }
            }
        }

        selected = resolve_adapters(registry, "web", ["unreviewed"])

        self.assertFalse(selected[0]["loadable"])
        self.assertTrue(selected[0]["review_required"])

    def test_invalid_review_date_is_not_loadable(self) -> None:
        registry = {
            "adapters": {
                "reviewed": {
                    "capabilities": ["web"],
                    "third_party": True,
                    "revision": "a" * 40,
                    "review_date": "2026-99-30",
                    "local_deviations": "none",
                    "required_tools": [],
                    "reference": "references/web.md",
                }
            }
        }

        selected = resolve_adapters(registry, "web", ["reviewed"])

        self.assertFalse(selected[0]["loadable"])
        self.assertTrue(selected[0]["review_required"])

    def test_unknown_enabled_adapter_fails_closed(self) -> None:
        with self.assertRaisesRegex(ValueError, "unknown adapter"):
            resolve_adapters(load_registry(), "ci", ["not-in-registry"])

    def test_cli_outputs_only_matching_enabled_adapter(self) -> None:
        output = io.StringIO()
        with (
            patch.object(
                sys,
                "argv",
                ["resolve_adapter.py", "--task", "ci", "--enable", "gitforge"],
            ),
            redirect_stdout(output),
        ):
            self.assertEqual(0, resolver.main())

        response = json.loads(output.getvalue())
        self.assertEqual("ci", response["task"])
        self.assertEqual(["gitforge"], [item["id"] for item in response["adapters"]])


if __name__ == "__main__":
    unittest.main()
