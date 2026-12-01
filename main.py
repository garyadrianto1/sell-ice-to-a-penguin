"""Entry for the make.fun bounty "Sell Ice to a Penguin in One Line".

Writes the pitch line to entry.txt inside $MAKEFUN_OUTPUT_DIR
(or the current working directory when that variable is unset/empty).
"""

import os
import sys

LINE = (
    "Yes, you live on ice. You also stand on it panting with your "
    "flippers out, overheating. Mine comes shaped like a chair."
)


def output_dir() -> str:
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    return target if target else os.getcwd()


def main() -> int:
    path = os.path.join(output_dir(), "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")

    # Read the written file back and check it against the gate's limits.
    with open(path, "r", encoding="utf-8") as written:
        checked = written.read().rstrip()
    assert 1 <= len(checked) <= 199
    # The pitch is one line: reject any embedded line break.
    line_breaks = checked.count("\n")
    assert line_breaks == 0, "entry text must be a single line"
    return 0


if __name__ == "__main__":
    sys.exit(main())
