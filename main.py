"""The Honest Excuse: one line for the boss, honest enough to work.

The joke is built from the most recognisable week in office life:
saying "almost done" before starting, then spending the remaining
days quietly turning that small lie into the truth. It confesses
the real sin (optimism in the status update) instead of blaming
traffic, a pet, or a server, and it ends on the effort to make
the lie true, which is the part a boss can actually forgive.
"""

import os

EXCUSE = (
    "Sorry it's late \u2014 I said \"almost done\" on Tuesday before "
    "I'd even opened the file, and I've spent the rest of the week "
    "making that lie true."
)


def main() -> None:
    assert 1 <= len(EXCUSE) <= 280, len(EXCUSE)
    assert EXCUSE.strip() == EXCUSE and "\n" not in EXCUSE
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(EXCUSE)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(EXCUSE)
    print(EXCUSE)


if __name__ == "__main__":
    main()
