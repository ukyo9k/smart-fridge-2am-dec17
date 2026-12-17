"""Smart-fridge group-chat one-liner for a make.fun bounty.

Joke construction:
- The fridge speaks directly to the family group chat ("Family, ..."),
  which puts the reader inside the chat message immediately; it is
  tattling on him, which is the judgment the bounty asks for.
- The premise is stated up front and exactly: he has opened it four
  times, and it is 2 AM, so no setup words are wasted. "Opened me"
  keeps the fridge as the narrator rather than a detached reporter.
- The relatable specificity is the magical thinking behind repeat
  2 AM visits: nothing was taken, he is just hoping the contents
  changed since last time -- here, that the cheese changed. That
  judges the behaviour instead of merely describing the staring.
- The turn reframes the appliance's whole job: after four visits with
  no food taken, it is no longer storing food for him, it is only
  lighting the kitchen for him. The punchline lands in the final
  words, "night-light with snacks", which is also the quotable slogan.

Revision notes (second drafting pass):
- The first draft read "fourth 2 AM opening and he's still just
  staring at the cheese". "Still just" was filler, the opening clause
  was telegraphic, and staring only reported the behaviour.
- Alternatives considered and rejected: ending on the cheese winning
  a staring contest (fresh image, weaker final word) and waiting for
  the leftovers to respawn (original, but it drops the fridge-identity
  turn that makes the closing slogan land).
- The kept revision swaps in "hoping the cheese changed" so the setup
  carries the judgment and the punchline timing is unchanged.
"""

import os

LINE = (
    "Family, he's opened me four times at 2 AM hoping the cheese "
    "changed \u2014 I'm not a fridge, I'm his night-light with snacks."
)


def main() -> None:
    # Self-checks: one short sentence that fits the gate and keeps the
    # required beats -- family-chat address, fourth opening, 2 AM --
    # with the punchline as the final words.
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 180, "entry must be 1-180 characters"
    assert "  " not in LINE, "entry must not contain double spaces"
    assert LINE[-1] in ".!?", "entry must end with sentence punctuation"
    assert sum(LINE.count(mark) for mark in ".!?") == 1, (
        "entry must be exactly one sentence"
    )
    assert LINE.startswith("Family,"), "fridge must address the family chat"
    assert "four times" in LINE, "entry must keep the fourth opening"
    assert "2 AM" in LINE, "entry must keep the 2 AM specificity"
    assert LINE.endswith("night-light with snacks."), (
        "punchline must land in the final words"
    )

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
