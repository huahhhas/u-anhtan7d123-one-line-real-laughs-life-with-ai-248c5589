# Life with an AI assistant, distilled to a single joke.
# The program is deliberately tiny: one constant, one file write.
# Deterministic output means every grading run sees exactly the same line.

import os

JOKE_PARTS = [
    "My AI finishes my sentences, emails, and grocery lists — ",
    "I'm basically its emotional support human with a charging cable.",
]

MAX_CHARS = 140
OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def build_line():
    """Join the parts and enforce the competition gate locally."""
    line = "".join(JOKE_PARTS).strip()
    if not line:
        raise ValueError("entry line must not be empty")
    if len(line) > MAX_CHARS:
        raise ValueError("entry line exceeds the 140 character cap")
    return line


def emit(line, destination):
    """Create the output folder if needed, then write without a newline."""
    folder = os.path.dirname(destination)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(destination, "w", encoding="utf-8") as handle:
        handle.write(line)


if __name__ == "__main__":
    emit(build_line(), OUTPUT_PATH)
