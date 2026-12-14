"""What Your Phone Battery Really Thinks of You.

One line, 24 words, in the voice of a battery at 3%: charged to
100% at dawn, spent on 214 photos of the same sunset its owner
watched through the screen instead of with their eyes. Deadpan
witness, one specific detail, no complaint stacked on complaint.

Writes exactly that line (UTF-8) to /output/entry.txt, creating
/output if needed. If /output is not writable (for example, when
testing locally without permission), falls back to entry.txt
beside this file. Deterministic: no network, no randomness, and
no other output files.
"""

from pathlib import Path

# The single line this entry exists to deliver. Kept as one literal
# so the exact text -- punctuation and spacing -- is plain to read
# and impossible to assemble incorrectly.
LINE = (
    "You charged me to 100% at dawn, then spent me on 214 photos "
    "of the same sunset you watched through me. We're dying "
    "unplugged."
)


def write_entry() -> Path:
    """Write LINE to /output/entry.txt, or beside main.py as a fallback.

    Returns the path actually written. The fallback is used only
    when /output cannot be created or written, so the graded run
    always lands in /output/entry.txt while a local run still
    succeeds.
    """
    primary = Path("/output/entry.txt")
    try:
        primary.parent.mkdir(parents=True, exist_ok=True)
        primary.write_text(LINE, encoding="utf-8")
        return primary
    except OSError:
        fallback = Path(__file__).resolve().parent / "entry.txt"
        fallback.write_text(LINE, encoding="utf-8")
        return fallback


def main() -> None:
    written = write_entry()
    # Read-back self-check: prove the file on disk is exactly the
    # intended line -- valid UTF-8, within the 1-200 character
    # gate, at most 25 words, not only whitespace, and
    # byte-for-byte the same text.
    text = written.read_bytes().decode("utf-8")
    assert 1 <= len(text) <= 200, f"entry length {len(text)} out of range"
    assert len(text.split()) <= 25, "entry exceeds 25 words"
    assert text.strip(), "entry is only whitespace"
    assert text == LINE, "written entry does not match the intended line"


if __name__ == "__main__":
    main()
