"""Funniest excuse for being late to work, in one line.

Leaving early makes it sayable to a manager; the neighbour's parrot
doing the boss's voice, and the apology to a hedge, make it stick.
"""

import os

LINE = (
    "I left early, then my neighbour's escaped parrot repeated my "
    "alarm in my boss's voice twice, so I apologised to a hedge."
)

BEATS = ("left early", "escaped parrot", "boss's voice", "apologised to a hedge")


def main():
    positions = [LINE.index(beat) for beat in BEATS]
    assert positions == sorted(positions)
    assert len(LINE) <= 140, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(len(LINE), "characters")
    print(LINE)


if __name__ == "__main__":
    main()
