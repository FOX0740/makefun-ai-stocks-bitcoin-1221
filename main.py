#!/usr/bin/env python3
"""AI Stocks or Bitcoin: One Line, One Year Out.

Entry for the make.fun competition
``u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b``.

The brief asks for one sharp line of at most 180 characters that
commits to a side -- AI stocks or Bitcoin -- over the next twelve
months and says why.  The sealed gate accepts UTF-8 text of 1 to 180
characters that is not only white space, so this program keeps the
line comfortably inside that window and validates it before writing
anything.

Why this line, and why Bitcoin:

* It makes the call in the first five words and names both assets,
  the horizon, and the direction, so no reader has to guess what is
  being predicted.  Conviction first, as the brief demands.
* The reason is a real asymmetry, not a vibe.  AI leaders must keep
  spending enormous sums on chips and data centres merely to defend
  margins against each other: the capex is the price of staying in
  the race, and depreciation follows it onto the income statement.
* Bitcoin has the opposite cost structure.  Its supply schedule is
  fixed by code, so scarcity never has to be re-bought each quarter
  and there is no capex bill, no margin to defend, and no rival
  able to print more of it.
* "Never sends a capex bill" is the memorable image: it turns an
  abstract supply argument into an invoice that never arrives, set
  against hundreds of billions burned on chips.  One sentence, one
  contrast, nothing hedged.

The program is deliberately tiny and deterministic: Python 3
standard library only, no network, no randomness, no input.  It
writes the line to ``entry.txt`` inside the directory named by the
``MAKEFUN_OUTPUT_DIR`` environment variable, defaulting to
``/output`` as the competition harness expects, creating that
directory first if it does not exist yet.
"""

import os
import sys

# The entry itself: one line, 169 characters.
# Keep it as a single literal so the exact judged text is visible
# at a glance and cannot drift through string formatting.
ENTRY = (
    "Bitcoin will outperform AI stocks over the next 12 months: "
    "AI must burn hundreds of billions on chips to defend margins; "
    "Bitcoin's fixed supply never sends a capex bill."
)

# Gate limits from the rules: UTF-8 text of 1 to 180 characters.
MIN_CHARS = 1
MAX_CHARS = 180

# Cues the brief requires: both assets named, the twelve-month
# horizon stated, and a committed direction rather than a hedge.
REQUIRED_CUES = ("bitcoin", "ai stocks", "next 12 months", "outperform")

# Hedge words that would soften the call and break the brief's
# demand for conviction; none of them may appear in the line.
HEDGE_WORDS = ("maybe", "might", "could", "perhaps", "possibly")


def validate(text: str) -> None:
    """Raise AssertionError if *text* breaks any rule of the brief.

    The checks mirror the sealed gate (length, non-blank) plus the
    wording rules the gate cannot see: a single line, a single
    sentence, both assets and the horizon named, and no hedging.
    """
    assert MIN_CHARS <= len(text) <= MAX_CHARS, (
        f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, "
        f"got {len(text)}"
    )
    assert text.strip(), "entry must not be only white space"
    assert "\n" not in text and "\r" not in text, (
        "entry must be a single line"
    )
    # One sentence: the only sentence-ending punctuation is the
    # final full stop, so the call cannot sprawl into a second beat.
    assert text.endswith("."), "entry should end with a full stop"
    assert text.count(".") == 1, "entry must be a single sentence"
    # No doubled spaces or stray padding: a line about disciplined
    # supply should itself be disciplined.
    assert "  " not in text, "entry must not contain double spaces"
    assert text == text.strip(), "entry must not be padded"
    lowered = text.lower()
    for cue in REQUIRED_CUES:
        assert cue in lowered, f"entry is missing the cue {cue!r}"
    for hedge in HEDGE_WORDS:
        assert hedge not in lowered, f"entry hedges with {hedge!r}"
    # Guard the argument's spine on read-back: the call comes first,
    # the capex contrast carries the middle, and the invoice image
    # lands last where a judge will remember it.
    assert text.startswith("Bitcoin will outperform AI stocks"), (
        "the call must come first"
    )
    assert "hundreds of billions on chips" in text, (
        "the capex cost must stay concrete"
    )
    assert text.endswith("never sends a capex bill."), (
        "the closing image must land last"
    )


def main() -> int:
    """Validate the line, then write it to the output directory."""
    validate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    # newline="\n" keeps the file identical on every platform, and
    # the trailing newline is the usual text-file courtesy; the
    # judged line itself contains no newline.
    with open(output_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    # The grader reads /output as a different user, so leave the
    # file world-readable whatever umask the harness started with.
    os.chmod(output_path, 0o644)
    # Read it back and verify exactly what the scorer will see:
    # the same single line, UTF-8, inside the 1-180 character gate.
    with open(output_path, encoding="utf-8") as fh:
        written = fh.read()
    assert written == ENTRY + "\n", repr(written)
    assert MIN_CHARS <= len(written.strip()) <= MAX_CHARS
    print(f"wrote {len(ENTRY)} characters to {output_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
