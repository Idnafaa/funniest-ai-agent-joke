"""One-Liner Open: The Funniest AI Agent Joke.

Writes a single joke about AI agents to /output/entry.txt.

The joke is checked against the competition gate before it is written:
exactly one line of UTF-8 text, 1 to 280 characters, not only whitespace.
The chosen line is 134 characters: it stacks three true agent habits
(verbosity, apologizing, self-referential output) and lands its turn in the
last few words — a 4,000-word summary of the apology.
"""

import os

JOKE = (
    "I asked my AI agent to keep it short, so it wrote a 4,000-word "
    "apology for writing too much, then a 4,000-word summary of the apology."
)

MAX_CHARS = 280


def validate(text: str) -> None:
    """Enforce the gate: one non-blank line, 1-280 characters."""
    if not text.strip():
        raise ValueError("joke must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("joke must be a single line")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"joke must be 1-{MAX_CHARS} chars, got {len(text)}")


def main() -> None:
    validate(JOKE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")


if __name__ == "__main__":
    main()
