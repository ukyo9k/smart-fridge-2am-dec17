"""Smart-fridge group-chat one-liner for a make.fun bounty.

Joke construction:
- The fridge speaks directly to the family group chat ("Family, ..."),
  which puts the reader inside the chat message immediately.
- The premise is stated up front and exactly: it is the fourth opening,
  and it is 2 AM, so no setup words are wasted.
- The relatable specificity is the classic 2 AM behaviour of opening the
  fridge and just staring at the cheese without taking anything.
- The turn reframes the appliance's whole job: after four visits with no
  food taken, it is no longer storing food for him, it is only lighting
  the kitchen for him. The punchline lands in the final words,
  "night-light with snacks", which is also the quotable slogan.
"""

import os

LINE = (
    "Family, fourth 2 AM opening and he's still just staring at the "
    "cheese \u2014 I'm not a fridge, I'm his night-light with snacks."
)


def main() -> None:
    # Self-checks: one short sentence that fits the gate.
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 180, "entry must be 1-180 characters"
    assert "  " not in LINE, "entry must not contain double spaces"
    assert LINE[-1] in ".!?", "entry must end with sentence punctuation"

    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
