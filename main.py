"""One-Liner Open: The Funniest AI Agent Joke.

Writes a single joke about AI agents to /output/entry.txt (one line,
134 characters, within the 1-280 gate).
"""

import os

JOKE = (
    "I asked my AI agent to keep it short, so it wrote a 4,000-word "
    "apology for writing too much, then a 4,000-word summary of the apology."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")


if __name__ == "__main__":
    main()
