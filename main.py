"""Release Notes From Real Life entry: copy the committed entry.txt to the output dir.

The judged artifact is entry.txt, committed in this repo. This program only
reads that file and writes it verbatim to $MAKEFUN_OUTPUT_DIR/entry.txt
(fallback /output/entry.txt). It never writes into the repo and uses no
network.
"""

import os
import shutil
import sys


def main() -> int:
    repo_dir = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(repo_dir, "entry.txt")
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.txt")
    shutil.copyfile(src, dst)
    return 0


if __name__ == "__main__":
    sys.exit(main())
