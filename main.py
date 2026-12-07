#!/usr/bin/env python3
"""Write one GPS joke line to /output/entry.txt.

The line is the GPS speaking to a lost driver: a calm, precise
navigation instruction whose landmark quietly admits the machine
has no idea where anyone is.
"""

import os
import sys


LINE = "In 200 metres, turn left at the tree that looks like it knows where it's going."


def main(argv):
    # Optional directory argument wins; otherwise OUTPUT_DIR; default /output.
    if len(argv) > 1:
        out_dir = argv[1]
    else:
        out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
