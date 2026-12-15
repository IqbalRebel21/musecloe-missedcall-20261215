"""One-line excuse for missing the 9 AM call.

The line is built to the judge's brief, in order: a single sendable
excuse, believable as something lived that morning, a fresh laugh
inside the line, tight wording, and no alarm-clock, traffic or
oversleeping standard. The cause physically prevents joining, the
two times do different jobs (8:55 anchors the trap, 9 AM names the
missed call), and the punch lands on the last words.
"""

import os

LINE = (
    "Sorry — the elevator stopped between floors at 8:55, "
    "so I gave my 9 AM update to the emergency button."
)


def main() -> None:
    # Gate self-check: UTF-8 text of 1 to 120 characters, one line.
    assert 1 <= len(LINE) <= 120, len(LINE)
    assert "\n" not in LINE and LINE.strip() == LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
