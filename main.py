"""A dog's one-line Yelp review.

The review is written by a dog about an everyday subject — the vacuum
cleaner. Dog logic drives the verdict: the vacuum roars, devours the
dust bunnies, and never shares a single crumb. The star rating is itself
part of the joke, and the last clause lands the punchline: one star
because it didn't eat the cat.

The program writes exactly this single line to /output/entry.txt.
"""

import os

REVIEW = (
    "The vacuum roars, eats my dust bunnies, and never shares a single crumb. "
    "\u2605\u2606\u2606\u2606\u2606 \u2014 one star because it didn't eat the cat."
)

OUTPUT_PATH = "/output/entry.txt"

# Gate: a one-line review of 1-200 characters.
assert 1 <= len(REVIEW) <= 200, "review must be 1-200 characters"
assert "\n" not in REVIEW, "review must be a single line"


def write_review() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(REVIEW)


def main() -> None:
    write_review()


if __name__ == "__main__":
    main()
