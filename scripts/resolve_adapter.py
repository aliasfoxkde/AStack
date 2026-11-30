"""Resolve task-specific, explicitly enabled adapters without loading the catalog."""

from __future__ import annotations

import argparse
import json
import re
import tomllib
from datetime import date
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
REGISTRY = ROOT / "integrations" / "registry.toml"
PINNED_REVISION = re.compile(r"^[0-9a-f]{40}$")


def valid_review_date(value: object) -> bool:
    if not isinstance(value, str):
        return False
    try:
        return date.fromisoformat(value).isoformat() == value
    except ValueError:
        return False


def load_registry(path: Path = REGISTRY) -> dict[str, Any]:
    with path.open("rb") as registry_file:
        return tomllib.load(registry_file)


def resolve_adapters(
    registry: dict[str, Any], task: str, enabled: list[str]
) -> list[dict[str, Any]]:
    adapters = registry.get("adapters", {})
    unknown = sorted(set(enabled) - set(adapters))
    if unknown:
        raise ValueError(f"unknown adapter(s): {', '.join(unknown)}")

    selected = []
    for adapter_id in sorted(set(enabled)):
        adapter = adapters[adapter_id]
        if task not in adapter.get("capabilities", []):
            continue
        third_party = bool(adapter.get("third_party", False))
        revision = str(adapter.get("revision", ""))
        provenance_complete = (
            bool(PINNED_REVISION.fullmatch(revision))
            and valid_review_date(adapter.get("review_date"))
            and isinstance(adapter.get("local_deviations"), str)
            and bool(adapter.get("local_deviations"))
            and isinstance(adapter.get("required_tools"), list)
        )
        provenance_complete = not third_party or provenance_complete
        has_reference = bool(adapter.get("reference"))
        selected.append(
            {
                "id": adapter_id,
                "status": adapter.get("status", "unknown"),
                "source": adapter.get("source", ""),
                "revision": revision,
                "reference": adapter.get("reference", ""),
                "loadable": provenance_complete and has_reference,
                "review_required": third_party and not provenance_complete,
                "permissions": adapter.get("permissions", ""),
                "fallback": adapter.get("fallback", "core workflow"),
            }
        )
    return selected


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--task", required=True, help="single capability, such as web or ci")
    parser.add_argument("--enable", action="append", default=[], help="explicit adapter ID")
    args = parser.parse_args()
    try:
        selected = resolve_adapters(load_registry(), args.task, args.enable)
    except (OSError, tomllib.TOMLDecodeError, ValueError) as error:
        parser.error(str(error))
    print(json.dumps({"task": args.task, "adapters": selected}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
