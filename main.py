"""The Funniest One-Line Late Excuse.

Revision (2026-12-14 radar run): kept the mundane trigger and the
absurd escalation, but made the promotion explicit -- holding one
door got the speaker hired, and the shift never ended. "Still on
shift" keeps him trapped in the job at the end of the line, which
lands harder than reporting it in past tense. One sentence, under
the 160-character cap.
"""

LINE = (
    "Sorry I'm late — I held the door for one person, got promoted "
    "to doorman, and I'm still on shift for the next forty."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, "line must fit the 160-character cap"
    assert "\n" not in LINE, "one line only"
    print(LINE)


if __name__ == "__main__":
    main()
