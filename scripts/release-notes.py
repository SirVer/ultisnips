#!/usr/bin/env python3
"""Print the ChangeLog section of a release as GitHub-flavoured markdown.

GitHub renders every newline in release notes as a hard break, so the
hard-wrapped ChangeLog cannot be pasted verbatim. This script extracts
the `version <tag>` section, turns the category lines into `##` headings
and joins each wrapped entry into a single line.

Usage: scripts/release-notes.py <tag>
  e.g. scripts/release-notes.py 4.0 > notes.md
"""

import argparse
import sys
from pathlib import Path

CHANGELOG = Path(__file__).resolve().parent.parent / "ChangeLog"


def section_lines(tag: str) -> list[str]:
    """Returns the lines below the `version <tag>` header up to the next header."""
    lines = CHANGELOG.read_text(encoding="utf-8").splitlines()
    header = f"version {tag} "
    try:
        start = next(i for i, line in enumerate(lines) if line.startswith(header))
    except StopIteration:
        sys.exit(f"No 'version {tag}' section in {CHANGELOG}")
    end = next(
        (i for i in range(start + 1, len(lines)) if lines[i][:1] not in ("", "\t")),
        len(lines),
    )
    return lines[start + 1 : end]


def to_markdown(lines: list[str]) -> str:
    out: list[str] = []
    for raw in lines:
        line = raw.strip()
        if not line:
            continue
        if raw.startswith("\t  "):
            out[-1] += " " + line
        elif line.startswith("- "):
            out.append(line)
        else:
            if out:
                out.append("")
            out.append(f"## {line}")
    return "\n".join(out) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("tag", help="Release version, e.g. 4.0")
    args = parser.parse_args()
    sys.stdout.write(to_markdown(section_lines(args.tag)))


if __name__ == "__main__":
    main()
