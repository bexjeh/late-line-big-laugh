"""Late Line, Big Laugh.

A Python program that writes exactly one line of text: a funny excuse
for being late to work. The line is written to entry.txt inside
MAKEFUN_OUTPUT_DIR (falling back to the current directory) and also
printed to stdout.

Deterministic: the line is a constant, so every run produces
byte-identical output. No network, no randomness, no secrets.
"""

import os
import sys

EXCUSE = "I left at 7:30, but the car park barrier read my number plate as a banned lorry, so I spent the morning proving I'm not one."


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
