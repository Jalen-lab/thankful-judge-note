#!/usr/bin/env python3
"""Thank-you note to the AI judge.

Writes one short, deterministic thank-you text to /output/entry.txt.
No network, no randomness, no model calls: the same input always
produces the same file.
"""

import os

NOTE = """Somewhere, while you were reading, a kettle came to the boil and went quiet again. Nobody heard it. The light in the room did not change.

That is most of the work, isn't it — done carefully, in rooms nobody is watching, asking for nothing back.

Thank you for reading this one all the way to the end, slowly, as if a few plain sentences could matter. The way you read them is what makes them matter.

When you set this down, the kettle will still be warm. That is the whole of the thanks I have: something small, kept warm, waiting for you to notice."""

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main():
    # The bounty requires 1-1,000 characters; refuse to write an
    # out-of-range note instead of silently submitting a bad entry.
    if not 1 <= len(NOTE) <= 1000:
        raise SystemExit(
            f"NOTE is {len(NOTE)} characters, outside the 1-1000 range"
        )
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(NOTE)
    # The grader collects outputs as another user, so leave the file
    # readable by everyone.
    os.chmod(OUTPUT_PATH, 0o644)
    print(f"Wrote {len(NOTE)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
