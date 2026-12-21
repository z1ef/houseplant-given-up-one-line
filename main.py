#!/usr/bin/env python3
"""One Line From a Houseplant That Has Given Up.

Writes a single deadpan line spoken by a neglected houseplant to
/output/entry.txt. Deterministic: same bytes on every run, no network,
no input needed.
"""
import os

# v2: v1's browning-on-purpose grievance scored in the bottom 5% -- a
# thirst complaint with no consequence. The plant has now given up in a
# concrete, already-effective way: it filed for custody with the neighbor,
# the new watering schedule is in force, and the owner is demoted to a
# weekend visitor who has to knock. One device, consequence already real.
# Revision pass: "now" pins the new arrangement as already in effect, and
# "weekends" keeps the demotion specific rather than a vague threat.
LINE = "I filed for custody with the neighbor. She waters on Tuesdays now; you can visit on weekends if you knock."


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
