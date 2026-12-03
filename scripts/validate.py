#!/usr/bin/env python
"""Repository validator for ExpertMind.

Dependency-free. Checks, in order:

  1. SKILL.md exists and has a YAML frontmatter block.
  2. `name` is present, lowercase, hyphenated, and <= 64 characters.
  3. `description` is present, between 60 and 1024 characters.
  4. The declared version agrees across SKILL.md, CHANGELOG.md and CITATION.cff.
  5. Every relative markdown link in every .md file resolves on disk.
  6. Markdown files contain no CRLF line endings and no tab-indented lines.

Exit code 1 on any failure, 0 on success.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
SCHEME_RE = re.compile(r"^(?:https?:|mailto:|tel:|#)")

errors: list[str] = []
notes: list[str] = []


def fail(message: str) -> None:
    errors.append(message)


def read_frontmatter(text: str) -> dict[str, str] | None:
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None
    try:
        end = next(i for i in range(1, len(lines)) if lines[i].strip() == "---")
    except StopIteration:
        return None
    fields: dict[str, str] = {}
    for line in lines[1:end]:
        match = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", line)
        if match:
            key, value = match.group(1), match.group(2).strip()
            fields[key] = value.strip("'\"")
    return fields


def check_skill() -> str | None:
    skill = ROOT / "SKILL.md"
    if not skill.is_file():
        fail("SKILL.md is missing at repository root")
        return None

    text = skill.read_text(encoding="utf-8")
    fields = read_frontmatter(text)
    if fields is None:
        fail("SKILL.md has no parsable YAML frontmatter block")
        return None

    name = fields.get("name", "")
    if not name:
        fail("SKILL.md frontmatter is missing `name`")
    elif not NAME_RE.match(name):
        fail(f"`name: {name}` must be lowercase, hyphen-separated, no spaces")
    elif len(name) > 64:
        fail("`name` exceeds 64 characters")
    elif ROOT.name.lower() != name:
        notes.append(
            f"folder is `{ROOT.name}` but the skill name is `{name}` - "
            f"install as a folder named `{name}` so hosts can resolve it"
        )

    description = fields.get("description", "")
    if not description:
        fail("SKILL.md frontmatter is missing `description` (this is the trigger field)")
    elif len(description) < 60:
        fail(f"`description` is {len(description)} chars; it must state when to use the skill")
    elif len(description) > 1024:
        fail(f"`description` is {len(description)} chars, over the 1024 limit")

    metadata_version = None
    for line in text.splitlines():
        match = re.match(r"^\s{2}version:\s*['\"]?([0-9]+\.[0-9]+\.[0-9]+)", line)
        if match:
            metadata_version = match.group(1)
            break
    if metadata_version is None:
        fail("SKILL.md metadata block is missing `version`")
    return metadata_version


def check_versions(skill_version: str | None) -> None:
    changelog = ROOT / "CHANGELOG.md"
    citation = ROOT / "CITATION.cff"

    if changelog.is_file():
        releases = re.findall(r"^##\s*\[([0-9]+\.[0-9]+\.[0-9]+)\]", changelog.read_text(encoding="utf-8"), re.M)
        if not releases:
            fail("CHANGELOG.md has no dated release heading")
        elif skill_version and releases[0] != skill_version:
            fail(f"CHANGELOG newest release {releases[0]} != SKILL.md version {skill_version}")

    if citation.is_file():
        match = re.search(r"^version:\s*['\"]?([0-9.]+)", citation.read_text(encoding="utf-8"), re.M)
        if not match:
            fail("CITATION.cff has no `version` field")
        elif skill_version and match.group(1) != skill_version:
            fail(f"CITATION.cff version {match.group(1)} != SKILL.md version {skill_version}")
    else:
        fail("CITATION.cff is missing")


def check_links(path: Path, text: str) -> None:
    for raw in LINK_RE.findall(text):
        target = raw.strip().split(" ", 1)[0].strip("<>")
        if SCHEME_RE.match(target):
            continue
        target = target.split("#", 1)[0]
        if not target:
            continue
        resolved = (path.parent / target).resolve()
        try:
            resolved.relative_to(ROOT.resolve())
        except ValueError:
            fail(f"{path.relative_to(ROOT)}: link escapes the repository - {target}")
            continue
        if not resolved.exists():
            fail(f"{path.relative_to(ROOT)}: broken link - {target}")


def check_markdown_files() -> None:
    for path in sorted(ROOT.rglob("*.md")):
        if any(part in {".git", "node_modules"} for part in path.parts):
            continue
        text = path.read_text(encoding="utf-8")
        if "\r\n" in text:
            fail(f"{path.relative_to(ROOT)}: CRLF line endings; use LF")
        for number, line in enumerate(text.splitlines(), 1):
            if line.startswith("\t") or re.match(r"^( {2,}|\t)\t", line):
                fail(f"{path.relative_to(ROOT)}:{number}: tab used for indentation")
                break
        check_links(path, text)


def main() -> int:
    version = check_skill()
    check_versions(version)
    check_markdown_files()

    for note in notes:
        print(f"note: {note}")
    if errors:
        print()
        for error in errors:
            print(f"FAIL: {error}")
        print(f"\n{len(errors)} problem(s) found")
        return 1

    print("OK - frontmatter, versions and links are valid")
    return 0


if __name__ == "__main__":
    sys.exit(main())
