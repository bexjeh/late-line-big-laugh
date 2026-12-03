"""Late Line, Big Laugh — revision 3.

A Python program that writes exactly one line of text: a funny excuse
for being late to work. The line is written to entry.txt inside
MAKEFUN_OUTPUT_DIR (falling back to the current directory) and also
printed to stdout.

Revision 3 takes a new angle: the narrator obeys road-diversion signs
so faithfully that they loop him home. The v1 barrier gag and the r2
bin-lorry gag both leaned on a vehicle taking the blame; r3 instead
makes the narrator's own obedience the trap, with the driveway as the
reversal.

Deterministic: the line is a constant, so every run produces
byte-identical output. No network, no randomness, no secrets.
"""

import os
import sys

EXCUSE = "Sorry I'm late — I followed the diversion signs for three miles before realising they were leading me back to my own driveway."


def main() -> int:
    # One encoded payload feeds both outputs, so stdout and the file
    # can never drift apart; newline="" keeps the line ending an LF
    # on every platform.
    payload = (EXCUSE + "\n").encode("utf-8")
    # The sealed scorer accepts 1 to 140 characters; refuse to emit an
    # over-long line instead of submitting a text the gate rejects.
    if not 1 <= len(EXCUSE) <= 140:
        raise SystemExit("excuse must be 1 to 140 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    with open(os.path.join(out_dir, "entry.txt"), "wb") as f:
        f.write(payload)
    sys.stdout.buffer.write(payload)
    sys.stdout.buffer.flush()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
