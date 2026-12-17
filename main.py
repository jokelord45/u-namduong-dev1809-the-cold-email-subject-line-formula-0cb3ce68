"""The Cold-Email Subject Line Formula — make.fun bounty entry.

Writes one reusable fill-in formula plus one filled example (under
40 words in total) to /output/entry.txt, creating the folder if
needed and leaving the file world-readable (0644) for the grader.
"""

import os
from pathlib import Path

TEXT = (
    "Formula: [Specific result] for [their team] in [timeframe] "
    "— without [the pain they dread]?\n"
    "Example: Cut Acme's invoice-chasing from 9 days to 2 in "
    "30 days — without hiring another bookkeeper?"
)


def main() -> None:
    out_dir = Path("/output") if Path("/output").exists() else Path("output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(TEXT + "\n", encoding="utf-8")
    os.chmod(target, 0o644)
    print(TEXT)


if __name__ == "__main__":
    main()
