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

# The pitch, one line, 144 characters (the gate allows 1-200).
#
# Joke structure, in three beats:
#   1. Setup — a named object with an ordinary job: the Wireless
#      Extension Cord exists to extend your reach to a power socket.
#   2. Swerve — it delivers exactly zero inches of extra reach, so the
#      job is done worse than nothing; the cord is wireless, which is
#      precisely why it cannot extend anything.
#   3. Deadpan payoff — the total failure is sold as a safety feature:
#      your phone stays "safely" beside the wall socket it never left.
# The pitch never breaks character: it is a confident sales line for a
# product that does nothing, which is what makes an investor laugh.
PITCH = (
    "Meet the Wireless Extension Cord: it extends your reach by exactly "
    "zero inches, so your phone stays safely beside the wall socket it "
    "never left."
)

MAX_PITCH_CHARS = 200

# The kit's harness runs the program in a sandbox where /output is the
# artifact directory. ENTRY_OUTPUT exists only so the entry can be
# verified locally from a fresh clone without root access.
DEFAULT_OUTPUT = "/output/entry.txt"


def validate_pitch(pitch: str) -> str:
    """Check the pitch fits the gate (1-200 chars, one line, not blank).

    Returns the pitch unchanged so callers can chain it straight into
    the writer; raises ValueError on anything the gate would refuse.
    """
    stripped = pitch.strip()
    if not stripped:
        raise ValueError("pitch must not be blank")
    if "\n" in stripped or "\r" in stripped:
        raise ValueError("pitch must be a single line")
    if len(stripped) > MAX_PITCH_CHARS:
        raise ValueError(
            f"pitch is {len(stripped)} chars, over the "
            f"{MAX_PITCH_CHARS}-char limit"
        )
    return stripped


def write_entry(pitch: str, output_path: str) -> None:
    """Validate the pitch and write it as the entry file."""
    text = validate_pitch(pitch)
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(text)


def main() -> None:
    output_path = os.environ.get("ENTRY_OUTPUT", DEFAULT_OUTPUT)
    write_entry(PITCH, output_path)


if __name__ == "__main__":
    main()
