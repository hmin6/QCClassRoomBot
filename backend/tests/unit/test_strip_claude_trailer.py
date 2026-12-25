"""Tests for the commit-msg hook, run as a script the way pre-commit runs it."""

import subprocess
import sys
from pathlib import Path

import pytest

SCRIPT = Path(__file__).parents[2] / "tools" / "strip_claude_trailer.py"


def run_hook(tmp_path: Path, message: bytes) -> bytes:
    message_file = tmp_path / "COMMIT_EDITMSG"
    message_file.write_bytes(message)
    subprocess.run([sys.executable, str(SCRIPT), str(message_file)], check=True)
    return message_file.read_bytes()


@pytest.mark.parametrize(
    "line",
    [
        "Co-authored-by: Claude <noreply@anthropic.com>",
        "Co-Authored-By: Claude Opus 5.6 (1M context) <noreply@anthropic.com>",
        "CO-AUTHORED-BY: CLAUDE <NOREPLY@ANTHROPIC.COM>",
        "Co-authored-by: Claude <claude@example.com>",
        "Co-authored-by: Claude Code",
        "Co-authored-by: Some Bot <noreply@anthropic.com>",
        "Generated with Claude Code",
        "🤖 Generated with [Claude Code](https://claude.com/claude-code)",
        "?? Generated with [Claude Code](https://claude.com/claude-code)",
    ],
)
def test_removes_attribution_line(tmp_path: Path, line: str) -> None:
    message = f"feat: add a thing\n\nBody text.\n{line}\nRefs: abc\n".encode()

    assert run_hook(tmp_path, message) == b"feat: add a thing\n\nBody text.\nRefs: abc\n"


@pytest.mark.parametrize(
    "line",
    [
        "Co-authored-by: Ada Lovelace <ada@example.com>",
        "Co-authored-by: Claude Monet <monet@example.com>",
        "Strip the Co-authored-by: Claude trailer from commits.",
        'Also strip "Generated with Claude Code" lines.',
    ],
)
def test_keeps_other_lines(tmp_path: Path, line: str) -> None:
    message = f"feat: add a thing\n\n{line}\n".encode()

    assert run_hook(tmp_path, message) == message


def test_removes_every_attribution_line_and_keeps_human_coauthor(tmp_path: Path) -> None:
    message = (
        "feat: add a thing\n\n"
        "🤖 Generated with [Claude Code](https://claude.com/claude-code)\n\n"
        "Co-authored-by: Ada Lovelace <ada@example.com>\n"
        "Co-authored-by: Claude <noreply@anthropic.com>"
    ).encode()

    assert run_hook(tmp_path, message) == (
        b"feat: add a thing\n\n\nCo-authored-by: Ada Lovelace <ada@example.com>\n"
    )


def test_preserves_line_endings_and_non_utf8_bytes(tmp_path: Path) -> None:
    message = b"fix: caf\xe9\r\n\r\nBody\r\nCo-authored-by: Claude <noreply@anthropic.com>\r\n"

    assert run_hook(tmp_path, message) == b"fix: caf\xe9\r\n\r\nBody\r\n"
