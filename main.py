"""Entry for make.fun competition
"Your Houseplant's One-Line Review of You"
(slug: u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277).

Writes the houseplant's one-line performance review of its caretaker
to /output/entry.txt. The line is 164 characters (UTF-8), within the
1-199 character limit.
"""

import os

LINE = (
    "Day 214. He watered me once, apologized to the Wi-Fi router twice, "
    "and still calls my yellow leaves 'aesthetic.' I am not decor. "
    "I am a hostage with photosynthesis."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
