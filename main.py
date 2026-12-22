"""One line from the Christmas tree on Christmas morning.

The tree has stood at attention for three weeks under ornaments,
lights and a star. Its single complaint turns on the one detail
everyone in the room has been watching without understanding:
the blinking.
"""

import os

LINE = (
    "Three weeks I've held your ornaments, lights, and star "
    "without once blinking \u2014 that blinking was the lights, "
    "spelling 'help' in Morse."
)


def main() -> None:
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
