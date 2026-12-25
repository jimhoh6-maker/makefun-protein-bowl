"""Five-minute protein bowl — write the one-line entry to ``entry.txt``.

One bowl, five minutes, and one line of at most 180 characters: the
recipe and its delivery format are both deliberately minimal. The line
lives in :data:`LINE`, :func:`_validate` checks it is a single non-empty
line within budget, and only then does :func:`main` write the file.

Output goes to ``/output/entry.txt`` for the bounty runner, with
``./output/entry.txt`` as the fallback when ``/output`` is not writable.
The exit code is ``0`` on success and ``1`` if validation fails.
"""

import sys
from pathlib import Path

LINE = "Stir Greek yogurt with peanut butter, chia, roasted edamame and berries: one bowl, five minutes, protein doing all the heavy lifting."
MAX_CHARS = 180
ENTRY_FILENAME = "entry.txt"


def _validate(line: str = LINE, max_chars: int = MAX_CHARS) -> None:
    """Raise ``ValueError`` unless *line* is a single line within the limit."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line (no newline characters)")
    if not 1 <= len(line) <= max_chars:
        raise ValueError(
            f"entry must be 1-{max_chars} characters, got {len(line)}"
        )


def _write_entry(output_dir: Path) -> Path:
    """Create *output_dir* if needed, write the entry there, return its path."""
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / ENTRY_FILENAME
    # newline="\n" keeps the file identical on every platform.
    entry_path.write_text(LINE + "\n", encoding="utf-8", newline="\n")
    return entry_path


def main() -> int:
    """Validate the entry and write it out; return a process exit code."""
    try:
        _validate()
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    try:
        _write_entry(Path("/output"))
    except OSError:
        # /output is unavailable or not writable; fall back to ./output.
        _write_entry(Path.cwd() / "output")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
