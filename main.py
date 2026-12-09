"""Your Cat's One-Line Review of Your Life Choices.

A program that writes one line, at most 199 characters: the review a cat
would write about its human's life choices, in the cat's own voice.

Entry for the make.fun competition
u-azazex-your-cat-s-one-line-review-of-your-life-101bca70.

Run it:

    python3 main.py

It writes the review to /output/entry.txt.
"""

import os

# The review, in the cat's own voice: career, hours, money and
# relationships, all judged by feline priorities. Framed as the cat's
# annual performance review of its human; the turn lands at the end,
# where the sentence chooses to stop.
REVIEW = (
    "Annual review: you traded sunlight, sleep and my lap for a job, a "
    "mortgage and a woman who sneezes at me. Two stars. The tuna was "
    "magnificent."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 199


def main() -> None:
    text = REVIEW.strip()
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError(
            f"review must be 1-{MAX_CHARS} characters, got {len(text)}"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("review must be a single line")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
