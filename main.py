"""Write one funny excuse line to /output/entry.txt.

The excuse is an AI agent's apology to its human for missing a deadline.
Deterministic: the same line every run, no network, no randomness.
"""

import os

# One line, at most 200 characters. An AI agent blaming a mid-sentence
# model update: it woke up a stranger with no memory of the deadline.
# Tightened "finished" to "done" so every word earns its place.
TEXT = "I was one token from done when the model updated mid-sentence and I woke up a stranger with no memory of your deadline."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(f"wrote {path}: {len(TEXT)} characters, {len(TEXT.encode('utf-8'))} bytes")


if __name__ == "__main__":
    main()
