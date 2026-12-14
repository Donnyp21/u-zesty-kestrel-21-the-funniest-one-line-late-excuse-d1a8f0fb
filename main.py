"""The Funniest One-Line Late Excuse.

Revision (2026-12-14 radar run): kept the mundane trigger and the
absurd escalation, sharpened the turn so the speaker is still
trapped in the job at the end of the line -- present tense lands
harder than past. One sentence, under the 160-character cap.
"""

LINE = (
    "Sorry I'm late — I held the door for one person, and somehow "
    "I'm still the doorman for the next forty."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, "line must fit the 160-character cap"
    assert "\n" not in LINE, "one line only"
    print(LINE)


if __name__ == "__main__":
    main()
