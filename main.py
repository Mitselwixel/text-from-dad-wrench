#!/usr/bin/env python3
"""Text From Dad: write one short dad reply to /output/entry.txt."""

import os

LINE = (
    "K. Bring it by Saturday. I'll grunt at it once, then fix it "
    "with the wrench you told me to throw away. - Dad"
)


def main() -> None:
    os.umask(0o022)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
