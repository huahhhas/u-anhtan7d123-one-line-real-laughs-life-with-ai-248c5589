"""One Line, Real Laughs: Life With AI Assistants.

Writes one funny line about daily life with an AI assistant
to /output/entry.txt.
"""

import os

ENTRY = (
    "My assistant reminds me to drink water, stretch, and call Mom. "
    "I've officially outsourced being a functioning adult to autocomplete."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 140 characters, not only white space.
    assert ENTRY.strip() and len(ENTRY) <= 140, len(ENTRY)
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
