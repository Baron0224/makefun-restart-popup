#!/usr/bin/env python3
"""Write the one-line entry for the honest restart-popup competition."""

import os

LINE = (
    "Restart Required to Install Updates. I waited until the client asked "
    "for numbers mid-screen-share, chose now. 'A few minutes' means 47. "
    "Unsaved spreadsheet? Gone. 'Later' means 10 minutes."
)


def main() -> None:
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    os.chmod(output_dir, 0o755)
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
