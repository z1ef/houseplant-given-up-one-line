#!/usr/bin/env python3
"""One Line From a Houseplant That Has Given Up.

Writes a single deadpan line spoken by a neglected houseplant to
/output/entry.txt. Deterministic: same bytes on every run, no network,
no input needed.
"""
import os

# Custody device: the plant skips complaining and reports a settled
# legal outcome instead. The neighbor's Tuesday watering is the evidence
# that custody changed hands, while weekend visits with knocking turn
# the former owner into a guest in the plant's new life. Splitting the
# sentence at the semicolon keeps the verdict and the demotion distinct.
LINE = (
    "I filed for custody with the neighbor. She waters on Tuesdays now; "
    "you can visit on weekends if you knock."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
