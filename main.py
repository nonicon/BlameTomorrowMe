#!/usr/bin/env python3
"""BlameTomorrowMe — one line said to an alarm clock.

Writes the entry line to /output/entry.txt (UTF-8, a single line).
The output directory can be overridden with the OUTPUT_DIR
environment variable, which is how the grader points the program
at its mounted output volume.
"""

import os
from pathlib import Path

LINE = (
    "Shut up for nine minutes and blame tomorrow-me — "
    "he's the idiot who set you, I'm just the guy he did this to."
)


def main() -> None:
    out = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    # Clean only the contents of the output directory, never the
    # directory itself: under the grader it is a mount point.
    for child in out.iterdir():
        if child.is_dir() and not child.is_symlink():
            for nested in sorted(child.rglob("*"), reverse=True):
                if nested.is_dir() and not nested.is_symlink():
                    nested.rmdir()
                else:
                    nested.unlink()
            child.rmdir()
        else:
            child.unlink()
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
