#!/usr/bin/env python3
"""Write one line to /output/entry.txt.

Entry for the make.fun bounty "The Monday Morning Commit Message"
($2, https://make.fun/bounty/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59),
by @piratedyan-02.

The line is fixed and deterministic: the program writes the same bytes
on every run. It follows the judge brief: a single-sentence git commit message explaining why production broke on Monday morning, at most
200 characters, judged pairwise on humour and freshness. The line is
concrete, lands in one reading, and stays clean with no edge and no target.
"""

import os
from pathlib import Path

LINE = (
    "fix(prod): Monday broke because Friday's 5pm deploy shipped unreviewed, untested, and nobody told the database"
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
