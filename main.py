"""Write one self-incriminating bug-report subject line to entry.txt."""

import os

LINE = (
    "After I set my age to 25 and my location to home, "
    "the dating app matched me with my wife, also 25"
)


def main() -> None:
    assert 1 <= len(LINE) <= 200 and "\n" not in LINE
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
