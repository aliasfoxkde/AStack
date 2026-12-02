import io
import json
import sys
import unittest
from contextlib import redirect_stderr, redirect_stdout
from unittest.mock import patch

import scripts.resolve_adapter as resolver
from scripts.resolve_adapter import load_registry, resolve_adapters


class AdapterResolverTests(unittest.TestCase):
    def test_review_date_requires_a_canonical_iso_date(self) -> None:
        for value, expected in (
            ("2026-11-30", True),
            ("2026-11-30T00:00:00", False),
            ("2026-2-03", False),
            ("2026-02-30", False),
            (None, False),
            (20261130, False),
        ):
            with self.subTest(value=value):
                self.assertEqual(expected, resolver.valid_review_date(value))

    def test_default_selection_loads_no_adapters(self) -> None:
        self.assertEqual([], resolve_adapters(load_registry(), "web", []))

    def test_missing_adapter_table_is_an_empty_registry(self) -> None:
        self.assertEqual([], resolve_adapters({}, "web", []))

    def test_malformed_registry_and_adapter_metadata_fail_closed(self) -> None:
        invalid_registries: tuple[object, ...] = (
            None,
            [],
            {"adapters": []},
            {"adapters": {"": {}}},
            {"adapters": {1: {}}},
            {"adapters": {"web": None}},
            {"adapters": {"web": {"capabilities": None}}},
            {"adapters": {"web": {"capabilities": ["web", 1]}}},
            {"adapters": {"web": {"third_party": "false"}}},
        )
        for registry in invalid_registries:
            with self.subTest(registry=registry), self.assertRaises(ValueError):
                resolve_adapters(registry, "web", ["web"])

    def test_empty_adapter_id_is_rejected_before_selection(self) -> None:
        with self.assertRaisesRegex(ValueError, "adapter IDs must be non-empty"):
            resolve_adapters({"adapters": {"": {}}}, "web", [""])

    def test_non_string_reference_does_not_make_adapter_loadable(self) -> None:
        selected = resolve_adapters(
            {"adapters": {"local": {"capabilities": ["web"], "reference": 1}}},
            "web",
            ["local"],
        )

        self.assertFalse(selected[0]["loadable"])
        self.assertEqual("", selected[0]["reference"])

    def test_matching_adapters_are_deduplicated_and_sorted(self) -> None:
        registry = {
            "adapters": {
                "zeta": {"capabilities": ["web"], "reference": "zeta.md"},
                "alpha": {"capabilities": ["web"], "reference": "alpha.md"},
                "other": {"capabilities": ["ci"], "reference": "other.md"},
            }
        }

        selected = resolve_adapters(registry, "web", ["zeta", "alpha", "zeta"])

        self.assertEqual(["alpha", "zeta"], [adapter["id"] for adapter in selected])

    def test_optional_adapter_metadata_uses_documented_safe_defaults(self) -> None:
        selected = resolve_adapters(
            {"adapters": {"local": {"capabilities": ["ci"], "reference": "local.md"}}},
            "ci",
            ["local"],
        )

        self.assertEqual(
            {
                "id": "local",
                "status": "unknown",
                "source": "",
                "revision": "",
                "reference": "local.md",
                "loadable": True,
                "review_required": False,
                "permissions": "",
                "fallback": "core workflow",
            },
            selected[0],
        )

    def test_third_party_requires_every_provenance_field_and_reference(self) -> None:
        base = {
            "capabilities": ["web"],
            "third_party": True,
            "revision": "a" * 40,
            "review_date": "2026-11-30",
            "local_deviations": "none",
            "required_tools": [],
            "reference": "references/web.md",
        }
        invalid_variants = (
            {"revision": "a" * 39},
            {"review_date": None},
            {"local_deviations": ""},
            {"required_tools": None},
            {"reference": ""},
        )
        for changes in invalid_variants:
            with self.subTest(changes=changes):
                adapter = {**base, **changes}
                selected = resolve_adapters(
                    {"adapters": {"external": adapter}}, "web", ["external"]
                )
                self.assertFalse(selected[0]["loadable"])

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

    def test_cli_reports_registry_errors_as_argument_errors(self) -> None:
        with (
            patch.object(sys, "argv", ["resolve_adapter.py", "--task", "web"]),
            patch.object(resolver, "load_registry", side_effect=OSError("unreadable")),
            redirect_stderr(io.StringIO()),
            self.assertRaises(SystemExit) as error,
        ):
            resolver.main()

        self.assertEqual(2, error.exception.code)


if __name__ == "__main__":
    unittest.main()
