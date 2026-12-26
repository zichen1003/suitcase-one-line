"""Emit the suitcase's post-trip complaint as a single line.

The joke is built in three beats so the voice stays clear:
1. the indignity of being sat on to force the zip shut,
2. the abandonment by the door once home, and
3. what is still trapped inside a week later.
Keeping the beats separate makes it easy to tune the wording
without accidentally breaking the one-line gate.
"""

import os
import stat
from pathlib import Path

MAX_CHARS = 160

OPENING = "You sat on me to zip me shut, dragged me home"
ABANDONMENT = "then abandoned me by the door all week"
# "zipped around" echoes the forced zip in the opening, and the damp
# swimwear is the detail every traveller recognises a week too late.
PAYOFF = "still zipped around dirty laundry, damp swimwear, and good intentions"

LINE = f"{OPENING}, {ABANDONMENT} — {PAYOFF}."


def validate(line: str) -> str:
    """Return the line unchanged, or raise if it would fail the gate."""
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"entry must be 1-{MAX_CHARS} characters, got {len(line)}"
        )
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if line != line.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    return line


def output_path() -> Path:
    """Prefer the grader's output directory, falling back locally."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured) / "entry.txt"
    return Path("/output/entry.txt")


def write_entry(destination: Path | None = None) -> Path:
    """Write the validated line, with a local fallback if needed.

    In the grader, /output exists and is writable. When run by hand
    on a machine where /output cannot be created, fall back to
    ./output/entry.txt next to the working directory instead of
    failing outright.
    """
    line = validate(LINE)
    target = destination if destination is not None else output_path()
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(line + "\n", encoding="utf-8")
    except OSError:
        target = Path.cwd() / "output" / "entry.txt"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(line + "\n", encoding="utf-8")
    # The grader reads /output as a different user, so keep it readable.
    target.chmod(stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    return target


if __name__ == "__main__":
    write_entry()
