#!/usr/bin/env python3
"""What Your Phone Battery Really Thinks of You — one-line entry.

Writes exactly one line to /output/entry.txt (UTF-8, single line),
creating /output if missing. Falls back to ./entry.txt beside this
file only if /output is not writable.
"""

from pathlib import Path

LINE = (
    "You charged me to 100% at dawn, then spent me on 214 photos "
    "of the same sunset you watched through me. We're dying unplugged."
)


def output_path() -> Path:
    primary_dir = Path("/output")
    try:
        primary_dir.mkdir(parents=True, exist_ok=True)
        probe = primary_dir / ".write-probe"
        probe.write_text("", encoding="utf-8")
        probe.unlink()
        return primary_dir / "entry.txt"
    except OSError:
        return Path(__file__).resolve().parent / "entry.txt"


def verify(path: Path) -> None:
    """Read the written file back and check it against the entry rules."""
    try:
        text = path.read_bytes().decode("utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        raise SystemExit(f"self-check failed: cannot read back {path}: {exc}") from exc
    lines = text.splitlines()
    if len(lines) != 1:
        raise SystemExit(f"self-check failed: expected a single line, got {len(lines)}")
    if lines[0] != LINE:
        raise SystemExit("self-check failed: written line does not match the entry line")
    if not 1 <= len(lines[0]) <= 200:
        raise SystemExit(
            f"self-check failed: length {len(lines[0])} outside 1-200 characters"
        )
    if len(lines[0].split()) > 25:
        raise SystemExit(
            f"self-check failed: {len(lines[0].split())} words exceeds the 25-word limit"
        )


def main() -> None:
    path = output_path()
    path.write_text(LINE + "\n", encoding="utf-8")
    verify(path)
    print(LINE)
    print(f"characters: {len(LINE)}")
    print(f"words: {len(LINE.split())}")
    print(f"written: {path}")


if __name__ == "__main__":
    main()
