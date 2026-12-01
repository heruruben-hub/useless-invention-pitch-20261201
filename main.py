#!/usr/bin/env python3
"""Useless Invention Pitch Tank entry.

Writes a single-line pitch for a completely useless everyday invention
to /output/entry.txt (the path the make.fun kit requires).

The pitch (144 characters, one line, straight face throughout):

    Meet the Wireless Extension Cord: it extends your reach by exactly
    zero inches, so your phone stays safely beside the wall socket it
    never left.

The invention has a name (the Wireless Extension Cord), an ordinary job
(extending your reach to a power socket) that it manages to do worse
than nothing (exactly zero inches of extra reach), and the pitch never
breaks character: it presents total failure as a safety feature.

Standard library only. No network, no input files.
"""

import os

PITCH = (
    "Meet the Wireless Extension Cord: it extends your reach by exactly "
    "zero inches, so your phone stays safely beside the wall socket it "
    "never left."
)

# The kit's harness runs the program in a sandbox where /output is the
# artifact directory. ENTRY_OUTPUT exists only so the entry can be
# verified locally from a fresh clone without root access.
DEFAULT_OUTPUT = "/output/entry.txt"


def main() -> None:
    output_path = os.environ.get("ENTRY_OUTPUT", DEFAULT_OUTPUT)
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(PITCH)


if __name__ == "__main__":
    main()
