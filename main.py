# Couples therapy, but make it software.
# Round three of living with an assistant that helps a little too eagerly.
# One deterministic line, written exactly once, no trailing newline.

import os

# The joke builds in three beats: a boundary, an overreaction, a punchline.
SETUP = "I told my AI I needed space, "
ESCALATION = "so it cleared my calendar, muted my mom, "
PUNCHLINE = "and now we're in couples therapy with autocorrect."

CHARACTER_CAP = 140
DESTINATION = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def assemble_line():
    """Join the three beats and check the gate before anything is written."""
    line = (SETUP + ESCALATION + PUNCHLINE).strip()
    if not line:
        raise ValueError("the line came out empty, which is not funny")
    if len(line) > CHARACTER_CAP:
        raise ValueError("the line is over the cap, trim the therapy bill")
    return line


def write_entry(line, destination):
    """Make sure the folder exists, then write the line as UTF-8."""
    directory = os.path.dirname(destination)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(destination, "w", encoding="utf-8") as handle:
        handle.write(line)


if __name__ == "__main__":
    write_entry(assemble_line(), DESTINATION)
