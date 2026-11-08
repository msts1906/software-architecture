#!/usr/bin/env python3
"""
validate_adr.py — Check an ADR file against skills/software-architecture/assets/adr-template.md.

Run immediately after writing/editing an ADR, before presenting it to the user:

    python3 <skill-dir>/scripts/validate_adr.py <path-to-adr.md>

No third-party dependencies. Exit 0 + "OK: <file>" on success, exit 1 + one "ERROR: ..."
line per problem on failure. Also prints "WARN: ..." lines for non-fatal issues.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

FILENAME_RE = re.compile(r"^(\d{4})-[a-z0-9]+(?:-[a-z0-9]+)*\.md$")
TITLE_RE = re.compile(r"^#\s+(\d{4})\.\s+.+$")
FRONTMATTER_RE = re.compile(r"^---\n(.*?)\n---\n", re.DOTALL)
TIMESTAMP_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
REQUIRED_SECTIONS = ["Status", "Context", "Decision", "Consequences"]
KNOWN_STATUSES = {"Accepted", "Proposed", "Superseded"}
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


def has_frontmatter(path: Path) -> bool:
    return bool(FRONTMATTER_RE.match(path.read_text(encoding="utf-8")))


def validate(path: Path) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []

    fm_match = FILENAME_RE.match(path.name)
    if not fm_match:
        errors.append(
            f"filename '{path.name}' doesn't match NNNN-kebab-slug.md (4-digit zero-padded number)"
        )
        filename_number = None
    else:
        filename_number = fm_match.group(1)

    text = path.read_text(encoding="utf-8")
    frontmatter, body = parse_frontmatter(text)
    file_has_frontmatter = bool(frontmatter)

    siblings = [s for s in path.parent.glob("*.md") if s != path]
    sibling_has_frontmatter = [has_frontmatter(s) for s in siblings]
    if sibling_has_frontmatter and all(sibling_has_frontmatter) and not file_has_frontmatter:
        warnings.append(
            "every other ADR in this directory has OKF frontmatter but this file doesn't "
            "— consider adopting it for consistency"
        )

    if file_has_frontmatter:
        for key in REQUIRED_FRONTMATTER_KEYS:
            if key not in frontmatter:
                errors.append(f"frontmatter missing required key '{key}'")
        if frontmatter.get("type") != "ADR":
            errors.append(f"frontmatter 'type' must be 'ADR', got {frontmatter.get('type')!r}")
        ts = frontmatter.get("timestamp", "")
        if ts and not TIMESTAMP_RE.match(ts):
            errors.append(f"frontmatter 'timestamp' {ts!r} is not YYYY-MM-DD")

    lines = body.strip("\n").splitlines()
    title_line = lines[0] if lines else ""
    title_match = TITLE_RE.match(title_line)
    if not title_match:
        errors.append(f"first content line must match '# NNNN. Title', got {title_line!r}")
    elif filename_number and title_match.group(1) != filename_number:
        errors.append(
            f"title number '{title_match.group(1)}' doesn't match filename number '{filename_number}'"
        )

    sections = split_sections(body)
    section_names = list(sections.keys())
    required_in_order = [s for s in REQUIRED_SECTIONS if s in section_names]
    if required_in_order != REQUIRED_SECTIONS:
        missing = [s for s in REQUIRED_SECTIONS if s not in section_names]
        if missing:
            errors.append(f"missing required section(s): {', '.join(missing)}")
        elif required_in_order != REQUIRED_SECTIONS:
            errors.append(
                f"required sections out of order: found {required_in_order}, expected {REQUIRED_SECTIONS}"
            )

    for name in REQUIRED_SECTIONS:
        if name in sections and not sections[name].strip():
            errors.append(f"section '## {name}' is empty")

    status_body = sections.get("Status", "").strip()
    if status_body and status_body not in KNOWN_STATUSES:
        warnings.append(
            f"Status '{status_body}' is not one of the known values {sorted(KNOWN_STATUSES)} "
            "(not an error — projects may extend this)"
        )

    return errors, warnings


def main() -> int:
    if len(sys.argv) != 2:
        print("usage: validate_adr.py <path-to-adr.md>", file=sys.stderr)
        return 2

    path = Path(sys.argv[1])
    if not path.is_file():
        print(f"ERROR: file not found: {path}", file=sys.stderr)
        return 1

    fm_match = FILENAME_RE.match(path.name)
    this_number = fm_match.group(1) if fm_match else None

    dup_errors: list[str] = []
    if this_number:
        for sibling in path.parent.glob("*.md"):
            if sibling == path:
                continue
            other_match = FILENAME_RE.match(sibling.name)
            if other_match and other_match.group(1) == this_number:
                dup_errors.append(f"duplicate ADR number '{this_number}' also used by {sibling.name}")

    errors, warnings = validate(path)
    errors.extend(dup_errors)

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
