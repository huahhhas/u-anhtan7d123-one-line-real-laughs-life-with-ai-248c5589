"""One Line, Real Laughs: Life With AI Assistants.

Writes one funny line about daily life with an AI assistant
to /output/entry.txt.
"""

import os

ENTRY = (
    "My AI finishes my sentences, emails, and grocery lists — "
    "I'm basically its emotional support human with a charging cable."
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
        fh.write(entry)


if __name__ == "__main__":
    main()
