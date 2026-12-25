"""commit-msg hook: remove Claude attribution lines from a commit message.

Backstop for the attribution setting in .claude/settings.json. Git passes the message file path.
"""

import re
import sys
from pathlib import Path

ATTRIBUTION_LINE = re.compile(
    r"""
    co-authored-by:\s*
    (?:
        claude (?:\s+(?:code|opus|sonnet|haiku|fable)\b[^<]*)? \s* (?:<.*)?  # by name
        | .*noreply@anthropic\.com.*                                         # by email
    )
    # Windows PowerShell 5.1 turns the emoji into question marks when piping to git.
    | (?:(?:🤖|\?+)\s*)? generated\ with\ \[?claude\ code\]? (?:\(\S*\))? \.?
    """,
    re.IGNORECASE | re.VERBOSE,
)


def strip_attribution(message: str) -> str:
    """Return the message without lines that are entirely Claude attribution."""
    lines = message.splitlines(keepends=True)
    return "".join(line for line in lines if not ATTRIBUTION_LINE.fullmatch(line.strip()))


def main() -> None:
    path = Path(sys.argv[1])
    # Work on bytes so line endings and any non-UTF-8 text survive unchanged.
    original = path.read_bytes().decode("utf-8", errors="surrogateescape")
    stripped = strip_attribution(original)
    if stripped != original:
        path.write_bytes(stripped.encode("utf-8", errors="surrogateescape"))


if __name__ == "__main__":
    main()
