"""One line from the Christmas tree on Christmas morning."""

import os

LINE = (
    "I have held your ornaments, lights, and star for three weeks, "
    "and this morning I would like a little rest too."
)


def main() -> None:
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
