"""Write the houseplant's line to /output/entry.txt.

Revised after a blind duel (this line won both panels): the note is
now the owner's own, so the accusation lands before the plant
declines to be resilient in the final clause. A fixed string, so
every run writes byte-identical output inside the 160-character
gate.
"""

import os

LINE = (
    "Three vacations, one ice cube each, and your note saying "
    "'plants are resilient' — I'm choosing not to be."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160 and "\n" not in LINE
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
