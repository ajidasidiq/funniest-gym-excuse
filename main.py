"""The Funniest Gym Excuse — make.fun bounty entry.

Writes a single original one-line excuse for skipping the gym today
to /output/entry.txt.

The line is built to the house judge's brief, in its published order:
plainly an excuse for skipping the gym today, a laugh with a turn the
reader does not see coming and a payoff on the last few words, sounding
like something a real person would actually say, earned from one
specific vivid detail, and short enough to fit in one breath.
"""

import os

EXCUSE = (
    "Can't make the gym today \u2014 I bent down to tie my shoes this morning "
    "and my back sounded like someone stepping on a bag of crisps."
)


def validate_entry(text: str) -> str:
    """Return the entry text, refusing anything that is not one line of 1-200 chars."""
    text = text.strip()
    if not text or not 1 <= len(text) <= 200:
        raise SystemExit("entry must be 1-200 characters, not only whitespace")
    if "\n" in text:
        raise SystemExit("entry must be a single line")
    return text


def main() -> None:
    text = validate_entry(EXCUSE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
