#!/usr/bin/env python3
"""Name the Final Boss — make.fun entry.

Writes the final boss name to ``entry.txt`` inside the output directory
chosen by the harness (``MAKEFUN_OUTPUT_DIR`` when set, ``/output``
otherwise). Standard library only; no network, no files read.
"""

import os
import sys

# The name of the final boss. Two words, spoken as a title before the
# last fight: dread for the menace, meridian for the scale — a line
# that runs the whole length of the world, and the thing waiting at
# its far end.
BOSS_NAME = "Dread Meridian"


def output_dir() -> str:
    """Return the directory the harness wants the entry written to.

    The harness sets MAKEFUN_OUTPUT_DIR for the sandbox run; falling
    back to /output keeps the script runnable by hand as well.
    """
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if chosen:
        return chosen
    return "/output"


def validate_name(name: str) -> str:
    """Check the name fits the bounty gate: 1-60 chars, not only whitespace."""
    stripped = name.strip()
    if not stripped or len(name.encode("utf-8")) > 60:
        raise ValueError("boss name must be 1-60 UTF-8 characters")
    return name


def main() -> int:
    name = validate_name(BOSS_NAME)
    target_dir = output_dir()
    os.makedirs(target_dir, exist_ok=True)
    entry_path = os.path.join(target_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(name)
    return 0


if __name__ == "__main__":
    sys.exit(main())
