"""Write the houseplant's line to /output/entry.txt.

Revision pass after the blind duel: this line took first place in
both panels, so the wording stays exactly as judged — the owner
waters only when guests might notice, and the plant has stopped
looking alive between visits. The write path is factored into one
helper so the primary and fallback locations can never drift, and
the fixed string keeps every run byte-identical inside the
160-character, single-line gate.
"""

import os

LINE = (
    "You water me only when guests might notice, so I've stopped "
    "looking alive between visits."
)


def _write(directory: str) -> None:
    os.makedirs(directory, exist_ok=True)
    with open(os.path.join(directory, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


def main() -> None:
    assert 1 <= len(LINE) <= 160 and "\n" not in LINE and LINE.strip()
    try:
        _write("/output")
    except OSError:
        _write("output")


if __name__ == "__main__":
    main()
