"""One Line, Real Laughs: Life With AI Assistants.

Writes one funny line about daily life with an AI assistant
to /output/entry.txt.
"""

import os

ENTRY = (
    "My assistant reminds me to drink water, stretch, and call Mom. "
    "I've officially outsourced being a functioning adult to autocomplete."
)


def validate(entry: str) -> str:
    """Enforce the gate: 1-140 characters, not only white space."""
    cleaned = entry.strip()
    if not 1 <= len(cleaned) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(cleaned)}")
    return cleaned


def main() -> None:
    entry = validate(ENTRY)
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(entry + "\n")


if __name__ == "__main__":
    main()
