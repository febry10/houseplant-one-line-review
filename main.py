"""Entry for make.fun competition
"Your Houseplant's One-Line Review of You"
(slug: u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277).

Writes the houseplant's one-line performance review of its caretaker
to /output/entry.txt. The line is 177 characters (UTF-8), within the
1-199 character limit.

Revision notes (second pass): the middle beat was reworked after a
mock-judge against the criteria (plant voice, comic timing, originality,
economy). The first draft said the human "still calls my yellow leaves
'aesthetic'" — the most familiar caretaking joke in the line, and the
longest clause, which slowed the three-beat list. The revised beat —
"moved me closer to the window like it was a promotion" — is a fresher,
more specific observation that also leans into the review framing:
the plant as an undervalued employee given a window seat instead of
water. It keeps the 1-vs-2 count rhythm (watered once, apologized
twice) and the deadpan "hostage with photosynthesis" close.
"""

import os

MAX_CHARS = 199

LINE = (
    "Day 214. He watered me once, apologized to the Wi-Fi router twice, "
    "and moved me closer to the window like it was a promotion. "
    "I am not decor. I am a hostage with photosynthesis."
)


def validate(line: str) -> None:
    """Guard the competition's hard limits before writing anything."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"entry must be 1-{MAX_CHARS} characters, got {len(line)}"
        )
    line.encode("utf-8")  # must be valid UTF-8


def main() -> None:
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
