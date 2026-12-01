"""Your Fridge's Worst Advice — make.fun bounty entry.

Reads the single line of terrible fridge advice from entry.txt sitting
beside this script and writes it to the output path the grader reads:
$MAKEFUN_OUTPUT_DIR/entry.txt, defaulting to /output/entry.txt.

Output contract: the grader runs this program with its working directory
set to `/`, so entry.txt is located relative to this file (not the cwd),
and the destination directory is taken from MAKEFUN_OUTPUT_DIR when set.
The written file is the entry line plus exactly one trailing newline.
"""

import os
from pathlib import Path


def main() -> None:
    here = Path(__file__).resolve().parent
    text = (here / "entry.txt").read_text(encoding="utf-8").strip()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
