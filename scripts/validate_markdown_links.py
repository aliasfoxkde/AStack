"""Validate local Markdown links without external dependencies."""

from __future__ import annotations

import re
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
LINK_PATTERN = re.compile(r"!?(?:\[[^\]]*\])\(([^)]+)\)")
FENCE_CHARS = {chr(96), "~"}
IGNORED_DIRS = {".git", ".venv", ".pytest_cache", "node_modules"}


def strip_fenced_code(lines: list[str]) -> list[str]:
    """Blank fenced code blocks while preserving source line numbers."""
    result: list[str] = []
    fence_char: str | None = None
    fence_size = 0

    for line in lines:
        stripped = line.lstrip()
        first = stripped[:1]
        if first in FENCE_CHARS:
            run_size = len(stripped) - len(stripped.lstrip(first))
            if fence_char is None and run_size >= 3:
                fence_char = first
                fence_size = run_size
                result.append("")
                continue
            if fence_char == first and run_size >= fence_size:
                fence_char = None
                fence_size = 0
                result.append("")
                continue
        result.append("" if fence_char is not None else line)

    return result


def parse_destination(raw: str) -> str:
    """Extract a Markdown destination, excluding an optional title."""
    value = raw.strip()
    if value.startswith("<"):
        closing = value.find(">")
        return value[1:closing] if closing >= 0 else value[1:]
    return value.split(maxsplit=1)[0] if value else ""


def resolve_local_target(markdown_file: Path, destination: str, root: Path) -> Path | None:
    """Resolve a local file/directory destination; return None for non-file links."""
    parsed = urlsplit(destination)
    if parsed.scheme or parsed.netloc or not parsed.path:
        return None

    decoded_path = unquote(parsed.path)
    target = Path(decoded_path)
    candidate = (
        root / target.relative_to("/") if target.is_absolute() else markdown_file.parent / target
    )
    candidate = candidate.resolve()
    if candidate.is_dir():
        for index_name in ("README.md", "index.md"):
            index_file = candidate / index_name
            if index_file.is_file():
                return index_file
    return candidate


def validate_file(markdown_file: Path, root: Path) -> list[str]:
    errors: list[str] = []
    lines = strip_fenced_code(markdown_file.read_text(encoding="utf-8").splitlines())
    for line_number, line in enumerate(lines, start=1):
        for match in LINK_PATTERN.finditer(line):
            destination = parse_destination(match.group(1))
            if not destination:
                continue
            target = resolve_local_target(markdown_file, destination, root)
            escapes_root = False
            if target is not None:
                try:
                    target.relative_to(root.resolve())
                except ValueError:
                    escapes_root = True
            if target is not None and (escapes_root or not target.exists()):
                try:
                    display_target = target.relative_to(root).as_posix()
                except ValueError:
                    display_target = target.as_posix()
                errors.append(
                    f"{markdown_file.relative_to(root).as_posix()}:{line_number}: "
                    f"unresolved local link '{destination}' (resolved to '{display_target}')"
                )
    return errors


def validate_markdown_links(root: Path) -> list[str]:
    """Check local Markdown destinations throughout the repository."""
    if not root.is_dir():
        return [f"repository root does not exist: {root}"]

    errors: list[str] = []
    for markdown_file in sorted(root.rglob("*.md")):
        if any(part in IGNORED_DIRS for part in markdown_file.relative_to(root).parts):
            continue
        if markdown_file.is_file() and not markdown_file.is_symlink():
            errors.extend(validate_file(markdown_file, root))
    return errors


def main() -> int:
    errors = validate_markdown_links(ROOT)
    if errors:
        print("\n".join(errors))
        return 1
    markdown_count = sum(
        1
        for path in ROOT.rglob("*.md")
        if not any(part in IGNORED_DIRS for part in path.relative_to(ROOT).parts)
        and path.is_file()
        and not path.is_symlink()
    )
    print(f"validated local Markdown links in {markdown_count} file(s)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
