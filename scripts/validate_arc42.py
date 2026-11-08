#!/usr/bin/env python3
"""
validate_arc42.py — Check an arc42 architecture doc against
skills/software-architecture/assets/arc42-template.md.

Run immediately after writing/editing the doc, before presenting it to the user:

    python3 <skill-dir>/scripts/validate_arc42.py <path-to-arc42.md>

No third-party dependencies. Exit 0 + "OK: <file>" on success, exit 1 + one "ERROR: ..."
line per problem on failure. Also prints "WARN: ..." lines for non-fatal issues.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

FRONTMATTER_RE = re.compile(r"^---\n(.*?)\n---\n", re.DOTALL)
TIMESTAMP_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
TITLE_RE = re.compile(r"^#\s+.+$")
LINK_RE = re.compile(r"\]\(([^)]+)\)")

REQUIRED_SECTIONS = [
    "Introduction and Goals",
    "Constraints",
    "Context and Scope",
    "Solution Strategy",
    "Building Block View",
    "Runtime View",
    "Deployment View",
    "Crosscutting Concepts",
    "Architecture Decisions",
    "Quality Requirements",
    "Risks and Technical Debt",
    "Glossary",
]
REQUIRED_FRONTMATTER_KEYS = ["type", "title", "description", "tags", "timestamp"]


def parse_frontmatter(text: str) -> tuple[dict[str, str], str]:
    m = FRONTMATTER_RE.match(text)
    if not m:
        return {}, text
    block = m.group(1)
    fields: dict[str, str] = {}
    for line in block.splitlines():
        if ":" not in line:
            continue
        key, _, value = line.partition(":")
        fields[key.strip()] = value.strip()
    return fields, text[m.end():]


def split_sections(body: str) -> dict[str, str]:
    sections: dict[str, str] = {}
    current: str | None = None
    buf: list[str] = []
    for line in body.splitlines():
        h2 = re.match(r"^##\s+(.+?)\s*$", line)
        if h2:
            if current is not None:
                sections[current] = "\n".join(buf).strip()
            current = h2.group(1)
            buf = []
        elif current is not None:
            buf.append(line)
    if current is not None:
        sections[current] = "\n".join(buf).strip()
    return sections


def validate(path: Path) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []

    text = path.read_text(encoding="utf-8")
    frontmatter, body = parse_frontmatter(text)

    if frontmatter:
        for key in REQUIRED_FRONTMATTER_KEYS:
            if key not in frontmatter:
                errors.append(f"frontmatter missing required key '{key}'")
        if frontmatter.get("type") != "Architecture":
            errors.append(
                f"frontmatter 'type' must be 'Architecture', got {frontmatter.get('type')!r}"
            )
        ts = frontmatter.get("timestamp", "")
        if ts and not TIMESTAMP_RE.match(ts):
            errors.append(f"frontmatter 'timestamp' {ts!r} is not YYYY-MM-DD")

    lines = body.strip("\n").splitlines()
    title_line = lines[0] if lines else ""
    if not TITLE_RE.match(title_line):
        errors.append(f"first content line must be a '# Title' heading, got {title_line!r}")

    sections = split_sections(body)
    section_names = list(sections.keys())
    missing = [s for s in REQUIRED_SECTIONS if s not in section_names]
    if missing:
        errors.append(f"missing required section(s): {', '.join(missing)}")

    present_in_order = [s for s in section_names if s in REQUIRED_SECTIONS]
    expected_order = [s for s in REQUIRED_SECTIONS if s in section_names]
    if present_in_order != expected_order:
        errors.append(
            f"required sections out of order: found {present_in_order}, expected {expected_order}"
        )

    for name in REQUIRED_SECTIONS:
        if name in sections and not sections[name].strip():
            errors.append(f"section '## {name}' is empty")

    decisions_body = sections.get("Architecture Decisions", "")
    if decisions_body:
        linked_paths = LINK_RE.findall(decisions_body)
        if not linked_paths:
            warnings.append(
                "'## Architecture Decisions' has no markdown links to ADR files"
            )
        for link in linked_paths:
            target = (path.parent / link).resolve()
            if not target.is_file():
                warnings.append(
                    f"'## Architecture Decisions' links to '{link}', which doesn't exist on disk"
                )

    return errors, warnings


def main() -> int:
    if len(sys.argv) != 2:
        print("usage: validate_arc42.py <path-to-arc42.md>", file=sys.stderr)
        return 2

    path = Path(sys.argv[1])
    if not path.is_file():
        print(f"ERROR: file not found: {path}", file=sys.stderr)
        return 1

    errors, warnings = validate(path)

    for w in warnings:
        print(f"WARN: {w}")
    for e in errors:
        print(f"ERROR: {e}")

    if errors:
        return 1
    print(f"OK: {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
